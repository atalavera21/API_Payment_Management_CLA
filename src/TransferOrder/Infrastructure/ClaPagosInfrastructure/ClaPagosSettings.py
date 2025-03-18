from enum import Enum
import os

class ClaPagosSettings(str, Enum):
    OMPREMISE_URL_EXPERIENCE_PAYMENT_SERVICES:str = os.getenv('OMPREMISE_URL_EXPERIENCE_PAYMENT_SERVICES')