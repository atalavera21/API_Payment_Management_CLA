from typing import Optional
from TransferOrder.Infrastructure.FraudDetectorInfrastructure.FraudDetectorSetting import FraudDetectorSetting
from Core.Domain.Commons.CognitoTokenCacheCommon import CognitoTokenCacheCommon
from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity
from Core.Application.Interfaces.IHttpClientApplication import IHttpClientApplication
from Core.Domain.Commons.DependencyContainer import get_dependency

class AuthCognito:

    def __init__(self):
        self.__http_client: IHttpClientApplication = get_dependency(IHttpClientApplication)

    async def get_token(self) -> Optional[str]:
        try:
            cached_token = CognitoTokenCacheCommon.get()
            if cached_token:
                return cached_token

            cognito_url = FraudDetectorSetting.COGNITO_AUTH_URL.value
            cognito_token = FraudDetectorSetting.COGNITO_AUTH_TOKEN.value
            cognito_type = FraudDetectorSetting.COGNITO_AUTH_TYPE.value

            if cognito_url in (None, "None") or cognito_token in (None, "None") or cognito_type in (None, "None"):
                return None

            body_dict = {
                "grant_type": cognito_type
            }

            self.__http_client.http(cognito_url).endpoint("/oauth2/token").headers({
                "Content-Type": "application/x-www-form-urlencoded",
                "Authorization": f"Basic {cognito_token}",
                "Cookie": "XSRF-TOKEN=388c0546-2980-4225-8971-4db56d59dc70"
            })

            result: Optional[HttpResponseEntity] = await self.__http_client.post_form(body=body_dict)

            if result is None or result.StatusCode != 200:
                return None

            access_token = result.Content.get("access_token")
            expires_in = result.Content.get("expires_in")

            CognitoTokenCacheCommon.set(access_token, expires_in)

            return access_token

        except Exception:
            return None
