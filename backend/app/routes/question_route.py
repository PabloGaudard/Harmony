from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required
from app.services.question_service import get_questions_by_category

question_bp = Blueprint('question', __name__, url_prefix='/question')

@question_bp.before_request
@jwt_required()
def require_jwt():
    pass

@question_bp.route('/get_by_category', methods=['GET'])
def get_by_category_route():
    """
    Route to fetch all questions.
    """
    categories = get_questions_by_category()
    if categories:
        return jsonify(categories), 200
    else:
        return {"message": "Error fetching questions"}, 500