from TransferOrder.Application.Adapters.CreateInternalTransfersAdapter import CreateInternalTransfersRequestAdapter, CreateInternalTransfersResponseAdapter
from abc import ABC, abstractmethod

class IInternalTransfersCaseApplication(ABC):
    @abstractmethod
    async def create_internal_transfers(self, channel_identification: str, message_identification: str, create_internal_transfers_request: CreateInternalTransfersRequestAdapter) -> CreateInternalTransfersResponseAdapter:
        pass