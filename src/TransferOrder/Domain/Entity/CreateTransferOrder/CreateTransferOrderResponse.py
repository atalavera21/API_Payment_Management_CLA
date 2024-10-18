from decimal import Decimal
from pydantic import BaseModel
from typing import Optional, List
from TransferOrder.Domain.Entity.FieldErrorEntity import FieldErrorEntity

class Balance(BaseModel):
    BalanceType: str
    BalanceAmount: str

class MoneyTransferInstructionAmount(BaseModel):
    Value: float

class CommissionAmount(BaseModel):
    Value: float

class Commission(BaseModel):
    Amount: CommissionAmount

class MoneyTransferInstruction(BaseModel):
    MoneyTransferInstructionAmount: MoneyTransferInstructionAmount
    Commission: Commission
    TransactionTax: float

class MoneyTransferTransactionAmount(BaseModel):
    Value: float

class MoneyTransferTransaction(BaseModel):
    MoneyTransferTransactionAmount: MoneyTransferTransactionAmount

class CreateExternalTransfersResponse(BaseModel):
    ResponseCode: str
    InstructionIdentification: str
    TransactionDateTime: str
    AccountBalances: List[Balance]
    MoneyTransferInstruction: MoneyTransferInstruction
    MoneyTransferTransaction: MoneyTransferTransaction
    
class CreateTransferOrderResponse(BaseModel):
    CreateExternalTransfersResponse: Optional[CreateExternalTransfersResponse] | None
    errors: Optional[list[FieldErrorEntity]] | None
    
    def dict(self, *args, **kwargs):
        original_dict = super().model_dump(*args, **kwargs)
        if self.CreateExternalTransfersResponse is not None:
            original_dict.pop('errors', None)
        if self.errors is not None:
            original_dict.pop('CreateExternalTransfersResponse', None)
        return original_dict