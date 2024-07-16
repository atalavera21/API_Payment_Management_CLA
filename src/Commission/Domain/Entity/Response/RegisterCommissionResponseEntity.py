from pydantic import BaseModel

class RegisterExternalTransfersResponse(BaseModel):
    Code:int
    Message:str

class RegisterCommissionResponseEntity(BaseModel):
    RegisterExternalTransfersResponse: RegisterExternalTransfersResponse