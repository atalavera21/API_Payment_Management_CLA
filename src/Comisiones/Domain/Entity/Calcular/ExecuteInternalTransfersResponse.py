from typing import Any, Optional
from pydantic import BaseModel


class CommissionCalculatedEntity(BaseModel):
    Code: int
    AdditionalInformation: Optional[str] = None
    Amount: Optional[float] = None

class CommissionCalculateAdapter(BaseModel):
    Code: int
    Commission: Optional[CommissionCalculatedEntity]
