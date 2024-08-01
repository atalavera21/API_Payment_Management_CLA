from pydantic import BaseModel
from typing import Optional

class Amount(BaseModel):
    Value: float

class Commission(BaseModel):
    Amount: Amount

class FinancialInstitution(BaseModel):
    Identification: str
    Name: str

class ChargeBearer(BaseModel):
    BorneByDebtorAgent: bool

class CommissionsDetails(BaseModel):
    TransactionScopeTypeName: Optional[str]
    ConceptTypeIdentifier: str
    ConceptName: str
    ConceptDescription: str
    FinancialInstitution: FinancialInstitution
    Commission: Commission
    ChargeBearer: ChargeBearer
    
class ConceptDetailsEntity(BaseModel):
    itf: Optional[CommissionsDetails] | None = None
    cce_commission: Optional[CommissionsDetails] | None = None
    cla_commission: Optional[CommissionsDetails] | None = None