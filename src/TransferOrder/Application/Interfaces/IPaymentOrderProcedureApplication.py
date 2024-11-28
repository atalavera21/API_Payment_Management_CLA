from abc import ABC, abstractmethod

from Core.Application.Adpaters import ResponseAdapter

class IPaymentOrderProcedureApplication(ABC):

    @abstractmethod
    async def get_order_data(self, channelIdentification:str, messageIdentification:str, payment_order_procedure_id:str) -> ResponseAdapter:
        pass