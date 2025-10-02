from app.services.user_service import upsert_users_from_excel
from app.services.storage_service import save_file, list_files, download_file
from flask_jwt_extended import get_jwt, jwt_required
from flask import Blueprint, request, send_file
import os

storage_bp = Blueprint('storage', __name__, url_prefix='/storage')

@storage_bp.before_request
@jwt_required()
def require_jwt():
    pass

# route to print current folder
@storage_bp.route('/current_folder', methods=['GET'])
def current_folder():
    current_folder = os.getcwd()
    return {"current_folder": current_folder}, 200

# route to save file
@storage_bp.route('/save_file', methods=['POST'])
def save_file_route():
    try:
        claims = get_jwt()
        company_id = request.form.get('company_id') or claims.get('company_id')        
        upsert_users = request.form.get('upsert_users')
        subfolder = request.form.get('subfolder')
        file = request.files['file']
        
        if not file:
            return {"error": "Arquivo não fornecido"}, 400

        file_path = save_file(file, company_id, subfolder)
        
        if upsert_users:
            upsert_users_from_excel(file, company_id)
        
        return {"file_path": file_path}, 200
    except Exception as e:
        return {"error": str(e)}, 500

@storage_bp.route('/list_files', methods=['GET'])
def list_files_route():
    try:
        claims = get_jwt()
        company_id = request.args.get('company_id') or claims.get('company_id')
        subfolder = request.args.get('subfolder')
        
        files = list_files(company_id, subfolder)
        
        return {"files": files}, 200
    except Exception as e:
        return {"error": str(e)}, 500

@storage_bp.route('/download_file', methods=['GET'])
def download_file_route():
    try:
        claims = get_jwt()
        company_id = request.args.get('company_id') or claims.get('company_id')
        file_name = request.args.get('file_name')
        subfolder = request.args.get('subfolder')
        
        file_path = download_file(company_id, file_name, subfolder)
        
        if not file_path:
            return {"error": "Arquivo não encontrado"}, 404
        
        # return {"file_path": file_path}, 200
        return send_file(os.path.abspath(file_path), as_attachment=True)

    except Exception as e:
        return {"error": str(e)}, 500
    
    