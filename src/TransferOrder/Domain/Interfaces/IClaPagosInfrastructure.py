from abc import ABC, abstractmethod
from Core.Domain.Entities.ApiResponses.BaseResponseEntity import BaseResponseEntity
from TransferOrder.Domain.Entity.ClaPagos.ClaPagosEntity import ClaPagosEntity

class IClaPagosInfrastructure(ABC):
    @abstractmethod
    async def payment_validation(self, body: ClaPagosEntity) -> BaseResponseEntity:
        pass
    
    @abstractmethod
    async def payment_create(self, body: ClaPagosEntity) -> BaseResponseEntity:
        pass