from enum import Enum
import os

class SavingAccountSetting(Enum):
    SAVING_ACCOUNT_URL=os.getenv('PAYMENT_ORDER_URL')