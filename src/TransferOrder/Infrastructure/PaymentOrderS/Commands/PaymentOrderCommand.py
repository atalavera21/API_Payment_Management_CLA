from typing import Any, Dict, Optional
from Core.Application.Interfaces.IHttpClientApplication import IHttpClientApplication
from Core.Domain.Commons.DependencyContainer import get_dependency
from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity
from TransferOrder.Domain.Interfaces.IPaymentOrderCommandInfrastructure import IPaymentOrderCommandInfrastructure
from TransferOrder.Infrastructure.PaymentOrderS.PaymentOrderSettings import PaymentOrderSettings

class PaymentOrderCommand(IPaymentOrderCommandInfrastructure):
    def __init__(self):
        self.__builder_api_client:IHttpClientApplication = get_dependency(IHttpClientApplication)
        
    async def payment_transfer_create(self, channelIdentification: Optional[str], messageIdentification:Optional[str], request_data: Dict[str, Any]) -> HttpResponseEntity:
        
        self.__builder_api_client.http(PaymentOrderSettings.PAYMENT_ORDER_S_URL.value
                                       ).endpoint(f"{PaymentOrderSettings.PAYMENT_ORDER_S_CONTEXT.value}/external-transfers/create"
                                       ).headers({
                                            "channelIdentification": channelIdentification,
                                            "messageIdentification": messageIdentification
                                       })
        result:HttpResponseEntity = await self.__builder_api_client.post(body=request_data)
        
        return result
    