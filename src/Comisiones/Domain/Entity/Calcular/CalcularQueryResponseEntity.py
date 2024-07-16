from Comisiones.Domain.Entity.Calcular.CalcularQueryDataEntity import CalcularQueryResponseEntity
from Comisiones.Domain.Entity.Calcular.CalcularFieldErrorEntity import CalcularFieldErrorEntity
from pydantic import BaseModel
from typing import Optional


class CalcularQueryResponseEntity (BaseModel):
    success:int | None = 1
    message:str | None = None
    # errors: [FieldErrorEntity] | None = FieldErrorEntity()
    data:CalcularQueryResponseEntity | None = CalcularQueryResponseEntity()