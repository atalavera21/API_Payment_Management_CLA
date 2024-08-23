from pydantic import BaseModel
from Commission.Domain.Entity.CommissionEntity.ProductEntity import ProductEntity
from Commission.Domain.Entity.CommissionEntity.TransactionEntity import TransactionEntity
from Commission.Domain.Entity.CommissionEntity.IdentificationOrContactInformationEntity import IdentificationOrContactInformationEntity
from Commission.Domain.Entity.CommissionEntity.FinancialInstitutionEntity import FinancialInstitutionEntity
from Commission.Domain.Entity.CommissionEntity.RegAccountEntity import RegAccountEntity
from Commission.Domain.Entity.CommissionEntity.CommissionsEntity import CommissionsEntity
from Commission.Domain.Entity.CommissionEntity.RegPersonIdentificationEntity import RegPersonIdentification
from typing import Optional

class RegisterExternalTransfersEntity(BaseModel):
    Account: Optional[RegAccountEntity]=None
    PersonIdentification: Optional[RegPersonIdentification]=None
    Product: Optional[ProductEntity]=None
    Transaction: Optional[TransactionEntity]=None
    IdentificationOrContactInformation: Optional[IdentificationOrContactInformationEntity]=None
    FinancialInstitution: Optional[FinancialInstitutionEntity]=None
    Commissions: Optional[CommissionsEntity]=None