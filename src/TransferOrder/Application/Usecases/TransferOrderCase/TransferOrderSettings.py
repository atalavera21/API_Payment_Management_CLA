from enum import Enum
import os

class TransferOrderSettings(str, Enum):
    PAYMENT_COMPANY_CODE:str = os.getenv('PAYMENT_COMPANY_CODE')
    PAYMENT_SERVICE_CODE:str = os.getenv('PAYMENT_SERVICE_CODE')
    PAYMENT_AGENCY_CODE:str = os.getenv('PAYMENT_AGENCY_CODE')
    PAYMENT_CHANNEL_CODE:str = os.getenv('PAYMENT_CHANNEL_CODE')
    PAYMENT_TERMINAL_CODE:str = os.getenv('PAYMENT_TERMINAL_CODE')