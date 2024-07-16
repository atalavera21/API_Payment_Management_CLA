from typing import Any, Optional
from pydantic import BaseModel

class ResponseAdapter (BaseModel):
    success:int
    message:str
    errors:list = []
    data:Any = {}