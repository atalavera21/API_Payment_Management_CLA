from pydantic import BaseModel
from typing import Optional

class AccountType(BaseModel):
    AccountTypeIdentifier: Optional[int] = None

class Account(BaseModel):
    AccountType: Optional[AccountType] = None

class PersonType(BaseModel):
    PersonTypeIdentifier: Optional[int] = None

class PersonIdentification(BaseModel):
    PersonType: Optional[PersonType] = None

class Module(BaseModel):
    ModuleReference: Optional[int] = None

class Channel(BaseModel):
    ChannelReference: Optional[int] = None
    ChannelDescription: Optional[str] = None

class Productidentification(BaseModel):
    Identifier: Optional[int] = None

class Product(BaseModel):
    Module: Optional[Module] = None
    Channel: Optional[Channel] = None
    Productidentification: Optional[Productidentification] = None

class CurrencyDetails(BaseModel):
    CurrencyInternalIdentifier: Optional[int] = None
    CurrencyCodeIdentifier: Optional[int] = None
    CurrencyCode: Optional[str] = None
    CurrencyName: Optional[str] = None

class Transaction(BaseModel):
    TransactionTypeIdentifier: Optional[int] = None
    TransactionTypeName: Optional[str] = None
    CurrencyDetails: Optional[CurrencyDetails] = None
    Channel: Optional[Channel] = None

class IdentificationOrContactInformation(BaseModel):
    Identification: Optional[int] = None
    Name: Optional[str] = None

class FinancialInstitution(BaseModel):
    Identification: Optional[str] = None
    Name: Optional[str] = None

class Amount(BaseModel):
    Value: Optional[float] = None

class VariableAmount(BaseModel):
    MinimumValue: Optional[float] = None
    MaximumValue: Optional[float] = None

class Commissions(BaseModel):
    InterplazaTransactionIndicator: Optional[bool] = None
    VariableRateIndicator: Optional[bool] = None
    MonthlyFreeOperationCount: Optional[int] = None
    ActiveCommissionIndicator: Optional[bool] = None
    Amount: Optional[Amount] = None
    VariableAmount: Optional[VariableAmount] = None

class RegisterExternalTransfers(BaseModel):
    Account: Optional[Account] = None
    PersonIdentification: Optional[PersonIdentification] = None
    Product: Optional[Product] = None
    Transaction: Optional[Transaction] = None
    IdentificationOrContactInformation: Optional[IdentificationOrContactInformation] = None
    FinancialInstitution: Optional[FinancialInstitution] = None
    Commissions: Optional[Commissions] = None

class RegisterOrderEntity(BaseModel):
    RegisterExternalTransfers: Optional[RegisterExternalTransfers] = None
    # RegisterExternalTransfers: RegisterExternalTransfers