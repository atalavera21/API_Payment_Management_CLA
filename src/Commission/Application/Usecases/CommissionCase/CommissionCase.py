from Core.Application.Adpaters.ResponseAdapter import ResponseAdapter
from Core.Application.Helpers.EasyResponseHelper import EasyResponseHelper
from Core.Domain.Commons.DependencyContainer import get_dependency

from Commission.Application.Interfaces.ICommissionCaseApplication import ICommissionCaseApplication
from Commission.Domain.Interfaces.ICommissionInfrastructure import ICommissionInfrastructure
from Commission.Domain.Entity.RetrieveCommissionResponseEntity import RetrieveCommissionResponseEntity
from Commission.Domain.Entity.UpdateEntity.UpdateCommissionRequest import UpdateCommissionRequest
from Commission.Domain.Entity.ExecuteEntity.ExecuteCommissionRequest import ExecuteCommissionRequest
from Commission.Domain.Entity.RegisterEntity.RegisterCommissionRequest import RegisterCommissionRequest
from Commission.Domain.Entity.RegisterCommissionResponseEntity import RegisterCommissionResponseEntity
from Commission.Domain.Entity.UpdateCommissionResponseEntity import UpdateCommissionResponseEntity
from Commission.Domain.Entity.ExecuteCommissionResponseEntity import ExecuteCommissionResponseEntity
from Commission.Application.Adapters.ExternalResponseAdapter import ExternalResponseAdapter
from Commission.Application.Adapters.GlobalErrorAdapter import GlobalErrorAdapter
from Commission.Application.Helpers.EasySuccessResponseHelper import EasySuccessResponseHelper
from Commission.Application.Helpers.EasyErrorResponseHelper import EasyErrorResponseHelper

class CommissionCase(ICommissionCaseApplication):
    def __init__(self):
        self.__commission_repo:ICommissionInfrastructure = get_dependency(ICommissionInfrastructure)
        self.__easy_response = EasyResponseHelper()
        self.__easy_success = EasySuccessResponseHelper()
        self.__easy_error = EasyErrorResponseHelper()
    
    async def register_commission(self, channelIdentification:str, messageIdentification:str, request: RegisterCommissionRequest) -> ResponseAdapter:
        
        try:
            result:RegisterCommissionResponseEntity = await self.__commission_repo.register_commission(channelIdentification,messageIdentification,request)
        except ConnectionError as ce:
            raise Exception(f"Error de conexión a la BD {ce}")
        except Exception as ex:
            raise Exception(f"Error general interno {ex}")

        if result.RegisterExternalTransfersResponse is not None:
            return self.__easy_success.EasySuccessExternalRespond(result.RegisterExternalTransfersResponse, "register")

        if result.error is not None:
            
            errors = [
                GlobalErrorAdapter(
                    status_code=error.status_code,
                    message=error.message
                ) for error in result.error
            ]
            return self.__easy_error.EasyListErrorRespond(errors)
        
        return self.__easy_response.EasyEmptyRespond()

    async def update_commission(self, channelIdentification:str, messageIdentification:str,commissionCode:str,  request: UpdateCommissionRequest) -> ResponseAdapter:
        
        try:
            result:UpdateCommissionResponseEntity = await self.__commission_repo.update_commission(channelIdentification,messageIdentification,commissionCode,request)
        except ConnectionError as ce:
            raise Exception(f"Error de conexión a la BD {ce}")
        except Exception as ex:
            raise Exception(f"Error general interno {ex}")

        if result.UpdateExternalTransfersResponse is not None:
            return self.__easy_success.EasySuccessExternalRespond(result.UpdateExternalTransfersResponse, "update")

        if result.error is not None:
            errors = [
                GlobalErrorAdapter(
                    status_code=error.status_code,
                    message=error.message
                ) for error in result.error
            ]
            return self.__easy_error.EasyListErrorRespond(errors)
        
        return self.__easy_response.EasyEmptyRespond()

    async def retrieve_commission(self, channelIdentification:str, messageIdentification:str, transactionReference:int, transactionChannelReference:int, identificationOrContactInformation:int, interplazaTransactionIndicator: bool, financialInstitutionIdentification: int) -> ResponseAdapter:
        
        try:
            result:RetrieveCommissionResponseEntity = await self.__commission_repo.retrieve_commission(channelIdentification,messageIdentification,transactionReference,transactionChannelReference,identificationOrContactInformation, interplazaTransactionIndicator,financialInstitutionIdentification)
        except ConnectionError as ce:
            raise Exception(f"Error de conexión a la BD {ce}")
        except Exception as ex:
            raise Exception(f"Error general interno {ex}")

        if result.RetrieveExternalTransfersResponse is not None:
            return self.__easy_success.EasySuccessExternalRespond(result.RetrieveExternalTransfersResponse, "retrieve")

        if result.error is not None:
            errors = [
                GlobalErrorAdapter(
                    status_code=error.status_code,
                    message=error.message
                ) for error in result.error
            ]
            return self.__easy_error.EasyListErrorRespond(errors)

        if result.Errors is not None:
            return self.__easy_response.EasyEmptyRespond(result.error)

    async def execute_commission(self, channelIdentification:str, messageIdentification:str, request: ExecuteCommissionRequest) -> ExternalResponseAdapter:
        
        try:
            result:ExecuteCommissionResponseEntity = await self.__commission_repo.execute_commission(channelIdentification,messageIdentification,request)
        except ConnectionError as ce:
            raise Exception(f"Error de conexión a la BD {ce}")
        except Exception as ex:
            raise Exception(f"Error general interno {ex}")

        if result.ExecuteExternalTransfersResponseEntity is not None:
            return self.__easy_success.EasySuccessExternalRespond(result.ExecuteExternalTransfersResponseEntity, "execute")

        # if result.error_flag is not None:
        #     return self.__easy_response.EasyErrorRespond(result.error[0].status_code,result.error[0].message)

        if result.error is not None:
            errors = [
                GlobalErrorAdapter(
                    status_code=error.status_code,
                    message=error.message
                ) for error in result.error
            ]
            return self.__easy_error.EasyListErrorRespond(errors)

        return self.__easy_response.EasyEmptyRespond()