from pydantic import BaseModel
from typing import Optional
from TransferOrder.Domain.Entity.FieldErrorEntity import FieldErrorEntity

class MoneyTransferInstructionAmount(BaseModel):
    Value: float

class MoneyTransferInstruction(BaseModel):
    MoneyTransferInstructionAmount: MoneyTransferInstructionAmount

class CreateExternalTransfersResponse(BaseModel):
    ResponseCode: str
    InstructionIdentification: str
    MoneyTransferInstruction: MoneyTransferInstruction

class CreateTransferOrderResponse(BaseModel):
    CreateExternalTransfersResponse: CreateExternalTransfersResponse | None
    error: list[FieldErrorEntity] | None
    error_flag: Optional[int] = None