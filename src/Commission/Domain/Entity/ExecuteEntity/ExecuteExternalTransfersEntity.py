from pydantic import BaseModel
from Commission.Domain.Entity.CommissionEntity.AccountEntity import AccountEntity
from Commission.Domain.Entity.CommissionEntity.PersonIdentificationEntity import PersonIdentification
from Commission.Domain.Entity.CommissionEntity.LocationEntity import LocationEntity
from Commission.Domain.Entity.CommissionEntity.ExecuteTransactionEntity import ExecuteTransactionEntity
from Commission.Domain.Entity.CommissionEntity.ExecuteProductEntity import ExecuteProductEntity
from Commission.Domain.Entity.CommissionEntity.CreditorAgentEntity import CreditorAgentEntity
from Commission.Domain.Entity.CommissionEntity.ExecuteIdentificationOrContactInformationEntity import ExecuteIdentificationOrContactInformationEntity
from typing import Optional

class ExecuteExternalTransfersEntity(BaseModel):
    Account: Optional[AccountEntity]
    PersonIdentification: Optional[PersonIdentification]
    Location: Optional[LocationEntity]
    Transaction: Optional[ExecuteTransactionEntity]
    Product: Optional[ExecuteProductEntity]
    CreditorAgent: Optional[CreditorAgentEntity]
    IdentificationOrContactInformation: Optional[ExecuteIdentificationOrContactInformationEntity]