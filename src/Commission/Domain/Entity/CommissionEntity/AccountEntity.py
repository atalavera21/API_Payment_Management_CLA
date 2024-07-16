from pydantic import BaseModel
from typing import Optional

class AccountIdentificationValue(BaseModel):
    Value: Optional[int]

class ExecuteAccountIdentification(BaseModel):
    IdentifierValue: Optional[AccountIdentificationValue]

class AccountType(BaseModel):
    AccountTypeValue: Optional[str]
    AccountTypeIdentifier: Optional[int]

class AccountEntity(BaseModel):
    AccountIdentification: Optional[ExecuteAccountIdentification]
    AccountType: Optional[AccountType]