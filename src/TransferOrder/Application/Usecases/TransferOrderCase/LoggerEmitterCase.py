from TransferOrder.Domain.Interfaces.ILoggerEmitterInfrastructure import ILoggerEmitterInfrastructure
from TransferOrder.Application.Interfaces.ILoggerApplication import ILoggerApplication
from TransferOrder.Domain.Entity.LoggerEmitterEntity import LoggerEmitterEntity, LoggerEmitterMailDataEntity
from Core.Domain.Commons.DependencyContainer import get_dependency

class LoggerEmitterCase(ILoggerApplication):
    def __init__(self) -> None:
        self.__Mongo: ILoggerEmitterInfrastructure = get_dependency(ILoggerEmitterInfrastructure)
        
    async def get_log(self, instructionId: str) -> LoggerEmitterEntity | None:
        return await self.__Mongo.get_log(instructionId)
    
    async def get_id_log_by_parentId(self, parent_id: str) -> str:
        return await self.__Mongo.get_id_log_by_parentId(parent_id)
    
    async def get_user_email_by_user_id(self, user_id: str) -> LoggerEmitterMailDataEntity | None:
        return await self.__Mongo.get_user_email_by_user_id(user_id)