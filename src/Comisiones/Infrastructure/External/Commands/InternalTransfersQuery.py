from Core.Application.Interfaces.IHttpClientApplication import IHttpClientApplication
from Core.Domain.Commons.DependencyContainer import get_dependency
from Core.Domain.Entities import BianErrorResponseEntity, BaseResponseEntity
from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity
from Comisiones.Domain.Interfaces.IInternalTransfersInfrastructure import IInternalTransfersInfrastructure
from Comisiones.Domain.Entity.Calcular.CalcularQueryDataEntity import CalculateCommissionIndentifierAdapter
from Comisiones.Infrastructure.External.ComisionesSetting import ComisionesSetting
from typing import Optional

class InternalTransfersQuery(IInternalTransfersInfrastructure):
    def __init__(self):
        self.__http_client: IHttpClientApplication = get_dependency(IHttpClientApplication)
        
    async def execute_internal_transfers(self, channelIdentification: str, messageIdentification: str, customerIndicator: Optional[bool], customerIdentificationNumber: Optional[int], bodyRequest: CalculateCommissionIndentifierAdapter)->BaseResponseEntity:
        self.__http_client.http(ComisionesSetting.URI_BASE.value
                                ).endpoint("payment-execution-service-fees-s/v1/internal-transfers/execute"
                                ).headers({"channelIdentification": channelIdentification, "messageIdentification": messageIdentification,}
                                )
                                
        if customerIndicator is not None:
            self.__http_client.query("customerIndicator", customerIndicator)
        
        if customerIdentificationNumber is not None:
            self.__http_client.query("customerIdentificationNumber", customerIdentificationNumber)
        
        result: HttpResponseEntity = await self.__http_client.post(body=bodyRequest.model_dump())
        
        return BaseResponseEntity(
            statusCode=result.StatusCode,
            data=result.Content.get("ExecuteInternalTransfersResponse")
            if result.StatusCode == 200 else None,
            errors=[BianErrorResponseEntity(**item) for item in result.Content['errors']]
            if result.StatusCode != 200 and result.Content != None and result.StatusCode != 401 else None
        ) 