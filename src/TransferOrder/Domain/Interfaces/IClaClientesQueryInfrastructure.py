from abc import ABC, abstractmethod
from typing import Optional

from Core.Domain.Entities.ApiResponses.BaseResponseEntity import BaseResponseEntity
from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity

class IClaClientesQueryInfrastructure(ABC):
    @abstractmethod
    async def get_client_data(self, type_of_identification: Optional[str], identity_card_number: Optional[int]) -> HttpResponseEntity:
        pass