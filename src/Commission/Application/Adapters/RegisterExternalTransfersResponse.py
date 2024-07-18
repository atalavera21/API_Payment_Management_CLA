from typing import Any, Optional
from pydantic import BaseModel, Field

class RegisterExternalTransfersResponse (BaseModel):    
    status:int = Field(exclude=True)
    # errors:list[GlobalErrorAdapter] | None = None
    RegisterExternalTransfersResponse:Optional[Any] | None = None