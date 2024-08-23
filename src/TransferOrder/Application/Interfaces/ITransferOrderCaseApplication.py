from abc import ABC, abstractmethod
from typing import Optional

from TransferOrder.Domain.Entity.CreateTransferOrder.CreateTransferOrderRequest import CreateTransferOrderRequest

from TransferOrder.Domain.Entity.GetDataTransferEntity import GetDataTransferEntity
from TransferOrder.Application.Adapters.ResponseAdapter import ResponseAdapter

from TransferOrder.Domain.Entity.ContactSweepEvaluate.ContactSweepRequestEntity import ContactSweepRequestEntity

class ITransferOrderCaseApplication(ABC):

    @abstractmethod
    async def contact_sweep_evaluate(self, channelIdentification:Optional[str], messageIdentification:Optional[str], request:ContactSweepRequestEntity) -> ResponseAdapter:
        pass

    @abstractmethod
    async def get_transfer_order_data(self, request_data:GetDataTransferEntity) -> ResponseAdapter:
        pass

    @abstractmethod
    async def create_transfer_order(self, channelIdentification:str, messageIdentification: str, request:CreateTransferOrderRequest) -> ResponseAdapter:
        pass