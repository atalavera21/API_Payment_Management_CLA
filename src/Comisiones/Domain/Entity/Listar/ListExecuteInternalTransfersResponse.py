from typing import Any, Optional
from pydantic import BaseModel


class Amount(BaseModel):
    Value: float

class Commission(BaseModel):
    Code: int
    AdditionalInformation: str
    Amount: Amount

class ListExecuteInternalTransfersResponse(BaseModel):
    Code: int
    Commission: Commission  
    
