from abc import ABC, abstractmethod

from Core.Application.Adpaters import ResponseAdapter
from TransferOrder.Application.Adapters.InitiateProcedurePaymentsAdapter import InitiateProcedurePaymentsRequestAdapter, InitiateProcedurePaymentsResponseAdapter

class IPaymentOrderProcedureApplication(ABC):

    @abstractmethod
    async def get_order_data(self, channelIdentification:str, messageIdentification:str, payment_order_procedure_id:str) -> ResponseAdapter:
        pass
    
    @abstractmethod
    async def payments_initiate(self, channelIdentification: str, messageIdentification: str, body: InitiateProcedurePaymentsRequestAdapter) -> InitiateProcedurePaymentsResponseAdapter:
        pass