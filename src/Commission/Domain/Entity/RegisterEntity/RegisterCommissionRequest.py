from pydantic import BaseModel
from .RegisterExternalTransfersEntity import RegisterExternalTransfersEntity
from typing import Optional

class RegisterCommissionRequest(BaseModel):
    RegisterExternalTransfers: Optional[RegisterExternalTransfersEntity]=None