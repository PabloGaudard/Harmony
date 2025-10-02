from app.models import QuestionCategory, Question, serialize

def get_questions_by_category():
    """
    Fetch all questions from the database.
    """
    try:
        questions = serialize(Question.query.all());
        categories = serialize(QuestionCategory.query.filter_by(active=True).order_by(QuestionCategory.order).all());
        
        # loop through each category and add its questions
        for category in categories:
            category_questions =  []
            
            for question in questions:
                if question['category_id'] == category['id']:
                    category_questions.append(question)
                    
            category['questions'] = serialize(category_questions)
            
        return categories;
    
    except Exception as e:
        print(f"Error fetching questions: {e}")
        return None