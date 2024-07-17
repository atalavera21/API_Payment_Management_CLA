from typing import Any, Optional
from pydantic import BaseModel, Field

class ExternalResponseAdapter (BaseModel):    
    status:int = Field(exclude=True)
    # errors:list[GlobalErrorAdapter] | None = None
    ExecuteExternalTransfersResponse:Optional[Any] | None = None