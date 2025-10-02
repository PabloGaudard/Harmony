from app.models import db, serialize, Scheduling, Test, User, Company
from app.enums import COMPANIES, SCHEDULING_STATUS
from datetime import datetime
from app.services.mail_service import MailService

def upsert_scheduling(scheduling_data):
    """
    Upsert a scheduling record in the database.
    
    :param scheduling_data: Dictionary containing scheduling data.
    :return: The upserted scheduling object.
    """
    
    scheduling = None
    scheduling_id = scheduling_data.get('id')
    is_individual_test = scheduling_data.get('is_individual_test', False)
    user_id = scheduling_data.get('participant', {}).get('id')
    user_name = scheduling_data.get('participant', {}).get('name')
    
    if scheduling_id:
        scheduling = Scheduling.query.filter_by(id=scheduling_id).first()
    
    if not scheduling:
        scheduling = Scheduling(name=user_name)

    for key, value in scheduling_data.items():
        setattr(scheduling, key, value)
        
    # Todo: check if current user is system admin
    if is_individual_test:
        setattr(scheduling, 'company_id', COMPANIES.INDIVIDUAL_TESTS)
   
    
    db.session.add(scheduling)
    db.session.commit()
    
    # Notify users about the evaluation
    if is_individual_test:
        
        # get user_id from scheduling_data.participant.id
        notify_users_about_evaluation(user_id=user_id)

        test = Test(user_id=user_id, scheduling_id=scheduling.id)
        db.session.add(test)
        db.session.commit() 
        
    else:
        company_id = scheduling.company_id
        notify_users_about_evaluation(company_id=company_id)
    
    return serialize(scheduling)


def notify_users_about_evaluation(company_id=None, user_id=None):
    
    
    if user_id:
        users = User.query.filter_by(id=user_id).all()
    else:
        if not company_id:
            raise ValueError("company_id or user_id must be provided")
    
        users = User.query.filter_by(company_id=company_id).all()
    
    for user in users:
        if user_id:
            MailService.send_mentored_assessment_email(user.email, user.name)
        else:
            MailService.send_scheduling_email(user.email)
        
        print(f"Email sent to {user.email} about the evaluation.")

def  get_all_schedulings(company_id):
    """
    Get all schedulings for a specific company.
    
    :param company_id: The ID of the company.
    :return: List of schedulings.
    """
    schedulings = Scheduling.query.join(Company, Scheduling.company_id == Company.id)
    
    if company_id:
        schedulings = schedulings.filter(Scheduling.company_id == company_id)
    else:
        schedulings = schedulings.filter(Scheduling.company_id != COMPANIES.INDIVIDUAL_TESTS)

    schedulings = schedulings.order_by(Scheduling.created_at.asc()).all()
    
    schedulings = [
        {
            'id': scheduling.id,
            'available_from': scheduling.available_from,
            'available_until': scheduling.available_until,
            'company_id': scheduling.company_id,
            'created_at': scheduling.created_at,
            'updated_at': scheduling.updated_at,
            'company_name': scheduling.company.name,
            'processed_at': scheduling.processed_at,
            'name': scheduling.name,
        }
        for scheduling in schedulings
    ]
    
    #loop and name each record by index like "Avaliação 1", "Avaliação 2", etc.
    for i, scheduling in enumerate(schedulings):
       
        # scheduling['company_name'] = scheduling['company']['name']
        if not scheduling['name']:
            scheduling['name'] = f"Avaliação {i + 1}"
        
        # assign status to scheduling based on the available_until date of the test
        if scheduling['processed_at'] is not None or (datetime.now() > scheduling['available_until']):
            scheduling['status'] = SCHEDULING_STATUS.FINALIZADO
        else:
            scheduling['status'] = SCHEDULING_STATUS.PENDENTE
    
    # invert order of schedulings
    schedulings = schedulings[::-1]
    
    return schedulings

def get_scheduling_assignees(scheduling_id):
    """
    Get the names of test assignees and their test completion times for a specific scheduling.
    
    :param scheduling_id: The ID of the scheduling.
    :return: List of dictionaries with 'name' and 'completed_at'.
    """
    
    # get scheduling by scheduling_id
    scheduling = Scheduling.query.filter_by(id=scheduling_id).first()
    
    results = db.session.query(
        User.id,
        User.name,
        User.department,
        Test.completed_at
    )
    
    if scheduling.company_id == COMPANIES.INDIVIDUAL_TESTS:
        results = results.join(
            Test, (Test.scheduling_id == scheduling_id) & (Test.user_id == User.id)
        )
    else:
        results = results.outerjoin(
            Test, (Test.scheduling_id == scheduling_id) & (Test.user_id == User.id)
        )
    
    results = results.filter(
        User.company_id == scheduling.company_id
    ).all()


    return [{'name': name, 'user_id': id, 'department': department, 'completed_at': completed_at} for id, name, department, completed_at in results]

def set_processing_date(scheduling_id):
    """
    Set the processing date for a specific scheduling.
    
    :param scheduling_id: The ID of the scheduling.
    """
    scheduling = Scheduling.query.filter_by(id=scheduling_id).first()
    if scheduling and scheduling.processed_at is None:
        scheduling.processed_at = datetime.now()
        db.session.commit()