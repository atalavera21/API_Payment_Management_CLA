from abc import ABC, abstractmethod
from typing import Any, Dict, Optional

from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity

class IPaymentOrderCommandInfrastructure(ABC):
    @abstractmethod
    async def payment_transfer_create(self, channelIdentification:Optional[str], messageIdentification:Optional[str], request_data: Dict[str, Any]) -> HttpResponseEntity:
        pass