from abc import ABC, abstractmethod
from TransferOrder.Domain.Entity.LoggerEmitterEntity import LoggerEmitterEntity

class ILoggerEmitterInfrastructure(ABC):
    @abstractmethod
    async def get_log(self, instructionId:str) -> LoggerEmitterEntity | None:
        pass