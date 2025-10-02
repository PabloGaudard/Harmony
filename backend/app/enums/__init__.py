from enum import Enum

class COMPANIES:
    INDIVIDUAL_TESTS = "052c29e5-6d43-11f0-917d-525400d05380"

class RISK:
    """
    Enum class to represent risk levels.
    """
    BAIXO = "Baixo"
    MEDIO = "Médio"
    ALTO = "Alto"
    CRITICO = "Crítico"


class SCHEDULING_STATUS:
    """
    Enum class to represent scheduling statuses.
    """
    PENDENTE = 1
    FINALIZADO = 2
 
 
class ROLES(Enum):
    # é aquele que tem acesso a tudo
    SYSTEM_ADMIN = 1
    # é aquele que é dono de uma empresa cadastrada no sistema
    COMPANY_ADMIN = 2