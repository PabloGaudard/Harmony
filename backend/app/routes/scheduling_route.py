from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required
from app.services.scheduling_service import upsert_scheduling, get_all_schedulings, set_processing_date
from app.services.auth_service import get_claims
from app.enums import COMPANIES

scheduling_bp = Blueprint('scheduling', __name__, url_prefix='/scheduling')

@scheduling_bp.before_request
@jwt_required()
def require_jwt():
    pass

@scheduling_bp.route('/', methods=['POST'])
def upsert_scheduling_route():
    """
    Endpoint to create or update a scheduling.
    """
    # Extract data from request
    data = request.get_json()
    
    try:
        result = upsert_scheduling(data)
    except Exception as e:
        # Handle any exceptions that may occur
        return jsonify({"error": str(e)}), 400
    
    # Return the result
    return jsonify(result), 200

@scheduling_bp.route('/', methods=['GET'])
def get_all_schedulings_route():
    """
    Endpoint to get all schedulings.
    """    
    claims = get_claims();
    
    company_id = claims['company_id']
    
    individual_tests_enabled = request.args.get('individualTests', 'false').lower() == 'true'
    
    if individual_tests_enabled:
        company_id = COMPANIES.INDIVIDUAL_TESTS;
    
    try:
        result = get_all_schedulings(company_id)
    except Exception as e:
        # Handle any exceptions that may occur
        return jsonify({"error": str(e)}), 400
    
    # Return the result
    return jsonify(result), 200

@scheduling_bp.route('/processing', methods=['POST'])
def set_processing_date_route():
    """
    Endpoint to set the processing date for a scheduling.
    """
    # Extract data from request
    data = request.get_json()
    scheduling_id = data.get("scheduling_id")

    try:
        result = set_processing_date(scheduling_id)
    except Exception as e:
        # Handle any exceptions that may occur
        return jsonify({"error": str(e)}), 400
    
    # Return the result
    return jsonify(result), 200