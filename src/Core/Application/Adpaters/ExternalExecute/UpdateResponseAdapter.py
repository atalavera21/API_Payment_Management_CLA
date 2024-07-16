from typing import Any, Optional
from pydantic import BaseModel, Field

class UpdateExternalTransfersResponse (BaseModel):    
    status:int = Field(exclude=True)
    # errors:list[GlobalErrorAdapter] | None = None
    UpdateExternalTransfersResponse:Optional[Any] | None = None