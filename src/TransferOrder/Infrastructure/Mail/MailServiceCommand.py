import json
from Core.Application.Interfaces.IHttpClientApplication import IHttpClientApplication
from Core.Domain.Commons.DependencyContainer import get_dependency
from Core.Domain.Entities.ApiResponses.BaseResponseEntity import BaseResponseEntity
from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity
from TransferOrder.Domain.Entity import MailServiceResponse
from TransferOrder.Domain.Entity.BianErrorResponseEntity import BianErrorResponseEntity
from TransferOrder.Domain.Interfaces.IMailServiceInfrastructure import IMailServiceInfrastructure
from TransferOrder.Infrastructure.Mail.MailSettings import MailSettings

class MailServiceCommand(IMailServiceInfrastructure):
    def __init__(self):
        self.__builder_api_client:IHttpClientApplication = get_dependency(IHttpClientApplication)
    
    async def send_mail(self, body:str) -> MailServiceResponse:
        
        result:HttpResponseEntity = await self.__builder_api_client.http(MailSettings.MAIL_BASE_SERVICE_URL.value
                                    ).endpoint("api/mensajes/claMensajes/EnviarCorreo/Unico"
                                    ).post(body=body.model_dump())
        
        return BaseResponseEntity(
            statusCode = result.StatusCode,
            data = json.loads(json.dumps(result.Content)).get('EvaluateContactSweepResponse', {})
            if result.StatusCode == 200 else None,
            errors=[BianErrorResponseEntity(**item) for item in result.Content["errors"]] if result.StatusCode != 200 and result.StatusCode != 204 else None
        )