from enum import Enum
import os

class MailSettings(str, Enum):
    MAIL_BASE_SERVICE_URL:str = os.getenv('MAIL_BASE_SERVICE_URL')