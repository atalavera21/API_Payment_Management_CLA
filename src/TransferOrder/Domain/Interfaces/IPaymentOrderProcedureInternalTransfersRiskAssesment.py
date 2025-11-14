from TransferOrder.Application.Adapters.CreateInternalTransfersAdapter import CreateInternalTransfersRequestAdapter
from TransferOrder.Domain.Entity.PaymentOrderProcedure.CreateProcedureInternalTransfersRequestEntity import CreateProcedureInternalTransfersRequestEntity
from Core.Domain.Entities.ApiResponses.BaseResponseEntity import BaseResponseEntity
from abc import ABC, abstractmethod

class IPaymentOrderProcedureInternalTransfersRiskAssesment(ABC):
    @abstractmethod
    async def evaluate_risk(self, channel_identification: str, message_identification: str, request_body: CreateProcedureInternalTransfersRequestEntity, request_internal: CreateInternalTransfersRequestAdapter) -> None:
        pass