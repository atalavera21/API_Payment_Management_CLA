from Comisiones.Application.Interfaces.IComisionQueryCaseApplication import IComisionesQueryCaseApplication
from Comisiones.Domain.Entity.Calcular.ExecuteInternalTransfersResponse import CommissionCalculateAdapter
from Comisiones.Domain.Entity.Registrar.RegExecuteInternalTransfersResponse import RegExecuteInternalTransfersResponse
from Comisiones.Domain.Entity.Actualizar.ActExecuteInternalTransfersResponse import ActExecuteInternalTransfersResponse
from Comisiones.Domain.Entity.Listar.ListExecuteInternalTransfersResponse import ListExecuteInternalTransfersResponse
from Comisiones.Domain.Interfaces.IComisionesQueryInfrastructure import IComisionesQueryInfrastructure
from Core.Application.Helpers.EasyResponseHelper import EasyResponseHelper
from Core.Domain.Commons.DependencyContainer import get_dependency
from Comisiones.Domain.Entity.Listar.ListarQueryDataEntity import  CommisionIdentifierAdapter
class ComisionesQueryCase(IComisionesQueryCaseApplication):
    def __init__(self):
        self.__client_repo:IComisionesQueryCaseApplication = get_dependency(IComisionesQueryInfrastructure)
        self.__easy_response= EasyResponseHelper()
    

    #Calcular
    async def post_comision_calcular(self, channelIdentification: str, messageIdentification: str, body)->CommissionCalculateAdapter:
        # do some validations
        result = await self.__client_repo.post_comision_calcular(channelIdentification, messageIdentification, body)

        if result.Content is not None:
            return self.__easy_response.EasySuccessRespond(result.Content)     
        return self.__easy_response.EasyErrorRespond(str(result.StatusCode),result.Url)  
    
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