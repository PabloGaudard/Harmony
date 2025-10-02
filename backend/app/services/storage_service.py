import os

def save_file(file, company_id, subfolder=None):
    # Verifica se a pasta "storage" existe, se não existir, cria
    if not os.path.exists('storage'):
        os.makedirs('storage')
        
    # Verfifica se a pasta da empresa existe, se não existir, cria
    company_folder = os.path.join('storage', str(company_id))
    if not os.path.exists(company_folder):
        os.makedirs(company_folder)

    if subfolder:
        company_folder = os.path.join(company_folder, subfolder)
        if not os.path.exists(company_folder):
            os.makedirs(company_folder)

    # Salva o arquivo na pasta da empresa
    file_path = os.path.join(company_folder, file.filename)
    file.save(file_path)

    return file_path

def list_files(company_id, subfolder=None):
    # Verifica se a pasta da empresa existe
    company_folder = os.path.join('storage', str(company_id))
    if not os.path.exists(company_folder):
        return []

    if subfolder:
        company_folder = os.path.join(company_folder, subfolder)
        if not os.path.exists(company_folder):
            return []

    # Lista os arquivos na pasta da empresa
    files = os.listdir(company_folder)
    return files

def download_file(company_id, file_name, subfolder=None):
    company_folder = os.path.join('storage', str(company_id))
    if not os.path.exists(company_folder):
        return None

    if subfolder:
        company_folder = os.path.join(company_folder, subfolder)
        if not os.path.exists(company_folder):
            return None

    file_path = os.path.join(company_folder, file_name)
    if not os.path.exists(file_path):
        return None

    return file_path