from typing import Optional, List
from pydantic import BaseModel

class BianErrorResponseEntity (BaseModel):
    status_code: Optional[str] = None
    message: Optional[str] = None
