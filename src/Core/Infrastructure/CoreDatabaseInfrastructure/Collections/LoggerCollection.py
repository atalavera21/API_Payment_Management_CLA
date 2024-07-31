from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class LoggerCollection(BaseModel):
    idPadre: Optional[str] = None
    cApi: str
    cOperation: str
    ckeywords: Optional[str] = None
    dFechaRequest: datetime
    cJsonRequest: str
    dFechaResponse: Optional[datetime] = None
    cJsonResponse: Optional[str] = None
    cInstructionId: Optional[str] = None
    lIsSuccess: bool = False