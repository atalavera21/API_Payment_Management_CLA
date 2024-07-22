from pydantic import BaseModel

class GlobalErrorAdapter(BaseModel):
    code:int
    message:str