from abc import ABC, abstractmethod
from typing import Any, Dict, Optional

from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity

class IPaymentExecutionServiceFeeQueryInfrasctucture(ABC):
    @abstractmethod
    async def external_fees_execute(self, channelIdentification:Optional[str], messageIdentification:Optional[str] , request_data: Dict[str, Any]) -> HttpResponseEntity:
        pass