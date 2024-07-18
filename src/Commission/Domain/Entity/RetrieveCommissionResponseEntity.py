from Commission.Domain.Entity.FieldErrorEntity import FieldErrorEntity
from Commission.Domain.Entity.Response.RetrieveResponseEntity import RetrieveResponseEntity
from Commission.Domain.Entity.Response.RetrieveExternalTransfersResponse import RetrieveExternalTransfersResponse

from pydantic import BaseModel

class RetrieveCommissionResponseEntity (BaseModel):
    RetrieveExternalTransfersResponse: RetrieveExternalTransfersResponse | None
    error: list[FieldErrorEntity] | None
