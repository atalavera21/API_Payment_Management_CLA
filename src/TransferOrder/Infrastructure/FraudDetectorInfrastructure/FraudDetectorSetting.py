from enum import Enum
import os

class FraudDetectorSetting(str, Enum):
    FRAUD_DETECTOR_URL: str =os.getenv('FRAUD_DETECTOR_URL')
    FRAUD_DETECTOR_TOKEN: str=os.getenv('FRAUD_DETECTOR_TOKEN')