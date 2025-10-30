from typing import Optional, List
from pydantic import BaseModel, Field
from Core.Application.Adpaters.ResponseBianAdapter import ResponseBianAdapter

#========================================================
# REQUEST
#========================================================
    
class AccountHolderAdapter(BaseModel):
    CustomerIdentificationNumber: int
    SignatureRequiredIndicator: bool
    PayerIndicator: bool
    
class AccountDetailsAdapter(BaseModel):
    AccountIdentification: int
    
class CurrencyDetailsAdapter(BaseModel):
    CurrencyInternalIdentifier: int

class SavingAccountAdapter(BaseModel):
    AccountDetails: AccountDetailsAdapter
    CurrencyDetails: CurrencyDetailsAdapter
    
class AmountAdapter(BaseModel):
    Value: float
    
class AccountBalanceAdapter(BaseModel):
    BalanceType: str
    BalanceAmount: float
    
class PaymentTransactionAmountAdapter(BaseModel):
    FeesAmount: AmountAdapter
    ConceptAmount: AmountAdapter
    DebtAmount: AmountAdapter
    TotalAmount: AmountAdapter
    
class LoanDetailsAdapter(BaseModel):
    Account: AccountDetailsAdapter
    InvoiceNumber: str
    ConsultTrace: str
    PaymentDate: str
    PaymentTime: str
    PaymentTransactionAmount: PaymentTransactionAmountAdapter
    
class InitiateProcedurePaymentsAdapter(BaseModel):
    AccountHolders: List[AccountHolderAdapter]
    SavingAccount: SavingAccountAdapter
    LoanDetails: LoanDetailsAdapter
    
class InitiateProcedurePaymentsRequestAdapter(BaseModel):
    InitiateProcedurePayments: Optional[InitiateProcedurePaymentsAdapter] = Field(None, alias="CreateProcedurePayments")
    
#========================================================
# RESPONSE
#========================================================

class PersonNameAdapter(BaseModel):
    FullName: str
    
class SavingAccountTransactionDetailsAdapter(BaseModel):
    Account: AccountDetailsAdapter
    AccountBalances: List[AccountBalanceAdapter]
    TransactionAmount: AmountAdapter
    TransactionOperationAmount: AmountAdapter
    TransactionTax: float
    TransactionKardexID: int
    
class InitiateProcedurePaymentsResAdapter(BaseModel):
    LoanAccount: AccountDetailsAdapter
    PersonName: PersonNameAdapter
    LoanPaymentIdentification: int
    PaymentTransactionAmount: PaymentTransactionAmountAdapter
    SavingAccountTransactionDetails: SavingAccountTransactionDetailsAdapter
    
class InitiateProcedurePaymentsResponseAdapter(ResponseBianAdapter):
    InitiateProcedurePaymentsResponse: Optional[InitiateProcedurePaymentsResAdapter] = Field(None, alias="CreateProcedurePaymentsResponse")