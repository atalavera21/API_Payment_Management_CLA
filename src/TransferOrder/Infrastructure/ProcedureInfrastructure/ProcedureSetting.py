from enum import Enum
import os

class ProcedureSettings(str, Enum):
    PAYMENT_ORDER_URL: str = os.getenv('PAYMENT_ORDER_URL')