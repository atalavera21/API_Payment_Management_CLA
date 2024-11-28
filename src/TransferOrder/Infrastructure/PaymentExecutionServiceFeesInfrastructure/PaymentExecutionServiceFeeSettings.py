from enum import Enum
import os

class PaymentExecutionServiceFeeSettings(str, Enum):
    PAYMENT_EXECUTION_SERVICE_FEE_S_URL:str = os.getenv('PAYMENT_EXECUTION_SERVICE_FEE_S_URL')
    PAYMENT_EXECUTION_SERVICE_FEE_S_CONTEXT:str = os.getenv('PAYMENT_EXECUTION_SERVICE_FEE_S_CONTEXT')