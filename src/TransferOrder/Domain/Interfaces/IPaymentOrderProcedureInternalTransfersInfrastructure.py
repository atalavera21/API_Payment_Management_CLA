from TransferOrder.Domain.Entity.PaymentOrderProcedure.CreateProcedureInternalTransfersRequestEntity import CreateProcedureInternalTransfersRequestEntity
from Core.Domain.Entities.ApiResponses.BaseResponseEntity import BaseResponseEntity
from abc import ABC, abstractmethod

class IPaymentOrderProcedureInternalTransfersInfrastructure(ABC):
    @abstractmethod
    async def create(self, channel_identification: str, message_identification: str, request_body: CreateProcedureInternalTransfersRequestEntity) -> BaseResponseEntity:
        pass