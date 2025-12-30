from Core.Application.Adpaters.ResponseBianAdapter import ResponseBianAdapter
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime

#############################
#          REQUEST          #
#############################

class PartyReferenceAdapter(BaseModel):
    Identification: Optional[int]=None

class AccountHolderAdapter(BaseModel):
    CustomerIdentificationNumber: Optional[int]=None
    SignatureRequiredIndicator: Optional[bool]=None
    PayerIndicator: Optional[bool]=None 

class FeeTransactionAdapter(BaseModel):
    FeeTypeIdentification: Optional[str]=None
    AppliedFeeAmount: Optional[float]=None

class AccountDetailsAdapter(BaseModel):
    AccountIdentification: Optional[int]=None

class BankOperationAdapter(BaseModel):
    CustomerIndicator: Optional[bool]=None

class PayeeAdapter(BaseModel):
    AccountDetails: Optional[AccountDetailsAdapter]=None
    BankOperation: Optional[BankOperationAdapter]=None

class CurrencyDetailsAdapter(BaseModel):
    CurrencyInternalIdentifier: Optional[int]=None

class PayerDetailsAdapter(BaseModel):
    AccountDetails: Optional[AccountDetailsAdapter]=None
    CurrencyDetails: Optional[CurrencyDetailsAdapter]=None

class BranchAdapter(BaseModel):
    BranchIdentification: Optional[int]=None

class TransactionAdapter(BaseModel):
    AdditionalInformation: Optional[str]=None

class DeviceTypeInfoAdapter(BaseModel):
    TypeIdentifier: Optional[int] = None

class GeolocationAddressDetailsAdapter(BaseModel):
    LatitudeAddress: Optional[str] = None
    LongitudeAddress: Optional[str] = None

class DeviceAdapter(BaseModel):
    DeviceIdentifier: Optional[str] = None
    Type: Optional[DeviceTypeInfoAdapter] = None
    GeolocationAddressDetails: Optional[GeolocationAddressDetailsAdapter]=None
    DeviceAddress: Optional[str] = None

class CreateInternalTransfersAdapter(BaseModel):
    PartyReference: Optional[PartyReferenceAdapter]=None
    AccountHolders: Optional[List[AccountHolderAdapter]]=None
    FeesTransaction: Optional[List[FeeTransactionAdapter]]=None
    Payee: Optional[PayeeAdapter]=None
    Payer: Optional[PayerDetailsAdapter]=None
    Branch: Optional[BranchAdapter]=None
    PaymentTransactionAmount: Optional[float]=None
    PaymentTransactionPurposeIdentifier: Optional[int]=None
    Transaction: Optional[TransactionAdapter]=None
    Device: Optional[DeviceAdapter] = None

class CreateInternalTransfersRequestAdapter(BaseModel):
    CreateInternalTransfers: Optional[CreateInternalTransfersAdapter]=None

#############################
#          RESPONSE         #
#############################

class AccountBalanceAdapter(BaseModel):
    BalanceType: str
    BalanceAmount: float

class MoneyTransferInstructionAmountAdapter(BaseModel):
    Value: float

class CommissionAmountAdapter(BaseModel):
    Value: float

class CommissionAdapter(BaseModel):
    Amount: CommissionAmountAdapter

class MoneyTransferTransactionAmountAdapter(BaseModel):
    Value: float

class MoneyTransferTransactionAdapter(BaseModel):
    MoneyTransferTransactionAmount: MoneyTransferTransactionAmountAdapter
    MoneyTransferTransactionKardexID: int

class MoneyTransferInstructionAdapter(BaseModel):
    MoneyTransferInstructionKardexID: int
    MoneyTransferInstructionAmount: MoneyTransferInstructionAmountAdapter
    Commission: CommissionAdapter
    TransactionTax: float

class CreateInternalTransfersRes(BaseModel):
    AccountBalances: List[AccountBalanceAdapter]
    MoneyTransferInstruction: MoneyTransferInstructionAdapter
    TransactionDateTime: datetime
    MoneyTransferTransaction: MoneyTransferTransactionAdapter

class CreateInternalTransfersResponseAdapter(ResponseBianAdapter):
    CreateInternalTransfersResponse: Optional[CreateInternalTransfersRes]=None