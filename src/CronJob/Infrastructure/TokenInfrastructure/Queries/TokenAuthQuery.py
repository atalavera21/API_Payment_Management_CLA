from Core.Domain.Commons.DependencyContainer import get_dependency
from Core.Application.Interfaces.IHttpClientApplication import IHttpClientApplication
from Core.Domain.Entities import HttpResponseEntity, BaseResponseEntity
from CronJob.Infrastructure import TokenInfrastructureSetting
from CronJob.Domain.Interfaces import ITokenAuthInfraestructure

from Core.Infrastructure.GlobalState.GlobalState import GlobalStates

class TokenAuthQuery(ITokenAuthInfraestructure):
    def  __init__(self):
        self.__http_client: IHttpClientApplication = get_dependency(IHttpClientApplication)
    
    async def auth_payment_credentials(self):
        try:

            self.__http_client.http(TokenInfrastructureSetting.OMPREMISE_URL_EXPERIENCE_PAYMENT_SERVICES.value
                                ).endpoint("payment-services/1.0/auth/login"
                                ).headers({
                                    "Content-Type": "application/json",
                                })
            print (TokenInfrastructureSetting.PAYMENT_SERVICES_AUTH_USER.value)
            result: HttpResponseEntity = await self.__http_client.post(body={'user':TokenInfrastructureSetting.PAYMENT_SERVICES_AUTH_USER.value,'passwd':TokenInfrastructureSetting.PAYMENT_SERVICES_AUTH_PASS.value})
            print(result)
            
            if result.StatusCode == 200:
                GlobalStates.set_value("tknPaymentVal", 'Bearer ' + result.Content['data']['token'])
                GlobalStates.set_value("tknPaymentExp", (result.Content['data']['expire']*60)-180)
        
        except Exception as ex:
            print("Error en Token: ", ex)

