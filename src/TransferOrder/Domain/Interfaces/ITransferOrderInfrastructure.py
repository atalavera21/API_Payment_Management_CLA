from abc import ABC, abstractmethod
from typing import Optional

from TransferOrder.Domain.Entity.GetDataTransferEntity import GetDataTransferEntity
from TransferOrder.Domain.Entity.GetOrderData.GetOrderDataResponseEntity import GetOrderDataResponseEntity
from TransferOrder.Domain.Entity.ContactSweepEvaluate.ContactSweepResponseEntity import ContactSweepResponseEntity
from TransferOrder.Domain.Entity.ContactSweepEvaluate.ContactSweepRequestEntity import ContactSweepRequestEntity
from TransferOrder.Domain.Entity.CreateTransferOrder.CreateTransferOrderRequest import CreateTransferOrderRequest
from TransferOrder.Domain.Entity.CreateTransferOrder.CreateTransferOrderResponse import CreateTransferOrderResponse

class ITransferOrderInfrastructure(ABC):

    @abstractmethod
    async def contact_sweep_evaluate(self, channelIdentification:Optional[str], messageIdentification:Optional[str], request_data:ContactSweepRequestEntity) -> ContactSweepResponseEntity:
        pass
    
    @abstractmethod
    async def get_transfer_order_data(self, request_data:GetDataTransferEntity) -> GetOrderDataResponseEntity:
        pass

    @abstractmethod
    async def create_transfer_order(self, channelIdentification:str, messageIdentification: str, request:CreateTransferOrderRequest) -> CreateTransferOrderResponse:
        pass