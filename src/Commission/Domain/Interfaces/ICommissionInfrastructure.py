from abc import ABC, abstractmethod
from Commission.Domain.Entity.RetrieveCommissionResponseEntity import RetrieveCommissionResponseEntity
from Commission.Domain.Entity.RegisterEntity.RegisterCommissionRequest import RegisterCommissionRequest
from Commission.Domain.Entity.UpdateEntity.UpdateCommissionRequest import UpdateCommissionRequest
from Commission.Domain.Entity.ExecuteEntity.ExecuteCommissionRequest import ExecuteCommissionRequest
from Commission.Domain.Entity.RegisterCommissionResponseEntity import RegisterCommissionResponseEntity
from Commission.Domain.Entity.ExecuteCommissionResponseEntity import ExecuteCommissionResponseEntity
from Commission.Domain.Entity.UpdateCommissionResponseEntity import UpdateCommissionResponseEntity

class ICommissionInfrastructure(ABC):

    @abstractmethod
    async def register_commission(self, channelIdentification:str, messageIdentification:str, request: RegisterCommissionRequest) -> RegisterCommissionResponseEntity:
        pass

    @abstractmethod
    async def update_commission(self, channelIdentification:str, messageIdentification:str, commissionCode:str, request: UpdateCommissionRequest) -> UpdateCommissionResponseEntity:
        pass

    @abstractmethod
    async def retrieve_commission(self, channelIdentification:str, messageIdentification:str, transactionReference:int, transactionChannelReference:int, identificationOrContactInformation:int, interplazaTransactionIndicator: bool, financialInstitutionIdentification: int) -> RetrieveCommissionResponseEntity:
        pass

    @abstractmethod
    async def execute_commission(self, request: ExecuteCommissionRequest, channelIdentification:str, messageIdentification:str) -> ExecuteCommissionResponseEntity:
        pass