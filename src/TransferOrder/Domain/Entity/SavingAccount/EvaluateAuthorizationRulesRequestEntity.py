from pydantic import BaseModel

class IdentifierValueEntity(BaseModel):
    Value: int
    
class AccountIdentificationEntity(BaseModel):
    IdentifierValue: IdentifierValueEntity
    
class AccountEntity(BaseModel):
    AccountIdentification: AccountIdentificationEntity
    
class EvaluateAuthorizationRulesEntity(BaseModel):
    Account: AccountEntity
    
class EvaluateAuthorizationRulesRequestEntity(BaseModel):
    EvaluateAuthorizationRules: EvaluateAuthorizationRulesEntity