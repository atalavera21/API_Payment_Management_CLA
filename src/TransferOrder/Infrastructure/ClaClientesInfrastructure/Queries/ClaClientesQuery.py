from typing import Optional
from Core.Application.Interfaces.IHttpClientApplication import IHttpClientApplication
from Core.Domain.Commons.DependencyContainer import get_dependency
from Core.Domain.Entities.ApiResponses.BaseResponseEntity import BaseResponseEntity
from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity
from TransferOrder.Domain.Interfaces.IClaClientesQueryInfrastructure import IClaClientesQueryInfrastructure
from TransferOrder.Infrastructure.ClaClientesInfrastructure.ClaClientesSettings import ClaClientesSettings


class ClaClientesQuery(IClaClientesQueryInfrastructure):
    def __init__(self):
        self.__builder_api_client:IHttpClientApplication = get_dependency(IHttpClientApplication)
        
    async def get_client_data(self, type_of_identification:Optional[str], identity_card_number:Optional[int]) -> HttpResponseEntity:
        
        self.__builder_api_client.http(ClaClientesSettings.CLA_CLIENTES_SERVICE_URL.value
                                    ).endpoint("api/clientes/consulta/cliente"
                                    ).params({
                                        "idTipoDocumento": type_of_identification,
                                        "cDocumento": identity_card_number,
                                        "idUsuario": 0,
                                        "idSectorEconomico": 0,
                                        "isNotCalledByCplx": True
                                    })
                                    
        result:HttpResponseEntity = await self.__builder_api_client.get()
        
        return result
        
        