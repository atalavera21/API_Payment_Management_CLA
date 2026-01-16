from TransferOrder.Domain.Entity.Device.DeviceEntity import DeviceEntity
from TransferOrder.Domain.Entity.PaymentOrderProcedure.CreateProcedureInternalTransfersRequestEntity import CreateProcedureInternalTransfersRequestEntity
from Core.Domain.Entities.ApiResponses.BaseResponseEntity import BaseResponseEntity
from abc import ABC, abstractmethod

class IPaymentOrderProcedureInternalTransfersRiskAssesment(ABC):
    @abstractmethod
    async def evaluate_risk(self, channel_identification: str, message_identification: str, request_body: CreateProcedureInternalTransfersRequestEntity, device: DeviceEntity) -> BaseResponseEntity:
        pass