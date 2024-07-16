from typing import Optional
from pydantic import BaseModel

class FieldErrorAdapter(BaseModel):
    code:int
    message:str
    field:Optional[str]