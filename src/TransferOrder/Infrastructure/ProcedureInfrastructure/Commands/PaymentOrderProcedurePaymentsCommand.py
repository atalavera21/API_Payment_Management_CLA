from Core.Application.Interfaces.IHttpClientApplication import IHttpClientApplication
from Core.Domain.Commons.DependencyContainer import get_dependency
from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity
from TransferOrder.Domain.Interfaces.IPaymentOrderProcedurePaymentsInfrastructure import IPaymentOrderProcedurePaymentsInfrastructure
from TransferOrder.Domain.Entity.PaymentOrderProcedure.InitiateProcedurePaymentsRequestEntity import InitiateProcedurePaymentsRequestEntity
from Core.Domain.Entities.ApiResponses.BaseResponseEntity import BaseResponseEntity, BianErrorResponseEntity
from TransferOrder.Infrastructure.ProcedureInfrastructure.ProcedureSetting import ProcedureSettings

class PaymentOrderProcedurePaymentsCommand(IPaymentOrderProcedurePaymentsInfrastructure):
    def __init__(self):
        self.__http_client: IHttpClientApplication = get_dependency(IHttpClientApplication)
        
    async def payments_initiate(self, channelIdentification: str, messageIdentification: str, requestBody: InitiateProcedurePaymentsRequestEntity)->BaseResponseEntity:
        self.__http_client.http(ProcedureSettings.PAYMENT_ORDER_URL.value
            ).endpoint("payment-order-s/v1/procedure/payments/initiate"
            ).headers({
                "channelIdentification": channelIdentification,
                "messageIdentification": messageIdentification,
            })
            
        result: HttpResponseEntity = await self.__http_client.post(body=requestBody.model_dump(exclude_none=True))
        
        return BaseResponseEntity(
            statusCode=result.StatusCode,
            data=result.Content.get('InitiateProcedurePaymentsResponse')
            if result.StatusCode == 200 else None,
            errors=[BianErrorResponseEntity(**item) for item in result.Content.get('errors', [])]
            if result.StatusCode != 200 and result.Content != None and result.Content.get('errors', None) != None and result.StatusCode != 401 else None
        )