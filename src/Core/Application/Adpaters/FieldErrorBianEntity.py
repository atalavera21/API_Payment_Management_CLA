from typing import Optional
from pydantic import BaseModel

class FieldErrorBianEntity(BaseModel):
    status_code:str
    message:Optional[str]