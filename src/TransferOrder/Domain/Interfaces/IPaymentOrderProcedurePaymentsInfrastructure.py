from abc import ABC, abstractmethod
from Core.Domain.Entities.ApiResponses.BaseResponseEntity import BaseResponseEntity
from TransferOrder.Domain.Entity.PaymentOrderProcedure.InitiateProcedurePaymentsRequestEntity import InitiateProcedurePaymentsRequestEntity

class IPaymentOrderProcedurePaymentsInfrastructure(ABC):
    @abstractmethod
    async def payments_initiate(self, channelIdentification: str, messageIdentification: str, requestBody: InitiateProcedurePaymentsRequestEntity) -> BaseResponseEntity:
        pass