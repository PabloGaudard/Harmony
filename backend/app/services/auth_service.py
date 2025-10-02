from app.services.user_service import ROLES
from datetime import timedelta
from flask_jwt_extended import create_access_token, get_jwt, get_jwt_identity
from app.models import db, User, Company
from app.schemas import User_Schema, Company_Schema

def login(email, password):
    
    user = User.query.filter(User.email == email).first()
    
    hashed_password = User.hash_password(password)

    if not user or hashed_password != user.password:
        return {"message": "E-mail ou senha inválidos"}, 401
    
    # Check if the user is active or is an admin
    if user.role_id != ROLES.SYSTEM_ADMIN.value:
        
        if user.company_id is None or user.company.active is False:
            return {"message": "Conta inativa"}, 401
        
        if user.active is False and user.role_id != ROLES.COMPANY_ADMIN.value:
            return {"message": "Conta inativa"}, 401
     
    # Set the token to expire in 1 day
    token = generate_token(user)
    
    return {"token": token}, 200

def generate_token(user: User):        
    additional_claims = {
        "email": user.email,
        "name": user.name,
        "role_id": user.role_id,
        "company_id": user.company_id,
        "is_manager": user.is_manager,
        "department": user.department,
    }
    access_token = create_access_token(
        identity=user.id, 
        expires_delta=timedelta(days=30),
        additional_claims=additional_claims
    )
    return access_token

def get_claims():
    current_user_id = get_jwt_identity()

    claims = get_jwt()

    email = claims.get('email')
    name = claims.get('name')
    role_id = claims.get('role_id')
    company_id = claims.get('company_id')
    is_manager = claims.get('is_manager', False)
    department = claims.get('department')

    return {
        "id": current_user_id, 
        "email": email,
        "name": name,
        "role_id": role_id,
        "company_id": company_id,
        "is_manager": is_manager,
        "department": department
    }

def signup(company: Company_Schema, user: User_Schema):
    try:

        if Company.query.filter(Company.cnpj == company.cnpj).first():
            raise Exception("CNPJ já está cadastrado")
        
        if User.query.filter(User.email == user.email).first():
            raise Exception("E-mail já está cadastrado")

        
        new_company = Company(
            cnpj=company.cnpj,
            name=company.name,
            phone=company.phone,
            address=company.address,
            employeesCount=company.employeesCount
        )
        
        new_user = User(
            name=user.name,
            email=user.email,
            password=User.hash_password(user.password),
            company=new_company,
            role_id=user.role_id
        )
        
        db.session.add(new_company)
        db.session.add(new_user)
        db.session.commit()
        
    except Exception as e:
        db.session.rollback()
        raise e