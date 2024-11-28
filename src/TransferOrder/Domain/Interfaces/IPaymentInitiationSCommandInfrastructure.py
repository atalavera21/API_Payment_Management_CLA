from abc import ABC, abstractmethod
from typing import Any, Dict, Optional

from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity

class IPaymentInitiationSCommandInfrastructure(ABC):
    @abstractmethod
    async def payment_initiation_retrieve(self, channelIdentification:Optional[str], messageIdentification:Optional[str] , request_data: Dict[str, Any]) -> HttpResponseEntity:
        pass