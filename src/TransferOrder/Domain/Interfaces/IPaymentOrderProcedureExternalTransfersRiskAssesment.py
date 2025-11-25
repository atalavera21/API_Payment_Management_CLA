from typing import Any, Dict
from Core.Domain.Entities.ApiResponses.BaseResponseEntity import BaseResponseEntity
from abc import ABC, abstractmethod

from TransferOrder.Domain.Entity.CreateTransferOrder.CreateTransferOrderRequest import DeviceAdapter

class IPaymentOrderProcedureExternalTransfersRiskAssesment(ABC):
    @abstractmethod
    async def evaluate_risk(self, channel_identification: str, message_identification: str, request_body: Dict[str, Any], device: DeviceAdapter, user_identity: str, id_cuenta_debtor:str) -> None:
        pass