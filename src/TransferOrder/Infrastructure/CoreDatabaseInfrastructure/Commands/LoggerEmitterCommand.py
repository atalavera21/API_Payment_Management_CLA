from TransferOrder.Domain.Entity.LoggerEmitterEntity import LoggerEmitterEntity
from TransferOrder.Domain.Interfaces.ILoggerEmitterInfrastructure import ILoggerEmitterInfrastructure
from TransferOrder.Infrastructure.CoreDatabaseInfrastructure.CoreDatabaseSetting import CoreDatabaseSetting

from motor.motor_asyncio import AsyncIOMotorCollection

class LoggerEmitterCommand(ILoggerEmitterInfrastructure):
    __db:AsyncIOMotorCollection
    
    def __init__(self) -> None:
        db_context = CoreDatabaseSetting.get_instance()
        self.__db = db_context["LoggerEmitterEntityCollection"]
        
    async def get_log(self, instructionId:str) -> LoggerEmitterEntity | None:
        
        data = await self.__db.find_one({"instructionId": instructionId})
        
        if data == None:
            return None
        
        return LoggerEmitterEntity(
            idLogger=f'{data["_id"]}',
            instructionId=data["instructionId"],
            debtorId=data["cDebtorId"],
            cJsonRequest=data["cJsonRequest"],
            cJsonResponse=data["cJsonResponse"]
        )
        
    async def get_id_log_by_parentId(self, parent_id: str) -> str:
        try:
            data = await self.__db.find_one({"cParentId": parent_id})
        
            if data == None:
                raise Exception(f"No se encontraron datos de consulta")
            
            return data["_id"]
        
        except Exception as ex:
            raise Exception(f"Error al consultar base de datos :: {ex}")