from enum import Enum
import os
from Core.Application.Helpers.EncryptDecryptCredentials import EncryptDecryptCredentials

class FraudDetectorSetting(str, Enum):
    credential_encryptor = EncryptDecryptCredentials()

    FRAUD_DETECTOR_RESOURCE_URL = os.getenv("FRAUD_DETECTOR_RESOURCE_URL")
    FRAUD_DETECTOR_COGNITO_AUTH_URL = os.getenv("FRAUD_DETECTOR_COGNITO_AUTH_URL")
    FRAUD_DETECTOR_COGNITO_AUTH_USER = credential_encryptor.desencriptar(os.getenv("FRAUD_DETECTOR_COGNITO_AUTH_USER"))
    FRAUD_DETECTOR_COGNITO_AUTH_PASSWORD = credential_encryptor.desencriptar(os.getenv("FRAUD_DETECTOR_COGNITO_AUTH_PASSWORD"))
    FRAUD_DETECTOR_COGNITO_AUTH_SCOPE = os.getenv("FRAUD_DETECTOR_COGNITO_AUTH_SCOPE")
    FRAUD_DETECTOR_COGNITO_AUTH_GRANT_TYPE = os.getenv("FRAUD_DETECTOR_COGNITO_AUTH_GRANT_TYPE")
