from abc import ABC, abstractmethod

from TransferOrder.Domain.Entity.RegisterOrderEntity import RegisterOrderEntity
from TransferOrder.Domain.Entity.CreateTransferOrderRequest import CreateTransferOrderRequest
from Core.Application.Adpaters.ResponseAdapter import ResponseAdapter

from Core.Application.Adpaters.ExternalExecute.ExternalResponseAdapter import ExternalResponseAdapter

class ITransferOrderCaseApplication(ABC):

    @abstractmethod
    async def get_transfer_order_data(self, channelIdentification:str, messageIdentification:str, typeOfIdentification:int, identityCardNumber:str, identificationOrContactInformation:int, identificationOrContactValue:str, financialInstitutionIdentification:int, currencyInternalIdentifier:int) -> ResponseAdapter:
        pass

    @abstractmethod
    async def create_transfer_order(self, channelIdentification:str, messageIdentification: str, request:CreateTransferOrderRequest) -> ResponseAdapter:
        pass