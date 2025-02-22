from typing import Any, Optional, List, Union
from pydantic import BaseModel
from Core.Application.Adpaters.ResponseBianAdapter import ResponseBianAdapter

class CommissionCalculatedEntity(BaseModel):
    Code: int
    AdditionalInformation: Optional[str] = None
    Amount: Optional[float] = None

class ExecuteInternalTransfersResponseAdapter(BaseModel):
    Code: int
    Commission: Optional[CommissionCalculatedEntity]


class ExecuteInternalTransfersAppResponseAdapter(BaseModel):
    Commissions: List[CommissionCalculatedEntity]

class CommissionCalculateAdapter(ResponseBianAdapter):
    ExecuteInternalTransfersResponse: Optional[dict] = None   
