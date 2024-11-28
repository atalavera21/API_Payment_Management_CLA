from pydantic import BaseModel
from typing import Optional

class LoggerEmitterEntity(BaseModel):
    idLogger: str
    instructionId: Optional[str] | None
    debtorId: Optional[str] | None
    cJsonRequest: Optional[str] | None
    cJsonResponse: Optional[str] | None
    
class LoggerEmitterMailDataEntity(BaseModel):
    id_corebank_user: int
    reference_transaction_id: str
    corebank_user_email: str