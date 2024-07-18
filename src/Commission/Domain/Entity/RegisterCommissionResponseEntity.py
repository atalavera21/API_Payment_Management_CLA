from Commission.Domain.Entity.FieldErrorEntity import FieldErrorEntity
from typing import Optional


from pydantic import BaseModel

class RegisterExternalTransfersResponse(BaseModel):
    Code:Optional[int]
    Message:Optional[str]

class RegisterCommissionResponseEntity (BaseModel):
    RegisterExternalTransfersResponse: Optional[RegisterExternalTransfersResponse] | None
    error: Optional[list[FieldErrorEntity]] | None