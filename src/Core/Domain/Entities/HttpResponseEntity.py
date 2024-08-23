from typing import Optional
from pydantic import BaseModel

class HttpResponseEntity (BaseModel):
    StatusCode:int
    Content:Optional[dict]
    Headers:Optional[dict]
    Url:str

    