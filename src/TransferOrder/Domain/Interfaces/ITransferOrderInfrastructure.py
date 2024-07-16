from abc import ABC, abstractmethod

from TransferOrder.Domain.Entity.RegisterOrderEntity import RegisterOrderEntity
from TransferOrder.Domain.Entity.TransferOrderEntity.RetrieveTransferDataEntity import RetrieveExternalTransfersDataResponse
from TransferOrder.Domain.Entity.TransferOrderEntity.RegisterExternalTransfersResponseEntity import RegisterExternalTransfersResponseEntity 
from TransferOrder.Domain.Entity.CreateTransferOrderRequest import CreateTransferOrderRequest
from TransferOrder.Domain.Entity.CreateTransferOrderResponse import CreateTransferOrderResponse

class ITransferOrderInfrastructure(ABC):

    @abstractmethod
    async def get_transfer_order_data(self, channelIdentification:str, messageIdentification:str, typeOfIdentification:int, identityCardNumber:str, identificationOrContactInformation:int, identificationOrContactValue:str, financialInstitutionIdentification:int, currencyInternalIdentifier:int) -> RetrieveExternalTransfersDataResponse:
        pass

    @abstractmethod
    async def register_transfer_order(self, channelIdentification:str, messageIdentification: str, request:CreateTransferOrderRequest) -> CreateTransferOrderResponse:
        pass