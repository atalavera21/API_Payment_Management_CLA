from pydantic import BaseModel
from typing import Optional

class AccountTypeIdentifier(BaseModel):
    AccountTypeIdentifier: Optional[int]=None

class RegAccountEntity(BaseModel):
    AccountType: Optional[AccountTypeIdentifier]=None