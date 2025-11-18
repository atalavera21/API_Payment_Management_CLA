import datetime

class CognitoTokenCacheCommon:
    token = None
    expires_at = None

    @staticmethod
    def get():
        if CognitoTokenCacheCommon.token and CognitoTokenCacheCommon.expires_at:
            if datetime.datetime.utcnow() < CognitoTokenCacheCommon.expires_at:
                return CognitoTokenCacheCommon.token
        return None

    @staticmethod
    def set(token: str, expires_in_seconds: int):
        CognitoTokenCacheCommon.token = token
        CognitoTokenCacheCommon.expires_at = (
            datetime.datetime.utcnow() + datetime.timedelta(seconds=expires_in_seconds)
        )
