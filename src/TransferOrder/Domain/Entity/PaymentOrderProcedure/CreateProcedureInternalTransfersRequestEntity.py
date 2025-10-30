from pydantic import BaseModel
from typing import List, Optional


class PartyReferenceEntity(BaseModel):
    Identification: int

class AccountHolderEntity(BaseModel):
    CustomerIdentificationNumber: int
    SignatureRequiredIndicator: bool
    PayerIndicator: bool

class FeeTransactionEntity(BaseModel):
    FeeTypeIdentification: int
    AppliedFeeAmount: float

class AccountDetailsEntity(BaseModel):
    AccountIdentification: int

class BankOperationEntity(BaseModel):
    CustomerIndicator: bool

class PayeeEntity(BaseModel):
    AccountDetails: AccountDetailsEntity
    BankOperation: BankOperationEntity

class CurrencyDetailsEntity(BaseModel):
    CurrencyInternalIdentifier: int

class PayerEntity(BaseModel):
    AccountDetails: AccountDetailsEntity
    CurrencyDetails: CurrencyDetailsEntity

class BranchEntity(BaseModel):
    BranchIdentification: int

class TransactionEntity(BaseModel):
    AdditionalInformation: Optional[str] = None

class CreateProcedureInternalTransfersEntity(BaseModel):
    PartyReference: PartyReferenceEntity
    AccountHolders: List[AccountHolderEntity]
    FeesTransaction: List[FeeTransactionEntity]
    Payee: PayeeEntity
    Payer: PayerEntity
    Branch: BranchEntity
    PaymentTransactionAmount: float
    PaymentTransactionPurposeIdentifier: int
    Transaction: Optional[TransactionEntity]=None

class CreateProcedureInternalTransfersRequestEntity(BaseModel):
    CreateProcedureInternalTransfers: CreateProcedureInternalTransfersEntity
