from abc import ABC, abstractmethod
from Core.Domain.Entities import BaseResponseEntity
from Comisiones.Domain.Entity.Calcular.CalcularQueryDataEntity import CalculateCommissionIndentifierAdapter
from typing import Optional

class IInternalTransfersInfrastructure(ABC):
    @abstractmethod
    async def execute_internal_transfers(self, channelIdentification: str, messageIdentification: str, customerIndicator: Optional[bool], bodyRequest: CalculateCommissionIndentifierAdapter)->BaseResponseEntity:
        pass