from typing import Any, Optional
from Core.Application.Adpaters.ComisionesCCE.GlobalErrorAdapter import GlobalErrorAdapter
from pydantic import BaseModel, Field

class ErrorResponseAdapter (BaseModel):    
    status:int = Field(exclude=True)
    errors:list[GlobalErrorAdapter] | None = None