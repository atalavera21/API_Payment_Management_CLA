from Core.Domain.Entities import BaseResponseEntity
from abc import ABC, abstractmethod

class ITokenAuthInfraestructure(ABC):

    @abstractmethod
    async def auth_payment_credentials(self):
        pass