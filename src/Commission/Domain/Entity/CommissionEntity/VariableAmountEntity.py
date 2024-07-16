from pydantic import BaseModel
from typing import Optional

class VariableAmountEntity(BaseModel):
    MinimumValue: Optional[float]=None
    MaximumValue: Optional[float]=None