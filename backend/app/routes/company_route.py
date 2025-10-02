from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required
from app.services.company_service import get_all_companies, activate_company, deactivate_company

company_bp = Blueprint('company', __name__, url_prefix='/company')

@company_bp.before_request
@jwt_required()
def require_jwt():
    pass

@company_bp.route('/', methods=['GET'])
def list_all_companies():
    """
    List all users
    """
    try:
        companies = get_all_companies()
        return jsonify(companies), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@company_bp.route('/<string:company_id>/activate', methods=['PUT'])
def activate_company_route(company_id):
    """
    Activate a company
    """
    try:
        result = activate_company(company_id)
        if result:
            return jsonify({"message": "Company activated successfully"}), 200
        else:
            return jsonify({"error": "Company not found or already active"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

    
@company_bp.route('/<string:company_id>/deactivate', methods=['PUT'])
def deactivate_company_route(company_id):
    """
    Deactivate a company
    """
    try:
        result = deactivate_company(company_id)
        if result:
            return jsonify({"message": "Company deactivated successfully"}), 200
        else:
            return jsonify({"error": "Company not found or already inactive"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500