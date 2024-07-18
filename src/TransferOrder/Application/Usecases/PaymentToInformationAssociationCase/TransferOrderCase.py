from Commission.Application.Interfaces.ICommissionCaseApplication import ICommissionCaseApplication
from Commission.Domain.Interfaces.ICommissionInfrastructure import ICommissionInfrastructure
from Commission.Domain.Entity.RetrieveCommissionResponseEntity import RetrieveCommissionResponseEntity
from Commission.Domain.Entity.UpdateEntity.UpdateCommissionRequest import UpdateCommissionRequest
from Commission.Domain.Entity.ExecuteEntity.ExecuteCommissionRequest import ExecuteCommissionRequest
from Commission.Domain.Entity.RegisterEntity.RegisterCommissionRequest import RegisterCommissionRequest
from Commission.Domain.Entity.RegisterCommissionResponseEntity import RegisterCommissionResponseEntity
from Commission.Domain.Entity.UpdateCommissionResponseEntity import UpdateCommissionResponseEntity
from Commission.Domain.Entity.ExecuteCommissionResponseEntity import ExecuteCommissionResponseEntity

from Core.Application.Adpaters.ExternalExecute.ExternalResponseAdapter import ExternalResponseAdapter

from Core.Application.Adpaters.ResponseAdapter import ResponseAdapter
from Core.Application.Adpaters.ComisionesCCE.GlobalErrorAdapter import GlobalErrorAdapter
from Core.Application.Helpers.EasyResponseHelper import EasyResponseHelper
from Core.Domain.Commons.DependencyContainer import get_dependency

from TransferOrder.Application.Interfaces.ITransferOrderCaseApplication import ITransferOrderCaseApplication
from TransferOrder.Domain.Interfaces.ITransferOrderInfrastructure import ITransferOrderInfrastructure
from TransferOrder.Domain.Entity.RegisterOrderEntity import RegisterOrderEntity

class TransferOrderCase(ITransferOrderCaseApplication):
    def __init__(self):
        self.__commission_repo:ITransferOrderInfrastructure = get_dependency(ITransferOrderInfrastructure)
        self.__easy_response= EasyResponseHelper()
    
    async def get_transfer_order_data(self, channelIdentification:str, messageIdentification:str, typeOfIdentification:int, identityCardNumber:str, identificationOrContactInformation:int, identificationOrContactValue:str, financialInstitutionIdentification:int, currencyInternalIdentifier:int) -> ResponseAdapter:
        
        try:
            result:RegisterCommissionResponseEntity = await self.__commission_repo.register_commission(channelIdentification,messageIdentification,request)
        except ConnectionError as ce:
            raise Exception(f"Error de conexión a la BD {ce}")
        except Exception as ex:
            raise Exception(f"Error general interno {ex}")

        if result.RegisterExternalTransfersResponse is not None:
            return self.__easy_response.EasySuccessExternalRespond(result.RegisterExternalTransfersResponse, "register")

        if result.error is not None:
            
            errors = [
                GlobalErrorAdapter(
                    status_code=error.status_code,
                    message=error.message
                ) for error in result.error
            ]
            return self.__easy_response.EasyListErrorRespond(errors)
        
        return self.__easy_response.EasyEmptyRespond()

    async def register_transfer_order(self, channelIdentification:str, messageIdentification: str, commissionCode: str, request:RegisterOrderEntity) -> ResponseAdapter:
        
        try:
            result:UpdateCommissionResponseEntity = await self.__commission_repo.update_commission(channelIdentification,messageIdentification,commissionCode,request)
        except ConnectionError as ce:
            raise Exception(f"Error de conexión a la BD {ce}")
        except Exception as ex:
            raise Exception(f"Error general interno {ex}")

        if result.UpdateExternalTransfersResponse is not None:
            return self.__easy_response.EasySuccessExternalRespond(result.UpdateExternalTransfersResponse, "update")

        if result.error is not None:
            errors = [
                GlobalErrorAdapter(
                    status_code=error.status_code,
                    message=error.message
                ) for error in result.error
            ]
            return self.__easy_response.EasyListErrorRespond(errors)
        
        return self.__easy_response.EasyEmptyRespond()