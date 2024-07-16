from typing import Any, Optional
from pydantic import BaseModel

class ResponseBianAdapter (BaseModel):
    status_code:str
    status:str
    message:str
