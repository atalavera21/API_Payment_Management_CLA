from abc import ABC, abstractmethod
from TransferOrder.Domain.Entity.LoggerEmitterEntity import LoggerEmitterEntity

class ILoggerApplication(ABC):

    @abstractmethod
    async def get_log(self, instructionId:str) -> LoggerEmitterEntity | None:
        pass
    
    @abstractmethod
    async def get_id_log_by_parentId(self, parent_id:str) -> str:
        pass