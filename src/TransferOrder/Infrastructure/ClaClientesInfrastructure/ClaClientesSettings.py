from enum import Enum
import os

class ClaClientesSettings(str, Enum):
    CLA_CLIENTES_SERVICE_URL:str = os.getenv('CLA_CLIENTES_SERVICE_URL')