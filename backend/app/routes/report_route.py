from app.enums import ROLES
from app.services.report_service import get_risk_matrix, get_test_participant_count, get_average_satisfaction, get_risk_index, get_risk_by_department
from flask_jwt_extended import get_jwt, jwt_required
from flask import Blueprint, jsonify, request
import datetime


report_bp = Blueprint('report', __name__, url_prefix='/report')

@report_bp.before_request
@jwt_required()
def require_jwt():
    pass

@report_bp.route('/<scheduling_id>', methods=['GET'])
def average(scheduling_id):
    """
    Retorna um dicionário {categoria: média_das_respostas}
    para todos os testes vinculados ao scheduling_id informado.
    """
    
    claims = get_jwt()
    role_id = claims.get('role_id')
    is_manager = claims.get('is_manager')
    department = request.args.get('department', None)
    
    # TODO: Isto é uma solução temporária para lidar com o caso de um usuário que é gerente
    # Quando um gerente acessa o relatório, ele deve ver os dados de sua equipe,
    # E também dever poder ver os seus próprios dados.
    # Para isso, será implementada futuramente um query parameter para indicar o tipo de visualização.
    # Poderá ser VIEW_TYPE.INDIVIDUAL ou VIEW_TYPE.TEAM
    
    if is_manager:
        role_id = ROLES.COMPANY_ADMIN.value
        department = claims.get('department', None)
    
    try:
        risk_matrix = get_risk_matrix(scheduling_id=scheduling_id, role_id=role_id, department=department)
        participant_count = get_test_participant_count(scheduling_id=scheduling_id, role_id=role_id, department=department)
        average_satisfaction = get_average_satisfaction(scheduling_id=scheduling_id, role_id=role_id, department=department)
        risk_index = get_risk_index(risk_matrix)
        risk_by_department = get_risk_by_department(scheduling_id=scheduling_id, role_id=role_id)
        
        current_month = datetime.datetime.now().month
        current_year = datetime.datetime.now().year
        
        return jsonify({
            "riskMatrix": risk_matrix,
            "participantCount": participant_count,
            "averageSatisfaction": average_satisfaction,
            "riskIndex": risk_index,
            "riskByDepartment": risk_by_department,
            "currentMonth": current_month,
            "currentYear": current_year,
            "department": department
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500
