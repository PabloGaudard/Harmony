from app.services.mail_service import MailService
from app.models import db, User, serialize, Test
from app.enums import COMPANIES, ROLES
from flask_jwt_extended import get_jwt
import pandas as pd

def get_all_users(search=None, company_id=None):
    
    claims = get_jwt()
    
    role_id = claims.get('role_id')
    
    if not company_id:
        company_id = claims.get('company_id')

    users = User.query

    if company_id:
        # Se o usuário for um admin de empresa, ele só pode ver os usuários da sua empresa
        users = users.filter(User.company_id == company_id)
    else:
        # Se o usuário não for um admin do sistema ou de empresa, ele só pode ver a si mesmo
        users = users.filter(User.id == claims.get('id'))
        
    if search:
        users = users.filter(User.name.ilike(f'%{search.strip()}%'))

    users = serialize(users.all(), props_to_remove=['password', 'company_id'])
    
    # get all tests of the users
    user_ids = [user['id'] for user in users]
    tests = Test.query.filter(Test.user_id.in_(user_ids)).all()
    
    # add 'assessmentsCount' to each user
    for user in users:
        user['assessmentsCount'] = len([test for test in tests if test.user_id == user['id']])
    
    return users


def activate_user(user_id):
    """
    Ativa um usuário
    """
    user = User.query.get(user_id)
    
    if not user:
        raise Exception('Usuário não encontrado')
    
    user.active = True
    db.session.commit()
    
    return serialize(user)


def deactivate_user(user_id):
    """
    Desativa um usuário
    """
    user = User.query.get(user_id)
    
    if not user:
        raise Exception('Usuário não encontrado')
    
    user.active = False
    db.session.commit()
    
    return serialize(user)


def upsert_user(user_data, notify=False):
    """
    Cria ou atualiza um usuário
    """
    
    user_id = user_data.get('id')
    
    email = user_data.get('email')
    company_id = user_data.get('company_id')
    external_id = user_data.get('external_id')
    
    claims = get_jwt()
    role_id = claims.get('role_id')
    
    if role_id == ROLES.SYSTEM_ADMIN.value and not company_id:
        company_id = COMPANIES.INDIVIDUAL_TESTS

    user = None
    new_user = False
    
    if user_id:
        user = User.query.get(user_id)
        
    # if not found, get by email and company_id
    if not user:
        user = User.query.filter(User.email == email).first()
        
    if user and user.company_id != company_id:
        raise Exception(f'Usuário {user.email} já existe em outra empresa')
     
    # if not found, get by external_id and company_id
    if not user and external_id:
        user = User.query.filter(User.external_id == external_id, User.company_id == company_id).first()
    
    if not user:
        user = User()
        new_user = True
    
    # Atualiza os dados do usuário
    user.name = user_data.get('name')
    user.email = email
    
    user.cpf = str(user_data.get('cpf'))
    user.cpf = ''.join(filter(str.isdigit, user.cpf))
    
    # A senha é gerada a partir do CPF, mas apenas os 6 primeiros dígitos
    hashed_password = User.hash_password(user.cpf[:6])
    
    user.password = hashed_password
    
    user.department = user_data.get('department')
    user.company_role = user_data.get('company_role')
 
    user.role_id = user_data.get('role_id')
    user.company_id = company_id

    #  campos adicionais
    user.external_id = user_data.get('external_id')
    user.vinculo = user_data.get('vinculo')
    user.tempo_empresa = user_data.get('tempo_empresa')
    user.tempo_funcao = user_data.get('tempo_funcao')
    user.local_trabalho = user_data.get('local_trabalho')
    user.jornada_trabalho = user_data.get('jornada_trabalho')
    user.faixa_etaria = user_data.get('faixa_etaria')
    user.genero = user_data.get('genero')
    user.codigo_setor = user_data.get('codigo_setor')
    user.status = user_data.get('status')
    user.is_manager = True if str(user_data.get('is_manager')).strip().lower() == 'sim' else False
    
    db.session.add(user)
    db.session.commit()

    if new_user and notify:
        MailService.send_welcome_email(user.email)
    
    return serialize(user)


def upsert_users_from_excel(file, company_id):
    """
    Cria ou atualiza usuários a partir de um arquivo Excel
    """
    
    # Lê o arquivo Excel
    df = pd.read_excel(file, engine='openpyxl')
    
    # Converte os nomes das colunas para lower case
    df.columns = [col.lower() for col in df.columns]
    
    # Verifica se as colunas obrigatórias estão presentes
    required_columns = ['nome', 'email', 'cpf', 'departamento', 'cargo']
    for column in required_columns:
        if column not in df.columns:
            raise Exception(f'Coluna obrigatória "{column}" não encontrada no arquivo')
        
    # Verificar se o email já existe em outra empresa
    existing_emails = User.query.filter(User.company_id != company_id, User.email.in_(df['email'].unique())).all()
    
    if existing_emails:
        existing_emails_list = [user.email for user in existing_emails]
        raise Exception(f'Os seguintes emails já existem em outra empresa: {", ".join(existing_emails_list)}')
        

    # Percorre as linhas do arquivo
    for index, row in df.iterrows():
        user_data = {
            'external_id': row.get('id único'),
            'name': row.get('nome'),
            'email': row.get('email'),
            'cpf': row.get('cpf'),
            'department': row.get('departamento'),
            'company_role': row.get('cargo'),
            'vinculo': row.get('tipo de vínculo'),
            'tempo_empresa': row.get('tempo na empresa'),
            'tempo_funcao': row.get('tempo na função atual'),
            'local_trabalho': row.get('local de trabalho'),
            'jornada_trabalho': row.get('jornada de trabalho'),
            'faixa_etaria': row.get('faixa etária'),
            'genero': row.get('gênero'),
            'codigo_setor': row.get('código do setor'),
            'status': row.get('status'),
            'company_id': company_id,
            'is_manager': row.get('é gestor')
        }
        
        upsert_user(user_data)
        
    return {"message": "Usuários atualizados com sucesso"} 