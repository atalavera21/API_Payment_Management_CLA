from TransferOrder.Domain.Entity.FieldErrorEntity import FieldErrorEntity
from typing import Optional

from pydantic import BaseModel

class RegisterExternalTransfersResponse(BaseModel):
    Code:Optional[int]
    Message:Optional[str]

class RegisterExternalTransfersResponseEntity (BaseModel):
    RegisterExternalTransfersResponseEntity: Optional[RegisterExternalTransfersResponse] | None
    error: Optional[list[FieldErrorEntity]] | None