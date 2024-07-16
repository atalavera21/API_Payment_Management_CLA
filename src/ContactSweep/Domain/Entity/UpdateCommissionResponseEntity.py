from Commission.Domain.Entity.FieldErrorEntity import FieldErrorEntity
from pydantic import BaseModel

class UpdateExternalTransfersResponse(BaseModel):
    Code:int
    Message:str

class UpdateCommissionResponseEntity(BaseModel):
    UpdateExternalTransfersResponse: UpdateExternalTransfersResponse | None
    error: list[FieldErrorEntity] | None