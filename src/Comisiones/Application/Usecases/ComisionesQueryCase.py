from Comisiones.Application.Interfaces.IComisionQueryCaseApplication import IComisionesQueryCaseApplication
from Comisiones.Domain.Entity.Calcular.ExecuteInternalTransfersResponse import CommissionCalculateAdapter
from Comisiones.Domain.Entity.Registrar.RegExecuteInternalTransfersResponse import RegExecuteInternalTransfersResponse
from Comisiones.Domain.Entity.Actualizar.ActExecuteInternalTransfersResponse import ActExecuteInternalTransfersResponse
from Comisiones.Domain.Interfaces.IInternalTransfersInfrastructure import IInternalTransfersInfrastructure
from Comisiones.Domain.Interfaces.IComisionesQueryInfrastructure import IComisionesQueryInfrastructure
from Core.Application.Helpers.EasyResponseHelper import EasyResponseHelper
from Comisiones.Domain.Entity.Calcular.CalcularQueryDataEntity import CalculateCommissionIndentifierAdapter  
from Core.Domain.Commons.DependencyContainer import get_dependency
from typing import Optional
from Comisiones.Domain.Entity.Listar.ListarQueryDataEntity import  CommisionIdentifierAdapter
from Core.Domain.Entities.ApiResponses.BaseResponseEntity import BaseResponseEntity
from Core.Application.Helpers.EasyBianResponseHelper import EasyBianResponseHelper
from Core.Domain.Commons.MessageException import MessageException

class ComisionesQueryCase(IComisionesQueryCaseApplication):
    def __init__(self):
        self.__client_repo:IComisionesQueryCaseApplication = get_dependency(IComisionesQueryInfrastructure)
        self.__internal_transfers: IInternalTransfersInfrastructure = get_dependency(IInternalTransfersInfrastructure)
        self.__easy_response= EasyResponseHelper()
        self.__easy_bian_response = EasyBianResponseHelper()

    #Calcular
    async def post_comision_calcular(self, channelIdentification: str, messageIdentification: str, customerIndicator: Optional[bool], customerIdentificationNumber: Optional[int], body: CalculateCommissionIndentifierAdapter) -> CommissionCalculateAdapter:
        
        result : BaseResponseEntity = await self.__internal_transfers.execute_internal_transfers(channelIdentification, messageIdentification, customerIndicator, customerIdentificationNumber, body)
        
        if result.statusCode != 200:   
            if result.statusCode == 204:
                return self.__easy_bian_response.easy_empty_respond(CommissionCalculateAdapter)
            elif result.errors:
                return self.__easy_bian_response.easy_general_error_respond(CommissionCalculateAdapter, result.errors, result.statusCode)
            else:
                return self.__easy_bian_response.easy_error_respond("4009", MessageException.getErrorByCode(4009), 400)
            
        return self.__easy_bian_response.easy_success_respond(CommissionCalculateAdapter, result.data)
    
  #registrar
    async def post_comision_registar(self, channelIdentification: str, messageIdentification: str, body)->RegExecuteInternalTransfersResponse:
        # do some validations
        result = await self.__client_repo.post_comision_registar(channelIdentification, messageIdentification, body)
        if result.Content is not None:
            return self.__easy_response.EasySuccessRespond(result.Content)         
        return self.__easy_response.EasyErrorRespond(str(result.StatusCode),result.Url) 
   
#actualizar 

    async def patch_comision_actualizar(self, channelIdentification: str, messageIdentification: str, commission_cod: int, body)->ActExecuteInternalTransfersResponse:
        # do some validations
        result = await self.__client_repo.patch_comision_actualizar(channelIdentification, messageIdentification, commission_cod, body)
        if result.Content is not None:
            return self.__easy_response.EasySuccessRespond(result.Content)
        return self.__easy_response.EasyErrorRespond(str(result.StatusCode),result.Url)
 
#listar 

    async def get_comision_listar(self, channelIdentification: str, messageIdentification: str,input: CommisionIdentifierAdapter):
        result = await self.__client_repo.get_comision_listar(channelIdentification, messageIdentification, input)
        if result.Content is not None:
            return self.__easy_response.EasySuccessRespond(result.Content)
        if result.StatusCode == 204:
            return self.__easy_response.EasyEmptyRespond()
        return self.__easy_response.EasyErrorRespond(str(result.StatusCode),result.Url)