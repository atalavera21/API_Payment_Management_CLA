from Comisiones.Domain.Entity.Listar.ListarQueryResponseEntity import ListarQueryResponseEntity
from Comisiones.Domain.Entity.Listar.ListarFieldErrorEntity import ListarFieldErrorEntity
from pydantic import BaseModel

class ListarQueryResponseEntity (BaseModel):
    success:int | None = 1
    message:str | None = None
    # errors: [FieldErrorEntity] | None = FieldErrorEntity()
    data:ListarQueryResponseEntity | None = ListarQueryResponseEntity()
