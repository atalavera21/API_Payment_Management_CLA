from typing import Any, Optional
from Core.Application.Adpaters.GlobalErrorAdapter import GlobalErrorAdapter
from pydantic import BaseModel, Field

class ResponseAdapter (BaseModel):
    success:int
    message:str
    errors:list = []
    data:Any = {}
