from pydantic import BaseModel
from typing import Optional
from TransferOrder.Domain.Entity.FieldErrorEntity import FieldErrorEntity

class MoneyTransferInstructionAmount(BaseModel):
    Value: Optional[float]

class MoneyTransferInstruction(BaseModel):
    MoneyTransferInstructionAmount: Optional[MoneyTransferInstructionAmount]

class CreateExternalTransfersResponse(BaseModel):
    ResponseCode: Optional[str]
    InstructionIdentification: Optional[str]
    MoneyTransferInstruction: Optional[MoneyTransferInstruction]
    
class CreateTransferOrderResponse(BaseModel):
    CreateExternalTransfersResponse: Optional[CreateExternalTransfersResponse] | None
    errors: Optional[list[FieldErrorEntity]] | None