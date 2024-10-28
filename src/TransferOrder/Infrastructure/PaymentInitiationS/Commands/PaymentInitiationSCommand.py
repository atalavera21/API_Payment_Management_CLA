from typing import Any, Dict, Optional
from Core.Application.Interfaces.IHttpClientApplication import IHttpClientApplication
from Core.Domain.Commons.DependencyContainer import get_dependency
from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity
from TransferOrder.Domain.Interfaces.IPaymentInitiationSCommandInfrastructure import IPaymentInitiationSCommandInfrastructure
from TransferOrder.Infrastructure.PaymentInitiationS.PaymentInitiationSettings import PaymentInitiationSettings


class PaymentInitiationSCommand(IPaymentInitiationSCommandInfrastructure):
    def __init__(self):
        self.__builder_api_client:IHttpClientApplication = get_dependency(IHttpClientApplication)
        
    async def payment_initiation_retrieve(self, channelIdentification: Optional[str], messageIdentification:Optional[str], request_data: Dict[str, Any]) -> HttpResponseEntity:
        
        self.__builder_api_client.http(PaymentInitiationSettings.PAYMENT_INITIATION_S_URL.value
                                       ).endpoint(f"{PaymentInitiationSettings.PAYMENT_INITIATION_S_CONTEXT.value}/external-transfers/retrieve"
                                       ).headers({
                                            "channelIdentification": channelIdentification,
                                            "messageIdentification": messageIdentification
                                       })
        result:HttpResponseEntity = await self.__builder_api_client.post(body=request_data)
        
        return result