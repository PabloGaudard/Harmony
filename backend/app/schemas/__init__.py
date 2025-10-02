class Company_Schema:
    def __init__(self, cnpj, name, phone, address, employeesCount = 1):
        self.cnpj = cnpj
        self.name = name
        self.phone = phone
        self.address = address
        self.employeesCount = employeesCount

class User_Schema:
    def __init__(self, name, email, password, role_id=None):
        self.name = name
        self.email = email
        self.password = password
        self.role_id = role_id
