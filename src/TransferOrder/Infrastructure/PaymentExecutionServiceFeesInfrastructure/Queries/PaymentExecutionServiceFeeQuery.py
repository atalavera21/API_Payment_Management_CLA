from typing import Any, Dict, Optional
from Core.Application.Interfaces.IHttpClientApplication import IHttpClientApplication
from Core.Domain.Commons.DependencyContainer import get_dependency
from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity
from TransferOrder.Domain.Interfaces.IPaymentExecutionServiceFeeQueryInfrasctucture import IPaymentExecutionServiceFeeQueryInfrasctucture
from TransferOrder.Infrastructure.PaymentExecutionServiceFeesInfrastructure.PaymentExecutionServiceFeeSettings import PaymentExecutionServiceFeeSettings


class PaymentExecutionServiceFeeQuery(IPaymentExecutionServiceFeeQueryInfrasctucture):
    def __init__(self):
        self.__builder_api_client:IHttpClientApplication = get_dependency(IHttpClientApplication)
        
    async def external_fees_execute(self, channelIdentification: Optional[str], messageIdentification:Optional[str], request_data: Dict[str, Any]) -> HttpResponseEntity:
        
        self.__builder_api_client.http(PaymentExecutionServiceFeeSettings.PAYMENT_EXECUTION_SERVICE_FEE_S_URL.value
                                       ).endpoint(f"{PaymentExecutionServiceFeeSettings.PAYMENT_EXECUTION_SERVICE_FEE_S_CONTEXT.value}/external-transfers/execute"
                                       ).headers({
                                            "channelIdentification": channelIdentification,
                                            "messageIdentification": messageIdentification
                                       })
        result:HttpResponseEntity = await self.__builder_api_client.post(body=request_data)
        
        return result