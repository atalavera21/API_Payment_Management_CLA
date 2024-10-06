from typing import List, Optional
from pydantic import BaseModel

from TransferOrder.Domain.Entity.FieldErrorEntity import FieldErrorEntity

class AccountBalance(BaseModel):
    BalanceType: str
    BalanceAmount: str

class Amount(BaseModel):
    Value:Optional[str]

class InterbankSettlement(BaseModel):
    Amount: Optional[Amount]

class TransactionDetails(BaseModel):
    InstructionIdentification: Optional[str]
    ResponseDate: Optional[str]
    ResponseTime: Optional[str]
    TerminalId: Optional[str]
    RetrievalReferenteNumber: Optional[str]
    ResponseCode: Optional[str]
    SettlementDate: Optional[str]
    ReasonCode: Optional[str]
    CreationDate: Optional[str]
    CreationTime: Optional[str]
    InterbankSettlement: Optional[InterbankSettlement]

class RetrievePaymentOrderProcedureResponse(BaseModel):
    KardexPaymentOrderIdentification: Optional[int]
    AccountBalances: Optional[List[AccountBalance]]
    Transaction: Optional[TransactionDetails]

class PaymentOrderProcedureRetrieveResponseEntity(BaseModel):
    RetrievePaymentOrderProcedureResponse: Optional[RetrievePaymentOrderProcedureResponse]
    errors: Optional[List[FieldErrorEntity]]
    
    def dict(self, *args, **kwargs):
        original_dict = super().dict(*args, **kwargs)
        if self.RetrievePaymentOrderProcedureResponse is not None:
            original_dict.pop('errors', None)
        if self.errors is not None:
            original_dict.pop('RetrievePaymentOrderProcedureResponse', None)
        return original_dict
