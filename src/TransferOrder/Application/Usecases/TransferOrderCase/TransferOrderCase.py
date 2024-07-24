from Core.Domain.Commons.DependencyContainer import get_dependency
from typing import Optional

from TransferOrder.Application.Interfaces.ITransferOrderCaseApplication import ITransferOrderCaseApplication
from TransferOrder.Domain.Interfaces.ITransferOrderInfrastructure import ITransferOrderInfrastructure

from TransferOrder.Application.Adapters.ResponseAdapter import ResponseAdapter
from TransferOrder.Application.Adapters.GlobalErrorAdapter import GlobalErrorAdapter
from TransferOrder.Application.Helpers.EasyResponseHelper import EasyResponseHelper

from TransferOrder.Domain.Entity.ContactSweepEvaluate.ContactSweepRequestEntity import ContactSweepRequestEntity
from TransferOrder.Domain.Entity.GetOrderData.GetOrderDataResponseEntity import GetOrderDataResponseEntity
from TransferOrder.Domain.Entity.ContactSweepEvaluate.ContactSweepResponseEntity import ContactSweepResponseEntity
from TransferOrder.Domain.Entity.GetDataTransferEntity import GetDataTransferEntity

from TransferOrder.Domain.Entity.CreateTransferOrder.CreateTransferOrderRequest import CreateTransferOrderRequest
from TransferOrder.Domain.Entity.CreateTransferOrder.CreateTransferOrderResponse import CreateTransferOrderResponse

class TransferOrderCase(ITransferOrderCaseApplication):
    def __init__(self):
        self.__transfer_repo:ITransferOrderInfrastructure = get_dependency(ITransferOrderInfrastructure)
        self.__easy_response= EasyResponseHelper()
    
    async def contact_sweep_evaluate(self, channelIdentification:Optional[str], messageIdentification:Optional[str], request:Optional[ContactSweepRequestEntity]) -> ResponseAdapter:
        
        try:
            result:ContactSweepResponseEntity = await self.__transfer_repo.contact_sweep_evaluate(channelIdentification, messageIdentification, request)
        except Exception as ex:
            raise Exception(f"Error al consultar el barrido :: {repr(ex)}")
        
        if result.EvaluateContactSweepResponse is not None:
            return self.__easy_response.EasySuccessRespond(result.EvaluateContactSweepResponse)
        
        if result.errors is not None:
            errors = [GlobalErrorAdapter(code=error.status_code, message=error.message) for error in result.errors]
            return self.__easy_response.EasyListErrorRespond(errors)
        
        return self.__easy_response.EasyEmptyRespond()
    
    async def get_transfer_order_data(self, request_data:Optional[GetDataTransferEntity]) -> ResponseAdapter:
        
        try:
            result:GetOrderDataResponseEntity = await self.__transfer_repo.get_transfer_order_data(request_data)
        except Exception as ex:
            raise Exception(f"Error general interno :: {str(ex)}")

        if result.RetrieveExternalTransfersResponse is not None:
            return self.__easy_response.EasySuccessRespond(result.RetrieveExternalTransfersResponse)
        
        if result.errors is not None:
            errors = [GlobalErrorAdapter(code=error.status_code, message=error.message) for error in result.errors]
            return self.__easy_response.EasyListErrorRespond(errors)
        
        return self.__easy_response.EasyEmptyRespond()
    
    async def create_transfer_order(self, channelIdentification:str, messageIdentification: str, request:CreateTransferOrderRequest) -> ResponseAdapter:
        
        try:
            result:CreateTransferOrderResponse = await self.__transfer_repo.create_transfer_order(channelIdentification,messageIdentification,request)
        except Exception as ex:
            raise Exception(f"Error general interno {str(ex)}")

        if result.CreateExternalTransfersResponse is not None:
            return self.__easy_response.EasySuccessRespond(result.CreateExternalTransfersResponse)

        if result.errors is not None:
            errors = [GlobalErrorAdapter(code=error.status_code, message=error.message) for error in result.errors]
            return self.__easy_response.EasyListErrorRespond(errors)
        
        return self.__easy_response.EasyEmptyRespond()