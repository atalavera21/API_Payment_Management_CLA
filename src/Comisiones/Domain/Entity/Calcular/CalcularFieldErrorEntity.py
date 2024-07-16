from typing import Optional
from pydantic import BaseModel

class FieldErrorEntity(BaseModel):
    code:str
    field:Optional[str] 
    