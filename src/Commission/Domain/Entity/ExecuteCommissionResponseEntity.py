from typing import List, Optional
from pydantic import BaseModel, Field
from Commission.Domain.Entity.FieldErrorEntity import FieldErrorEntity

class ExecuteAmountEntity(BaseModel):
    Value: float

class ExecuteCommissionEntity(BaseModel):
    Amount: ExecuteAmountEntity

class AgentCommissionEntity(BaseModel):
    Commission: ExecuteCommissionEntity

class ExecuteFinancialInstitutionEntity(BaseModel):
    Identification: int
    Name: str
    ShortName: str

class ChargeBearerEntity(BaseModel):
    BorneByDebtorAgent: bool

class ConceptDetailEntity(BaseModel):
    TransactionScopeTypeName: Optional[str]
    ConceptTypeIdentifier: str
    ConceptName: str 
    ConceptDescription: str
    FinancialInstitution: ExecuteFinancialInstitutionEntity
    Commission: ExecuteCommissionEntity
    ChargeBearer: ChargeBearerEntity

class ExecuteExternalTransfersResponseEntity(BaseModel):
    AccruedFeeAmount: float 
    TransactionTax: str 
    CreditorAgent: AgentCommissionEntity
    DebtorAgent: AgentCommissionEntity
    ConceptDetails: List[ConceptDetailEntity]

class ExecuteCommissionResponseEntity(BaseModel):
    ExecuteExternalTransfersResponseEntity: ExecuteExternalTransfersResponseEntity | None
    error: list[FieldErrorEntity] | None
    error_flag: Optional[int] = None

