from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app.services.auth_service import login, get_claims, signup
from app.schemas import User_Schema, Company_Schema

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

@auth_bp.route('/login', methods=['POST'])
def login_route():
    email = request.json.get('email', None)
    password = request.json.get('password', None)

    if not email or not password:
        return jsonify({"message": "Missing email or password"}), 400
    
    # Call the login service
    response, status_code = login(email, password)
    
    return jsonify(response), status_code


@auth_bp.route('/check_login', methods=['GET'])
@jwt_required()
def protected():
    
    claims = get_claims()
    
    return jsonify(claims), 200


@auth_bp.route('/signup', methods=['POST'])
def signup_route():

    # Get the company data from the request
    company = request.json.get('company', None)
    if not company:
        return jsonify({"message": "Missing company data"}), 400
    
    company_cnpj = company.get('cnpj', None)
    company_name = company.get('name', None)
    company_phone = company.get('phone', None)
    company_address = company.get('address', None)
    company_employeesCount = company.get('employeesCount', None)
    
    if not company_cnpj or not company_name:
        return jsonify({"message": "Missing CNPJ, name, phone or address"}), 400

    # Get the user data from the request
    user = request.json.get('user', None)
    if not user:
        return jsonify({"message": "Missing user data"}), 400
    
    user_email = user.get('email', None)
    user_password = user.get('password', None)
    user_name = user.get('name', None)
    user_lastName = user.get('lastName', None)
    
    user_name = f"{user_name} {user_lastName}" if user_lastName else user_name
    
    user_role_id = user.get('role_id', None)
    
    if not user_email or not user_password or not user_name:
        return jsonify({"message": "Missing email, password or name"}), 400

    try:
        new_company = Company_Schema(
            cnpj=company_cnpj,
            name=company_name,
            phone=company_phone,
            address=company_address,
            employeesCount=company_employeesCount
        )
        
        new_user = User_Schema(
            name=user_name,
            email=user_email,
            password=user_password,
            role_id=user_role_id
        )
        
        signup(new_company, new_user)
        
    except Exception as e:
        return jsonify({"message": str(e)}), 400        
    
    return jsonify({"message": "User and company created successfully"}), 201