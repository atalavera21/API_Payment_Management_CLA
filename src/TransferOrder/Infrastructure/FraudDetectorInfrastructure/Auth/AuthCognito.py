from typing import Optional
from TransferOrder.Infrastructure.FraudDetectorInfrastructure.FraudDetectorSetting import FraudDetectorSetting
from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity
from Core.Application.Interfaces.IHttpClientApplication import IHttpClientApplication
from Core.Domain.Commons.DependencyContainer import get_dependency
import datetime
import base64

class AuthCognito:

    token = None
    expires_at = None

    def __init__(self):
        self.__http_client: IHttpClientApplication = get_dependency(IHttpClientApplication)

    async def get_token(self) -> Optional[str]:
        try:
            cached_token = AuthCognito.get()
            if cached_token:
                return cached_token
            
            cognito_url = FraudDetectorSetting.FRAUD_DETECTOR_COGNITO_AUTH_URL.value
            cognito_user = FraudDetectorSetting.FRAUD_DETECTOR_COGNITO_AUTH_USER.value
            cognito_passwd = FraudDetectorSetting.FRAUD_DETECTOR_COGNITO_AUTH_PASSWORD.value
            cognito_scope = FraudDetectorSetting.FRAUD_DETECTOR_COGNITO_AUTH_SCOPE.value
            cognito_type = FraudDetectorSetting.FRAUD_DETECTOR_COGNITO_AUTH_GRANT_TYPE.value

            if cognito_url in (None, "None") or cognito_user in (None, "None") or cognito_passwd in (None, "None") or cognito_scope in (None, "None") or cognito_type in (None, "None"):
                return None
            
            body_dict = {
                "grant_type": cognito_type,
                "scope": cognito_scope
            }
            
            credentials_raw = f"{cognito_user}:{cognito_passwd}"
            credentials_b64 = base64.b64encode(credentials_raw.encode()).decode()

            self.__http_client.http(cognito_url).endpoint("oauth2/token").headers({
                "Authorization": f"Basic {credentials_b64}",
            })

            result: Optional[HttpResponseEntity] = await self.__http_client.post_form(body=body_dict)

            if result is None or result.StatusCode != 200:
                return None

            access_token = result.Content.get("access_token")
            expires_in = result.Content.get("expires_in")

            AuthCognito.set(access_token, expires_in)

            return access_token

        except Exception:
            return None
    
    @staticmethod
    def get():
        if AuthCognito.token and AuthCognito.expires_at:
            if datetime.datetime.utcnow() < AuthCognito.expires_at:
                return AuthCognito.token
        return None

    @staticmethod
    def set(token: str, expires_in_seconds: int):
        AuthCognito.token = token
        AuthCognito.expires_at = (
            datetime.datetime.utcnow() + datetime.timedelta(seconds=expires_in_seconds)
        )


