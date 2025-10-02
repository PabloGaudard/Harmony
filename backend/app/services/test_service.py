from app.models import Test, TestAnswer, serialize, db

def schedule_test(user_id):
    """
    Schedule a test for a user.
    """
    test = Test(user_id=user_id)
    db.session.add(test)
    db.session.commit()
    return test

def upsert_test_answer(test_id, question_id, answer):
    """
    Insert or update a test answer.
    """
    
    # TODO: 
    # 1. Implement logic to check if the test is already completed
    # 3. Implement logic to check if the test belongs to the user
    
    test_answer = TestAnswer.query.filter_by(test_id=test_id, question_id=question_id).first()
    
    if test_answer:
        test_answer.answer = answer
    else:
        test_answer = TestAnswer(test_id=test_id, question_id=question_id, answer=answer)
        db.session.add(test_answer)
    
    db.session.commit()
    return test_answer

def get_tests(user_id):
    """
    Get all tests for a user.
    """
    tests = Test.query.filter_by(user_id=user_id).all()
    return serialize(tests)


def get_user_test_by_scheduling_id(user_id, scheduling_id):
    
    # get firt Test by scheduling id and current_user
    test = Test.query.filter_by(scheduling_id=scheduling_id, user_id=user_id).first()
    # if test is None, create a new test
    if test is None:
        test = Test(user_id=user_id, scheduling_id=scheduling_id)
        db.session.add(test)
        db.session.commit()
        
    return serialize(test)