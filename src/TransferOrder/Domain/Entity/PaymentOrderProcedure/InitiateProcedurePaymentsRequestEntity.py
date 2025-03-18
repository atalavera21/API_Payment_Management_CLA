from typing import Optional, List
from pydantic import BaseModel

class AccountHolderEntity(BaseModel):
    CustomerIdentificationNumber: int
    SignatureRequiredIndicator: bool
    PayerIndicator: bool
    
class FeeTransactionEntity(BaseModel):
    FeeTypeIdentification: int
    AppliedFeeAmount: float
    
class AccountDetailsEntity(BaseModel):
    AccountIdentification: int
    
class CurrencyDetailsEntity(BaseModel):
    CurrencyInternalIdentifier: int

class PayerEntity(BaseModel):
    AccountDetails: AccountDetailsEntity
    CurrencyDetails: CurrencyDetailsEntity
    
class LoanDetailsEntity(BaseModel):
    LoanAccountIdentification: int
    ContactTraceIdentification: str
    PaymentTraceIdentification: str
    TransactionNumberIdentification: str
    
class InitiateProcedurePaymentsEntity(BaseModel):
    LoanDetails: LoanDetailsEntity
    AccountHolders: List[AccountHolderEntity]
    FeesTransaction: List[FeeTransactionEntity]
    Payer: PayerEntity
    PaymentTransactionAmount: float
    
class InitiateProcedurePaymentsRequestEntity(BaseModel):
    InitiateProcedurePayments: InitiateProcedurePaymentsEntity