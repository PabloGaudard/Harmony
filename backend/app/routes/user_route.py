from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required
from app.services.user_service import get_all_users, activate_user, deactivate_user, upsert_user
from app.enums import COMPANIES

user_bp = Blueprint('user', __name__, url_prefix='/user')

@user_bp.before_request
@jwt_required()
def require_jwt():
    pass

@user_bp.route('/', methods=['GET'])
def list_all_users():
    """
    List all users
    """
    
    # get search parameter from query string
    search = request.args.get('search', None)
    individual_tests = request.args.get('individual_tests', None)
    
    company_id = None
    
    if individual_tests:
        # If individual_tests is true, set company_id to COMPANIES.INDIVIDUAL_TESTS
        company_id = COMPANIES.INDIVIDUAL_TESTS

    try:
        users = get_all_users(search=search, company_id=company_id)
        return jsonify(users), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@user_bp.route('/', methods=['POST'])
def upsert_user_route():
    """
    Create or update a user
    """
    try:
        user_data = request.get_json()
        user = upsert_user(user_data)
        return jsonify(user), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500    


@user_bp.route('/<string:user_id>/activate', methods=['PUT'])
def activate_user_route(user_id):
    """
    Activate a user
    """
    try:
        result = activate_user(user_id)
        if result:
            return jsonify({"message": "User activated successfully"}), 200
        else:
            return jsonify({"error": "User not found or already active"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    
    
@user_bp.route('/<string:user_id>/deactivate', methods=['PUT'])
def deactivate_user_route(user_id):
    """
    Deactivate a user
    """
    try:
        result = deactivate_user(user_id)
        if result:
            return jsonify({"message": "User deactivated successfully"}), 200
        else:
            return jsonify({"error": "User not found or already inactive"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500