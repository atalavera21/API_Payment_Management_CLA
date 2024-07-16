from Comisiones.Domain.Entity.Actualizar.ActualizarQueryDataEntity import ActualizarQueryDataEntity
from Comisiones.Domain.Entity.Actualizar.ActualizarFieldErrorEntity import ActualizarFieldErrorEntity
from pydantic import BaseModel

class ActualizarQueryDataEntity (BaseModel):
    success:int | None = 1
    message:str | None = None
    # errors: [FieldErrorEntity] | None = FieldErrorEntity()
    data:ActualizarQueryDataEntity | None = ActualizarQueryDataEntity()
