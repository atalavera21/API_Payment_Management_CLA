from pydantic import BaseModel
from typing import Optional

class CurrencyDetailsCollection(BaseModel):
    CurrencyInternalIdentifier:Optional[int]
    CurrencyName:Optional[str]
    Currency:Optional[str]

class TransactionAmountCollection(BaseModel):
    AmountValue: float
    CurrencyDetails: CurrencyDetailsCollection


class TransactionCollection(BaseModel):
    TransactionId: str
    TransactionType: str
    TransactionAmount: TransactionAmountCollection
    TransactionDateTime: str
    TransactionStatus: str
    TransactionPurpose: Optional[str] = None
    TransactionModality: Optional[str] = None

class PersonNameCollection(BaseModel):
    FullName: Optional[str] = None

class ContactCollection(BaseModel):
    PhoneNumber: Optional[str] = None

class NaturalPersonCollection(BaseModel):
    PersonName: Optional[PersonNameCollection] = None
    Contact: Optional[ContactCollection] = None

class PartyCollection(BaseModel):
    PartyId: Optional[str] = None
    AccountId: str
    AccountNumber: str
    AccountType: Optional[str] = None
    AccountTypeCode: Optional[int] = None
    PartyType: Optional[str] = None
    PartyTypeCode: Optional[int] = None
    NaturalPerson: Optional[NaturalPersonCollection] = None

class ChannelCollection(BaseModel):
    ChannelType: str
    ChannelIdentifier: str
    ChannelCode: int
    ApplicationVersion: Optional[str] = None

class DeviceTypeInfoCollection(BaseModel):
    TypeIdentifier: Optional[int] = 0

class GeolocationAddressDetailsCollection(BaseModel):
    LatitudeAddress: Optional[str] = None
    LongitudeAddress: Optional[str] = None

class DeviceCollection(BaseModel):
    DeviceIdentifier: Optional[str] = None
    Type: DeviceTypeInfoCollection
    GeolocationAddressDetails: GeolocationAddressDetailsCollection
    DeviceAddress: Optional[str] = None

class EvaluateOperationReviewTransactionCollection(BaseModel):
    Transaction: TransactionCollection
    InitiatingParty: PartyCollection
    CounterParty: PartyCollection
    Channel: ChannelCollection
    Device: DeviceCollection

class FraudTransactionCollection(BaseModel):
    EvaluateOperationReviewTransaction: EvaluateOperationReviewTransactionCollection