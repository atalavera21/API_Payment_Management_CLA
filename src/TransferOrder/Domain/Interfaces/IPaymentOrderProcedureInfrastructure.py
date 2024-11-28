from abc import ABC, abstractmethod
from typing import Optional
from TransferOrder.Domain.Entity.PaymentOrderProcedure.PaymentOrderProcedureRetrieveResponseEntity import PaymentOrderProcedureRetrieveResponseEntity

class IPaymentOrderProcedureInfrastructure(ABC):
    @abstractmethod
    async def payment_order_procedure_retrieve(self, channelIdentification:Optional[str], messageIdentification:Optional[str], payment_order_procedure_id: str)->PaymentOrderProcedureRetrieveResponseEntity:
        pass