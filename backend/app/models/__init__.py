import hashlib
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
    
# def serialize(obj, props_to_remove=None):
#     """
#     Serializes a SQLAlchemy object to a dictionary.
#     """
#     if isinstance(obj, list):
#         return [serialize(o, props_to_remove) for o in obj]
#     elif isinstance(obj, db.Model):
#         data = {c.name: getattr(obj, c.name) for c in obj.__table__.columns}
#         if props_to_remove:
#             for prop in props_to_remove:
#                 data.pop(prop, None)
#         return data
#     else:
#         return obj
    
def serialize(obj, props_to_remove=None, props_to_keep=None):
    """
    Serializes a SQLAlchemy object to a dictionary.
    """
    if isinstance(obj, list):
        return [serialize(o, props_to_remove, props_to_keep) for o in obj]
    elif isinstance(obj, db.Model):
        data = {c.name: getattr(obj, c.name) for c in obj.__table__.columns}
        if props_to_remove:
            for prop in props_to_remove:
                data.pop(prop, None)
        if props_to_keep:
            data = {k: v for k, v in data.items() if k in props_to_keep}
        return data
    else:
        return obj
    
class Role(db.Model):
    __tablename__ = 'roles'
    
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(120), unique=True, nullable=False)
    
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, server_default=db.func.now(), onupdate=db.func.now())

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.String(36), primary_key=True, default=db.text('UUID()'))
    
    email = db.Column(db.String(120), unique=True, nullable=False)
    name = db.Column(db.String(120), nullable=False)
    password = db.Column(db.String(120), nullable=False)
    
    cpf = db.Column(db.String(120), unique=False, nullable=True)
    department = db.Column(db.String(120), nullable=True)
    company_role = db.Column(db.String(120), nullable=True)
    
    role_id = db.Column(db.Integer, db.ForeignKey('roles.id'), nullable=True)
    role = db.relationship('Role', backref='users')
    
    company_id = db.Column(db.String(36), db.ForeignKey('companies.id'), nullable=True)
    company = db.relationship('Company', backref='users')
    
    active = db.Column(db.Boolean(), default=True, nullable=False)
    
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, server_default=db.func.now(), onupdate=db.func.now())
    
    
    """
    Novos campos: (todos são opcionais e string)
    
    ID Único => external_id
    Tipo de Vínculo => vinculo
    Tempo na Empresa => tempo_empresa
    Tempo na Função Atual => tempo_funcao
    Local de Trabalho => local_trabalho
    Jornada de Trabalho => jornada_trabalho
    Faixa Etária => faixa_etaria
    Gênero => genero
    Código do Setor => codigo_setor
    Status => status
    """
    
    external_id = db.Column(db.String(120), nullable=True)
    vinculo = db.Column(db.String(120), nullable=True)
    tempo_empresa = db.Column(db.String(120), nullable=True)
    tempo_funcao = db.Column(db.String(120), nullable=True)
    local_trabalho = db.Column(db.String(120), nullable=True)
    jornada_trabalho = db.Column(db.String(120), nullable=True)
    faixa_etaria = db.Column(db.String(120), nullable=True)
    genero = db.Column(db.String(120), nullable=True)
    codigo_setor = db.Column(db.String(120), nullable=True)
    status = db.Column(db.String(120), nullable=True)
    is_manager = db.Column(db.Boolean(), nullable=True, default=False, server_default='0')
    
    def hash_password(password):
        return hashlib.sha256(password.encode('utf-8')).hexdigest()


class QuestionCategory(db.Model):
    __tablename__ = 'question_categories'
    
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(120), nullable=False)
    description = db.Column(db.String(1000), nullable=True)
    side_effect = db.Column(db.String(255), nullable=True)
    recommended_actions = db.Column(db.String(1000), nullable=True)
    individual_recommended_actions = db.Column(db.String(1000), nullable=True)
    order = db.Column(db.Integer, nullable=True)
    active = db.Column(db.Boolean(), default=True, nullable=False)
    
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, server_default=db.func.now(), onupdate=db.func.now())

class Question(db.Model):
    __tablename__ = 'questions'
    
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    text = db.Column(db.String(120), nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey('question_categories.id'), nullable=False)
    category = db.relationship('QuestionCategory', backref='questions')
    symptom = db.Column(db.String(120), nullable=False)
    explanation = db.Column(db.String(255), nullable=True)
    
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, server_default=db.func.now(), onupdate=db.func.now())
    
class Test(db.Model):
    __tablename__ = 'tests'
    
    id = db.Column(db.String(36), primary_key=True, default=db.text('UUID()'))
    user_id = db.Column(db.String(36), db.ForeignKey('users.id'), nullable=False)
    user = db.relationship('User', backref='tests')
    
    completed_at = db.Column(db.DateTime, nullable=True)
    
    scheduling_id = db.Column(db.String(36), db.ForeignKey('schedulings.id'), nullable=False)
    scheduling = db.relationship('Scheduling', backref='answers')
    
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, server_default=db.func.now(), onupdate=db.func.now())
    
class TestAnswer(db.Model):
    __tablename__ = 'test_answers'
    
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)

    test_id = db.Column(db.String(36), db.ForeignKey('tests.id'), nullable=False)
    test = db.relationship('Test', backref='answers')
    
    question_id = db.Column(db.Integer, db.ForeignKey('questions.id'), nullable=False)
    question = db.relationship('Question', backref='answers')
    
    answer = db.Column(db.String(120), nullable=False)
    
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, server_default=db.func.now(), onupdate=db.func.now())
    
class Company(db.Model):
    __tablename__ = 'companies'
    
    id = db.Column(db.String(36), primary_key=True, default=db.text('UUID()'))
    
    name = db.Column(db.String(120), nullable=False)
    cnpj = db.Column(db.String(120), unique=True, nullable=False)
    
    phone = db.Column(db.String(120), nullable=True)
    address = db.Column(db.String(255), nullable=True)
    
    active = db.Column(db.Boolean(), default=False, nullable=False)
    employeesCount = db.Column(db.Integer, default=1, nullable=False)
   
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, server_default=db.func.now(), onupdate=db.func.now())
    

class Scheduling(db.Model):
    __tablename__ = 'schedulings'
    
    id = db.Column(db.String(36), primary_key=True, default=db.text('UUID()'))
    name = db.Column(db.String(120), nullable=True)
        
    available_from = db.Column(db.DateTime, nullable=False)
    available_until = db.Column(db.DateTime, nullable=False)
    processed_at = db.Column(db.DateTime, nullable=True) # data em que o relatório foi obtido
    
    company_id = db.Column(db.String(36), db.ForeignKey('companies.id'), nullable=False)
    company = db.relationship('Company', backref='schedulings')

    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, server_default=db.func.now(), onupdate=db.func.now())