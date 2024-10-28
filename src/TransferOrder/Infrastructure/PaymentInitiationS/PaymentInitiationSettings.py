from enum import Enum
import os

class PaymentInitiationSettings(str, Enum):
    PAYMENT_INITIATION_S_URL:str = os.getenv('PAYMENT_INITIATION_S_URL')
    PAYMENT_INITIATION_S_CONTEXT:str = os.getenv('PAYMENT_INITIATION_S_CONTEXT')