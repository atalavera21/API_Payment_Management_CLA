from pydantic import BaseModel
from .LocationEntity import LocationEntity
from typing import Optional

class FinancialInstitutionExecute(BaseModel):
    Identification: Optional[str]

class CreditorAgentEntity(BaseModel):
    Location: Optional[LocationEntity]
    FinancialInstitution: Optional[FinancialInstitutionExecute]