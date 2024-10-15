from abc import ABC, abstractmethod
from TransferOrder.Domain.Entity.LoggerEmitterEntity import LoggerEmitterEntity, LoggerEmitterMailDataEntity

class ILoggerApplication(ABC):

    @abstractmethod
    async def get_log(self, instructionId:str) -> LoggerEmitterEntity | None:
        pass
    
    @abstractmethod
    async def get_id_log_by_parentId(self, parent_id:str) -> str:
        pass
    
    @abstractmethod
    async def get_user_email_by_user_id(self, user_id:str) -> LoggerEmitterMailDataEntity | None:
        pass