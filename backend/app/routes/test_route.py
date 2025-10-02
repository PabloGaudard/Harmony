from app.services.test_service import schedule_test, upsert_test_answer, get_user_test_by_scheduling_id
from app.services.scheduling_service import get_all_schedulings, get_scheduling_assignees
from flask_jwt_extended import get_jwt_identity, jwt_required
from app.services.auth_service import get_claims
from flask import Blueprint, jsonify, request
from app.models import db, Test
from app.enums import COMPANIES

test_bp = Blueprint('test', __name__, url_prefix='/test')

@test_bp.before_request
@jwt_required()
def require_jwt():
    pass

@test_bp.route('/schedule', methods=['POST'])
def schedule_route():
   
    user_id = request.json.get('user_id')
    
    if not user_id:
        return {'error': 'user_id is required'}, 400

    try:
        test = schedule_test(user_id)
    except Exception as e:
        return {'error': str(e)}, 500

    return {'test_id': test.id}, 200


@test_bp.route('/<string:test_id>/answer', methods=['POST'])
def answer_route(test_id):
    """
    Insert or update a test answer.
    """
    question_id = request.json.get('question_id')
    answer = request.json.get('answer')

    if not question_id or not answer:
        return {'error': 'question_id and answer are required'}, 400

    try:
        test_answer = upsert_test_answer(test_id, question_id, answer)
    except Exception as e:
        return {'error': str(e)}, 500

    return {'test_answer_id': test_answer.id}, 200


@test_bp.route('/', methods=['GET'])
def get_all_tests():
    """
    Get all tests.
    """
    
    claims = get_claims();
    
    current_user = claims['id']
    company_id = claims['company_id']
    
    try:        
        schedulings = get_all_schedulings(company_id)
        records = []
        
        #loop trough schedulings
        for scheduling in schedulings:
                
            # get firt Test by scheduling id and current_user
            test = Test.query.filter_by(scheduling_id=scheduling['id'], user_id=current_user).first()

            if company_id == COMPANIES.INDIVIDUAL_TESTS:
                if test:
                        
                    scheduling['scheduling_id'] = scheduling['id']
                    scheduling['id'] = test.id
                    scheduling['completed_at'] = test.completed_at
                    
                    records.append(scheduling)        
            else:

                # if test is None, create a new test
                if test is None:
                    test = Test(user_id=current_user, scheduling_id=scheduling['id'])
                    db.session.add(test)
                    db.session.commit() 
                    
                scheduling['scheduling_id'] = scheduling['id']
                scheduling['id'] = test.id
                scheduling['completed_at'] = test.completed_at
                
                records.append(scheduling)        
        
    except Exception as e:
        # Handle any exceptions that may occur
        return jsonify({"error": str(e)}), 400
    
    # Return the result
    return jsonify(records), 200

    # current_user = get_jwt_identity()
    
    # try:
    #     tests = get_tests(current_user)
    # except Exception as e:
    #     return {'error': str(e)}, 500

    # return jsonify(tests), 200
    
@test_bp.route('/<string:test_id>/complete', methods=['POST'])
def complete_test(test_id):
    """
    Complete a test.
    """
    try:
        test = Test.query.get(test_id)
        if not test:
            return {'error': 'Test not found'}, 404

        test.completed_at = db.func.now()
        db.session.commit()
    except Exception as e:
        return {'error': str(e)}, 500

    return {'message': 'Test completed successfully'}, 200


@test_bp.route('/<string:scheduling_id>/assignees', methods=['GET'])
def get_assignees(scheduling_id):
    """
    Get all assignees for a test.
    """
    try:
        assignees = get_scheduling_assignees(scheduling_id)
    except Exception as e:
        return {'error': str(e)}, 500

    return jsonify(assignees), 200


# get_user_test_by_scheduling_id
@test_bp.route('scheduling/<string:scheduling_id>', methods=['GET'])
def get_user_test_by_scheduling_id_route(scheduling_id):
    
    current_user = get_jwt_identity()
    
    try:
        test = get_user_test_by_scheduling_id(current_user, scheduling_id)
    except Exception as e:
        return {'error': str(e)}, 500
    
    return jsonify(test), 200