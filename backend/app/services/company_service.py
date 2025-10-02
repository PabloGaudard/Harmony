from app.models import Company, User, serialize, db
from app.services.mail_service import MailService
from app.enums import COMPANIES

def get_all_companies():
    
    companies = serialize(Company.query.order_by(Company.created_at.desc()).all())
    
    users = serialize(User.query.all(), props_to_keep=['id', 'company_id', 'role_id', 'name', 'email'])
    
    # loop through each company 
    for company in companies:
        
        # Remove the company from the list if its id matches the INDIVIDUAL_TESTS company
        if company['id'] == COMPANIES.INDIVIDUAL_TESTS:
            companies.remove(company)
            continue
        
        # add the owner if user's company id matches and user role  = 2
        company['owner'] = next((user for user in users if user['company_id'] == company['id'] and user['role_id'] == 2), None)
    
    return companies


def activate_company(company_id):
    """
    Activate a company by its ID
    """
    company = Company.query.get(company_id)
    if not company:
        raise ValueError("Company not found")
    
    company.active = True
    db.session.commit()
    
    # Send welcome email to the owner
    owner = User.query.filter_by(company_id=company.id, role_id=2).first()
    if owner:
        MailService.send_account_activated_email(owner.email, owner.name)
    
    return serialize(company)


def deactivate_company(company_id):
    """
    Deactivate a company by its ID
    """
    company = Company.query.get(company_id)
    if not company:
        raise ValueError("Company not found")
    
    company.active = False
    db.session.commit()
    return serialize(company)