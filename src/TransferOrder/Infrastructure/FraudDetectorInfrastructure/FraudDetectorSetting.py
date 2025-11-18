from enum import Enum
import os

class FraudDetectorSetting(str, Enum):
    FRAUD_DETECTOR_URL: str =os.getenv('FRAUD_DETECTOR_URL')
    COGNITO_AUTH_URL: str =os.getenv('COGNITO_AUTH_URL')
    COGNITO_AUTH_TYPE: str=os.getenv('COGNITO_AUTH_TYPE')
    COGNITO_AUTH_TOKEN: str= os.getenv('COGNITO_AUTH_TOKEN')