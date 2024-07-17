from pydantic import BaseModel

class GlobalErrorAdapter(BaseModel):
    status_code:str
    # status:str
    message:str