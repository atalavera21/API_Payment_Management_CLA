from TransferOrder.Domain.Entity.SavingAccount.EvaluateAuthorizationRulesRequestEntity import EvaluateAuthorizationRulesRequestEntity
from Core.Domain.Entities.ApiResponses.BaseResponseEntity import BaseResponseEntity
from abc import ABC, abstractmethod

class ISavingAccountInfrastructure(ABC):
    @abstractmethod
    async def evaluate_authorization_rules(channel_identification: str, message_identification: str, request_body: EvaluateAuthorizationRulesRequestEntity) -> BaseResponseEntity:
        pass