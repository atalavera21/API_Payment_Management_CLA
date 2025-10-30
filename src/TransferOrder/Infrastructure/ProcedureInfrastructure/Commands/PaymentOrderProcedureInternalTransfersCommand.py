from TransferOrder.Domain.Entity.PaymentOrderProcedure.CreateProcedureInternalTransfersRequestEntity import CreateProcedureInternalTransfersRequestEntity
from TransferOrder.Domain.Interfaces.IPaymentOrderProcedureInternalTransfersInfrastructure import IPaymentOrderProcedureInternalTransfersInfrastructure
from Core.Domain.Entities.ApiResponses.BaseResponseEntity import BaseResponseEntity, BianErrorResponseEntity
from TransferOrder.Infrastructure.ProcedureInfrastructure.ProcedureSetting import ProcedureSettings
from Core.Application.Interfaces.IHttpClientApplication import IHttpClientApplication
from Core.Domain.Commons.DependencyContainer import get_dependency
from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity

class PaymentOrderProcedureInternalTransfersCommand(IPaymentOrderProcedureInternalTransfersInfrastructure):
    def __init__(self):
        self.__http_client: IHttpClientApplication = get_dependency(IHttpClientApplication)
        
    async def create(self, channel_identification: str, message_identification: str, request_body: CreateProcedureInternalTransfersRequestEntity) -> BaseResponseEntity:
        self.__http_client.http(ProcedureSettings.PAYMENT_ORDER_URL.value
            ).endpoint("payment-order-s/v1/procedure/internal-transfers/create"
            ).headers({
                "channelIdentification": channel_identification,
                "messageIdentification": message_identification
            })
        
        result: HttpResponseEntity = await self.__http_client.post(body=request_body.model_dump(exclude_none=True))
        
        return BaseResponseEntity(
            statusCode=result.StatusCode,
            data=result.Content.get('CreateProcedureInternalTransfersResponse') if result.StatusCode == 200 else None,
            errors=[BianErrorResponseEntity(**item) for item in result.Content.get('errors', [])]
            if result.StatusCode != 200 and result.Content != None and result.Content.get('errors', None) != None and result.StatusCode != 401 else None
        )