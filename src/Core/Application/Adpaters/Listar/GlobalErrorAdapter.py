from pydantic import BaseModel

from typing import List

class ErrorModel(BaseModel):
    status_code: str
    message: str

class GlobalErrorAdapter (BaseModel):
    error: List[ErrorModel]