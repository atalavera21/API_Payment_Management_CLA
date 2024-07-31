from typing import Optional
from pydantic import BaseModel

class FieldErrorEntity(BaseModel):
    status_code: Optional[str]
    status:Optional[str] = None
    message: Optional[str]