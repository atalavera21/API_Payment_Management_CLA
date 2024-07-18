from Comisiones.Domain.Entity.Registrar.RegistrarQueryDataEntity import RegistrarQueryDataEntity
from Comisiones.Domain.Entity.Registrar.RegistrarFieldErrorEntity import RegistrarFieldErrorEntity
from pydantic import BaseModel

class RegistrarQueryDataEntity (BaseModel):
    success:int | None = 1
    message:str | None = None
    # errors: [FieldErrorEntity] | None = FieldErrorEntity()
    data:RegistrarQueryDataEntity | None = RegistrarQueryDataEntity()
