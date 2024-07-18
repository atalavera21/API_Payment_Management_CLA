from pydantic import BaseModel

class RegisterInternalTransferResponse(BaseModel):
    Code:int
    Message:str