from Core.Application.Interfaces.IHttpClientApplication import IHttpClientApplication
from Core.Domain.Commons.DependencyContainer import get_dependency
from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity
from TransferOrder.Domain.Interfaces.IClaPagosInfrastructure import IClaPagosInfrastructure
from Core.Domain.Entities.ApiResponses.BaseResponseEntity import BaseResponseEntity
from TransferOrder.Domain.Entity.ClaPagos.ClaPagosEntity import ClaPagosEntity
from Core.Domain.Entities.ApiResponses.BaseResponseEntity import BaseResponseEntity, BianErrorResponseEntity
from TransferOrder.Infrastructure.ClaPagosInfrastructure.ClaPagosSettings import ClaPagosSettings
from Core import GlobalStates

class ClaPagosCommand(IClaPagosInfrastructure):
    def __init__(self):
        self.__http_client: IHttpClientApplication = get_dependency(IHttpClientApplication)
        
    async def payment_validation(self, body: ClaPagosEntity) -> BaseResponseEntity:
        self.__http_client.http(ClaPagosSettings.OMPREMISE_URL_EXPERIENCE_PAYMENT_SERVICES.value
            ).endpoint("payment-services/1.0/create/payment-validation"
            ).headers({"Authorization": GlobalStates.get_value("tknPaymentVal")})
            
        result = await self.__http_client.post(body=body.model_dump(exclude_none=True))
        
        if result.StatusCode == 200:
            return BaseResponseEntity(
                statusCode=result.Content.get('code', 400),
                data=result.Content.get('data')
                if result.Content.get('code', 400) == 200 else None,
                errors=[BianErrorResponseEntity(**item) for item in result.Content.get('errors', [])]
                if result.Content.get('code', 400) != 200 and result.Content != None and result.Content.get('errors', None) != None  else None
            )
        
        return BaseResponseEntity(
            statusCode=result.StatusCode,
            data=result.Content.get('data')
            if result.StatusCode == 200 else None,
            errors=[BianErrorResponseEntity(**item) for item in result.Content.get('errors', [])]
            if result.StatusCode != 200 and result.Content != None and result.Content.get('errors', None) != None and result.StatusCode != 401 else None
        )
    
    async def payment_create(self, body: ClaPagosEntity) -> BaseResponseEntity:
        self.__http_client.http(ClaPagosSettings.OMPREMISE_URL_EXPERIENCE_PAYMENT_SERVICES.value
            ).endpoint("payment-services/1.0/create/payment"
            ).headers({"Authorization": GlobalStates.get_value("tknPaymentVal")})
            
        result = await self.__http_client.post(body=body.model_dump(exclude_none=True))
        
        statusCode = int(result.Content.get('code', 500))
        
        if result.StatusCode == 200:
            return BaseResponseEntity(
                statusCode=statusCode,
                data=result.Content.get('data')
                if int(result.Content.get('code', '400')) == 200 else None,
                errors=[BianErrorResponseEntity(**item) for item in result.Content.get('errors', [])]
                if int(result.Content.get('code', '400')) != 200 and result.Content != None and result.Content.get('errors', None) != None  else None
            )
        
        return BaseResponseEntity(
            statusCode=result.StatusCode,
            data=result.Content.get('data')
            if result.StatusCode == 200 else None,
            errors=[BianErrorResponseEntity(**item) for item in result.Content.get('errors', [])]
            if result.StatusCode != 200 and result.Content != None and result.Content.get('errors', None) != None and result.StatusCode != 401 else None
        )