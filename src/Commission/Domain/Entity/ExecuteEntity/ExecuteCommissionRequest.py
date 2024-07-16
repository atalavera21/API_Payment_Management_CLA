from pydantic import BaseModel
from typing import Optional
from .ExecuteExternalTransfersEntity import ExecuteExternalTransfersEntity

class ExecuteCommissionRequest(BaseModel):
    ExecuteExternalTransfers: Optional[ExecuteExternalTransfersEntity]=None