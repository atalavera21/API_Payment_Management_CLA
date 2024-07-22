from typing import Optional
from pydantic import BaseModel

class FieldErrorEntity(BaseModel):
    status_code: str
    status:Optional[str] = None
    message: str