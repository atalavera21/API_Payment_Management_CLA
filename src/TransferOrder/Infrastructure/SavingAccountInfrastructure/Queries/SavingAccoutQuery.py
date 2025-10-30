from TransferOrder.Domain.Entity.SavingAccount.EvaluateAuthorizationRulesRequestEntity import EvaluateAuthorizationRulesRequestEntity
from TransferOrder.Infrastructure.SavingAccountInfrastructure.SavingAccountSetting import SavingAccountSetting
from Core.Domain.Entities.ApiResponses.BaseResponseEntity import BaseResponseEntity, BianErrorResponseEntity
from TransferOrder.Domain.Interfaces.ISavingAccountInfrastructure import ISavingAccountInfrastructure
from Core.Application.Interfaces.IHttpClientApplication import IHttpClientApplication
from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity
from Core.Domain.Commons.DependencyContainer import get_dependency

class SavingAccountQuery(ISavingAccountInfrastructure):
    def __init__(self):
        self.__http_client: IHttpClientApplication = get_dependency(IHttpClientApplication)
    
    async def evaluate_authorization_rules(self, channel_identification: str, message_identification: str, request_body: EvaluateAuthorizationRulesRequestEntity) -> BaseResponseEntity:
        self.__http_client.http(SavingAccountSetting.SAVING_ACCOUNT_URL.value
            ).endpoint("savings-account-s/v1/authorization-rules/evaluate"
            ).headers({
                "channelIdentification": channel_identification,
                "messageIdentification": message_identification
            })
            
        result: HttpResponseEntity = await self.__http_client.post(body=request_body.model_dump(exclude_none=True))

        return BaseResponseEntity(
            statusCode=result.StatusCode,
            data=result.Content.get('EvaluateAuthorizationRulesResponse', None) if result.StatusCode == 200 else None,
            errors=[BianErrorResponseEntity(**item) for item in result.Content.get('errors', [])]
            if result.StatusCode != 200 and result.Content != None and result.Content.get('errors', None) != None and result.StatusCode != 401 else None
        )