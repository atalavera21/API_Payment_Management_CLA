from typing import Optional
from pydantic import BaseModel
from datetime import datetime
from typing import List
  #BIANAPI 6 LISTAR
##########################################################
class CommissionType(BaseModel):
    Code: int

class Amount(BaseModel):
    AmountValue: float
    MinimumAmountValue: float
    MaximumAmountValue: float

class TransactionAmount(BaseModel):
    MinimumAmountValue: float
    MaximumAmountValue: float

class Transaction(BaseModel):
    Amount: TransactionAmount
    TransactionReasons: List[int]

class Module(BaseModel):
    ModuleReference: int

class Channel(BaseModel):
    ChannelReference: int

class Product(BaseModel):
    AdditionalProductCode: int
    Module: Module
    Channel: Channel

class Commissions(BaseModel):
    CommissionType: CommissionType
    InterplazaTransactionIndicator: bool
    FixedCommissionIndicator: bool
    DailyFreeOperationCount: bool
    Amount: Amount
    Transaction: Transaction
    Product: Product

class lisServiceFeesInternalTransfers(BaseModel):
    Commissions: Commissions

class RequestBody(BaseModel):
    lisServiceFeesInternalTransfers: lisServiceFeesInternalTransfers

class ResponseBody(BaseModel):
    code: int
    message: str

# Modelo de error
class ErrorDetail(BaseModel):
    status_code: str
    message: str

class ErrorResponse(BaseModel):
    error: List[ErrorDetail]
########################################################## 


class CommisionIdentifierAdapter(BaseModel):
    AdditionalProductCode: int
    ProductChannelReference: Optional[int] = None
    TransactionChannelReference: int
    AccountTypeIdentifier: int
    PersonTypeIdentifier: int
    CurrencyInternalIdentifier: int
    ComissionType: int
    InterplazaIndicator: Optional[bool] = None
    