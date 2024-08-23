from typing import Any, Optional
from pydantic import BaseModel, Field

class RetrieveExternalTransfersResponse (BaseModel):    
    status:int = Field(exclude=True)
    # errors:list[GlobalErrorAdapter] | None = None
    RetrieveExternalTransfersResponse:Optional[Any] | None = None