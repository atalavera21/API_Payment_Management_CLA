from enum import Enum
import os

class PaymentOrderSettings(str, Enum):
    PAYMENT_ORDER_S_URL:str = os.getenv('PAYMENT_ORDER_S_URL')
    PAYMENT_ORDER_S_CONTEXT:str = os.getenv('PAYMENT_ORDER_S_CONTEXT')