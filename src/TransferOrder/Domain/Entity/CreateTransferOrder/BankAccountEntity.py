from pydantic import BaseModel
from typing import Optional

class AccountTypeEntity(BaseModel):
    AccountTypeValue: Optional[str] = None
    AccountTypeIdentifier: Optional[int] = None

class BankAccountEntity(BaseModel):
    AccountIdentification: Optional[str] = None
    AccountType: Optional[AccountTypeEntity] = None
    CCIIdentification: Optional[str] = None
    ProductIdentification: Optional[int] = None