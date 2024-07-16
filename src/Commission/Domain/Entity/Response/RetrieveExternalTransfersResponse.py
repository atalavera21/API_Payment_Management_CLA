from pydantic import BaseModel
from typing import Optional

class FinancialInstitutionIdentification(BaseModel):
    Identification: str
    Name: str

class CurrencyDetails(BaseModel):
    CurrencyInternalIdentifier: int
    CurrencyCodeIdentifier: int
    CurrencyCode: str
    CurrencyName: str

class CreditorAgent(BaseModel):
    FinancialInstitutionIdentification: FinancialInstitutionIdentification

class Amount(BaseModel):
    Value: float

class VariableAmount(BaseModel):
    MinimumValue: float
    MaximumValue: float

class Channel(BaseModel):
    ChannelReference: int
    ChannelDescription: str

class Transaction(BaseModel):
    Code: int
    AdditionalInformation: str
    Channel: Channel

class RetrieveProductIdentification(BaseModel):
    Identifier: Optional[int]

class Product(BaseModel):
    ProductIdentification: Optional[RetrieveProductIdentification]
    Channel: Channel    

class IdentificationOrContactInformation(BaseModel):
    Identification: int
    Name: str

class RetrieveAccountType(BaseModel):
    AccountTypeValue: Optional[str]
    AccountTypeIdentifier: Optional[int]

class RetrieveAccount(BaseModel):
    AccountType: Optional[RetrieveAccountType]

class RetrievePersonType(BaseModel):
    PersonTypeValue: Optional[str]
    PersonTypeIdentifier: Optional[int]

class RetrievePersonIdentification(BaseModel):
    PersonType: Optional[RetrievePersonType]

class Commission(BaseModel):
    Account: Optional[RetrieveAccount]
    PersonIdentification: Optional[RetrievePersonIdentification]
    Code: str
    ActiveComissionIndicator: bool
    MonthlyFreeOperationCount: int
    InterplazaTransactionIndicator: bool
    VariableRateIndicator: bool
    Amount: Amount
    VariableAmount: VariableAmount
    Transaction: Transaction
    Product: Product
    IdentificationOrContactInformation: IdentificationOrContactInformation
    CreditorAgent: CreditorAgent
    CurrencyDetails: CurrencyDetails

class CommissionItem(BaseModel):
    Commission: Commission

class RetrieveExternalTransfersResponse(BaseModel):
    Commissions: list[CommissionItem]