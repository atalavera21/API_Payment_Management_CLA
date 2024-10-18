from typing import List
from pydantic import BaseModel

class ErrorEntity(BaseModel):
    code: int
    message: str

class DataEntity(BaseModel):
    respuesta: str

class MailServiceResponseEntity(BaseModel):
    success: int
    message: str
    errors: List[ErrorEntity]
    data: DataEntity