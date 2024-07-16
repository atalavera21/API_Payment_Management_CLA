from typing import Any, Optional
from Core.Application.Adpaters.FieldErrorBianEntity import FieldErrorBianEntity
from pydantic import BaseModel, Field

class ResponseBianAdapter (BaseModel):    
    status:int = Field(exclude=True)
    errors:list[FieldErrorBianEntity] | None = None
    data:Any | None = None
    
    def dict(self, *args, **kwargs):
        original_dict = super().dict(*args, **kwargs)
        if self.data is not None:
            original_dict.pop('errors', None)
        if self.errors is not None:
            original_dict.pop('data', None)
        return original_dict
