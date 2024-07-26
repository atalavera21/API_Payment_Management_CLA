from pydantic import BaseModel
from typing import Optional, List

class AmmountEntity(BaseModel):
    Value: Optional[int]

class CommissionEntity(BaseModel):
    Ammount: Optional[AmmountEntity]

class ChargeBearerEntity(BaseModel):
    BorneByDebtorAgent: Optional[bool]

class ConceptDetail(BaseModel):
    ConceptTypeIdentifier: Optional[int]
    Commission: Optional[CommissionEntity]
    ChargeBearer: Optional[ChargeBearerEntity]

class ConceptDetails(BaseModel):
    ConceptDetails: List[ConceptDetail]