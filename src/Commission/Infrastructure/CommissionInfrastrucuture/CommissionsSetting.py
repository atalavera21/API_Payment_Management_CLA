from enum import Enum
class CommissionsSetting(str, Enum):    
    URL_BASE:str = "http://localhost:5234"
    PATH_REGISTER:str = 'payment-execution-service-fees-s/v1/external-transfers/register' 
    PATH_UPDATE:str = 'payment-execution-service-fees-s/v1/external-transfers/update'
    PATH_RETRIEVE:str = 'payment-execution-service-fees-s/v1/external-transfers/retrieve'
    PATH_EXECUTE:str = 'payment-execution-service-fees-s/v1/external-transfers/execute'