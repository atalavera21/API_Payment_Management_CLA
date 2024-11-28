# from Core.Application.Adpaters import ResponseAdapter
from Core.Domain.Commons.DependencyContainer import get_dependency
from TransferOrder.Application.Adapters.GlobalErrorAdapter import GlobalErrorAdapter
from TransferOrder.Application.Adapters.ResponseAdapter import ResponseAdapter
from TransferOrder.Application.Helpers.EasyResponseHelper import EasyResponseHelper
from TransferOrder.Application.Interfaces.IPaymentOrderProcedureApplication import IPaymentOrderProcedureApplication
from TransferOrder.Domain.Entity.PaymentOrderProcedure.PaymentOrderProcedureRetrieveResponseEntity import PaymentOrderProcedureRetrieveResponseEntity
from TransferOrder.Domain.Interfaces.IPaymentOrderProcedureInfrastructure import IPaymentOrderProcedureInfrastructure

class PaymentOrderProcedureCase(IPaymentOrderProcedureApplication):
    def __init__(self):
        self.__call_payment_order_procedure: IPaymentOrderProcedureInfrastructure = get_dependency(IPaymentOrderProcedureInfrastructure)
        self.__easy_response= EasyResponseHelper()

    async def get_order_data(self, channelIdentification:str, messageIdentification:str, payment_order_procedure_id:str) -> ResponseAdapter:
        
        try:
            result: PaymentOrderProcedureRetrieveResponseEntity = await self.__call_payment_order_procedure.payment_order_procedure_retrieve(channelIdentification,messageIdentification,payment_order_procedure_id)
        except Exception as ex:
            raise Exception(f"Error al consultar los datos de orden :: {repr(ex)}")
        
        if result.RetrievePaymentOrderProcedureResponse is not None:
            return self.__easy_response.EasySuccessRespond(result.dict())
        if result.errors is not None:
            errors = [GlobalErrorAdapter(status_code=error.status_code, message=error.message) for error in result.errors]
            return self.__easy_response.EasyListErrorRespond(errors)
        
        return self.__easy_response.EasyEmptyRespond()