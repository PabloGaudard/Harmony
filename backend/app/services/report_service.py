from flask_jwt_extended import get_jwt_identity
from sqlalchemy import func, cast, Integer
from app.models import db, QuestionCategory, Question, TestAnswer, Test, Scheduling, User
from app.enums import ROLES, COMPANIES, RISK

def get_answers_by_category(scheduling_id, department=None, role_id=None):
    """
    Retorna um dicionário onde cada chave é o nome de uma categoria de pergunta
    e o valor é uma lista de inteiros com todas as respostas (convertidas de string)
    associadas aos testes daquele scheduling.
    
    :param scheduling_id: UUID do agendamento
    :param department: Departamento do usuário (opcional)
    :param role_id: ID do papel do usuário (opcional)
    :return: dict[str, list[int]]
    """
    # 1) busca todos os pares (categoria, resposta_int) relacionados ao scheduling_id
    rows = (
        db.session.query(
            QuestionCategory.name.label("category_name"),
            cast(TestAnswer.answer, Integer).label("answer_int")
        )
        .join(Question, Question.category_id == QuestionCategory.id)      # categoria → pergunta
        .join(TestAnswer, TestAnswer.question_id == Question.id)          # pergunta → resposta
        .join(Test, Test.id == TestAnswer.test_id)                       # resposta → teste
        .join(Scheduling, Scheduling.id == Test.scheduling_id)           # teste → agendamento
        .join(User, User.id == Test.user_id)                       # agendamento → usuário
        .filter(Scheduling.id == scheduling_id)
    )
    
    if department:
        rows = rows.filter(User.department == department)

    elif not role_id:
        current_user_id = get_jwt_identity()
        rows = rows.filter(User.id == current_user_id)
    
    rows = rows.all()

    # 2) agrega em mapa {categoria: [respostas]}
    mapa = {}
    for category_name, answer_int in rows:
        mapa.setdefault(category_name, []).append(answer_int)

    return mapa

def get_test_participant_count(scheduling_id, role_id, department=None):
    """
    Retorna o número de pessoas que realizaram o teste associado ao scheduling_id.
    
    :param scheduling_id: UUID do agendamento
    :return: int
    """
    
    if role_id != ROLES.SYSTEM_ADMIN.value and role_id != ROLES.COMPANY_ADMIN.value:
        return 1
    
    count = (
        db.session.query(func.count(Test.id))
        .join(Scheduling, Scheduling.id == Test.scheduling_id)
        .join(User, User.id == Test.user_id)
        .filter(Scheduling.id == scheduling_id)
    )
    
    if department:
        count = count.filter(User.department == department)
    
    count = count.scalar()
    
    return count

def get_risk_matrix(scheduling_id, department=None, role_id=None):
    
    answers_by_category = get_answers_by_category(scheduling_id, department, role_id)
    
    """
    Retorna um dicionário onde cada chave é o nome de uma categoria de pergunta
    e o valor é o risco associado a essa categoria.
    
    :param answers_by_category: dict[str, list[int]]
    :return: dict[str, RISK]
    """
    risk_matrix = []
    
    question_categories = db.session.query(QuestionCategory).all()
    
    # get company_id from scheduling
    scheduling = db.session.query(Scheduling).filter(Scheduling.id == scheduling_id).first()

    is_individual_test = scheduling.company_id == COMPANIES.INDIVIDUAL_TESTS

    for category_name, answers in answers_by_category.items():
        
        description = [qc.description for qc in question_categories if qc.name == category_name]
        side_effect = [qc.side_effect for qc in question_categories if qc.name == category_name]
        recommended_actions = [qc.recommended_actions for qc in question_categories if qc.name == category_name]
        individual_recommended_actions = [qc.individual_recommended_actions for qc in question_categories if qc.name == category_name]
        
        if is_individual_test:
            recommendedActions = individual_recommended_actions[0] if individual_recommended_actions else None
        else:
           recommendedActions = recommended_actions[0] if recommended_actions else None

        row = {
            'pilarName': category_name,
            'description': description[0] if description else None,
            'sideEffect': side_effect[0] if side_effect else None,
            'recommendedActions': recommendedActions,
        }

        row['gravity'] = get_gravity(answers)
        row['probability'] = get_probability(answers)
        row['riskLevel'] = get_risk_level(row['gravity'], row['probability'])
        row['riskDistribution'] = get_risk_distribution(answers)
        
        risk_matrix.append(row)
        
    return risk_matrix


def get_probability(answers):
    """
    Retorna a probabilidade de risco associada a uma lista de respostas.
    
    :param answers: list[int]
    :return: RISK
    
    probabilidade = sum(1 for r in respostas if r >= 4) / len(respostas)  # % de notas 4 ou 5
    Classificação:
    Alta: >= 50%
    Média: 30% a 49%
    Baixa: < 30%    
    """
    
    probability = sum(1 for r in answers if r >= 4) / len(answers)  # % de notas 4 ou 5
    
    if probability >= 0.5:
        return RISK.ALTO
    elif 0.3 <= probability < 0.5:
        return RISK.MEDIO
    else:
        return RISK.BAIXO
    

def get_gravity(answers):    
    """
    :return: RISK
    
    if media >= 4.0: gravidade = "Alto"
    elif media >= 3.0: gravidade = "Médio"
    else: gravidade = "Baixo"
    """
    
    gravity = sum(a for a in answers) / len(answers)
    
    if gravity >= 4.0:
        return RISK.ALTO
    elif gravity >= 3.0:
        return RISK.MEDIO
    else:
        return RISK.BAIXO
    
"""
a function that receives the answers as a list of integers and returns the average. The answers range from 1 to 5.
The closer an answer is to 1 the, the higher the satisfaction. I want to know the average satisfaction of the answers, on a scale from 1 to 10. 
"""
def get_average_satisfaction(scheduling_id, role_id=None, department=None):
    """
    Fetch all TestAnswer.answer values (1–5) for this scheduling,
    compute their average, and map it to a satisfaction score
    on a 1–10 scale (1 = worst, 10 = best).
    
    :param scheduling_id: int
    :return: float or None
    """
    # 1) Fetch raw answers from DB
    answers = get_answers_by_scheduling_id(scheduling_id, role_id, department)
    
    # 2) Handle case with no answers
    if not answers:
        return 0.0  # or 0.0, depending on your needs
    
    # 3) Compute average of the 1–5 scores
    average = sum(a for a in answers) / len(answers)
    
    # 4) Map 0→10, 5→1 on a linear scale
    average_satisfaction = (5 - average) * 10 / 4
    
    # 5) round to 1 decimal places
    return round(average_satisfaction, 1)

def get_answers_by_scheduling_id(scheduling_id, role_id=None, department=None):
    
    answers = (
        db.session.query(cast(TestAnswer.answer, Integer))
        .join(Question)
        .join(Test)
        .join(Scheduling)
        .join(User)
        .filter(Scheduling.id == scheduling_id)
    )
    
    if not role_id:
        current_user_id = get_jwt_identity()
        answers = answers.filter(Test.user_id == current_user_id)

    if department:
        answers = answers.filter(User.department == department)

    answers = answers.all()

    # 2) Handle case with no answers
    if not answers:
        raise Exception("Nenhuma resposta encontrada para a avaliação.")
    
    answers = [a[0] for a in answers]
    
    return answers

def get_risk_index(risk_matrix):
   
    """
    Risk matrix é um array de objetos, cada um com a propriedade riskLevel.
    Cada riskLevel é um dos valores do enum RISK (BAIXO, MEDIO, ALTO, CRITICO).
    
    1 ou mais criticos retorna crítico
    3 ou mais altos retorna alto
    1 a 2 altos retorna médio
    se não, retorna baixo
    """
    
    risk_levels = [row['riskLevel'] for row in risk_matrix]
    
    if RISK.CRITICO in risk_levels:
        return RISK.CRITICO
    
    alto_count = risk_levels.count(RISK.ALTO)
    
    if alto_count >= 3:
        return RISK.ALTO
    elif 1 <= alto_count <= 2:
        return RISK.MEDIO
    else:
        return RISK.BAIXO
    
    
def get_risk_level(gravidade, probabilidade):

    if gravidade == RISK.ALTO and probabilidade == RISK.ALTO:
        return RISK.CRITICO
    elif gravidade == RISK.ALTO and probabilidade == RISK.MEDIO:
        return RISK.ALTO
    elif gravidade == RISK.MEDIO and probabilidade == RISK.ALTO:
        return RISK.ALTO
    elif gravidade == RISK.MEDIO and probabilidade == RISK.MEDIO:
        return RISK.MEDIO
    else:
        return RISK.BAIXO
    
    
def get_risk_distribution(answers):
    """
    Recebe uma lista de inteiros (1 a 5) e retorna um dict com os percentuais
    de 'normal', 'moderado' e 'grave'.
    """
    # inicializa contadores
    cont = {"normal": 0, "moderado": 0, "grave": 0}
    total = len(answers)
    if total == 0:
        return {chave: 0.0 for chave in cont}

    # conta cada valor na categoria correspondente
    for valor in answers:
        if valor in (1, 2):
            cont["normal"] += 1
        elif valor == 3:
            cont["moderado"] += 1
        elif valor in (4, 5):
            cont["grave"] += 1
        else:
            raise ValueError(f"Valor inválido: {valor} (deve ser entre 1 e 5)")

    # converte contagens em percentuais (com duas casas decimais)
    percentuais = {
        chave: round((qtde / total) * 100)
        for chave, qtde in cont.items()
    }
    return percentuais

def get_risk_by_department(scheduling_id, role_id):
           
    if role_id != ROLES.SYSTEM_ADMIN.value and role_id != ROLES.COMPANY_ADMIN.value:
        return None
    
    # Se o usuário for um administrador, retorna pega todos os usuarios com o mesmo company_id e seleciona os distintos departamentos
    departments = (
        db.session.query(User.department)
        .join(Test, Test.user_id == User.id)
        .join(Scheduling, Scheduling.id == Test.scheduling_id)
        .filter(Scheduling.id == scheduling_id)
        .distinct()
        .all()
    )
    
    results = []
    
    departments = [d[0] for d in departments if d[0] and str(d[0]).strip()]
    
    if not departments:
        return None
    
    for department in departments:
        
        results.append({
            "department": department,
            "riskMatrix": get_risk_matrix(scheduling_id, department)
        })
        
    return results