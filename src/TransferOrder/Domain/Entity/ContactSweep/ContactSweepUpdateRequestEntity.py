from typing import List, Optional
from pydantic import BaseModel

class IdentifierValue(BaseModel):
    Value: Optional[int]
    
class AccountIdentification(BaseModel):
    IdentifierValue: Optional[IdentifierValue]
    
class Account(BaseModel):
    AccountIdentification: Optional[AccountIdentification]
    CCIIdentification: Optional[str]

class UpdateContactSweepAccount(BaseModel):
    Account: Optional[Account]
    
class ContactSweepUpdateRequestEntity(BaseModel):
    UpdateContactSweepAccount: Optional[UpdateContactSweepAccount]