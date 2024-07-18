from pydantic import BaseModel
from Commission.Domain.Entity.FieldErrorEntity import FieldErrorEntity
from .RegisterInternalTransferResponse import RegisterInternalTransferResponse

class RegisterResponseEntity (BaseModel):
    errors:list[FieldErrorEntity] | None
    data:RegisterInternalTransferResponse | None
