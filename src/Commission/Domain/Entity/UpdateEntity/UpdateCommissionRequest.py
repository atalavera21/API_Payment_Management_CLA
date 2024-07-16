from pydantic import BaseModel
from .UpdateExternalTransfersEntity import UpdateExternalTransfersEntity
from typing import Optional

class UpdateCommissionRequest(BaseModel):
    UpdateExternalTransfers: Optional[UpdateExternalTransfersEntity]=None