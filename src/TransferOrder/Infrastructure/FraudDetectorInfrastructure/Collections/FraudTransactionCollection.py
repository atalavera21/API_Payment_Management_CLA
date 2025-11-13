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

class PartyCollection(BaseModel):
    PartyId: str
    AccountId: str
    AccountNumber: str
    AccountType: str


class ChannelCollection(BaseModel):
    ChannelType: str
    ChannelIdentifier: str
    ApplicationVersion: Optional[str] = None


class DeviceCollection(BaseModel):
    DeviceId: str
    DeviceType: str
    OperatingSystem: Optional[str] = None


class GeographicLocationCollection(BaseModel):
    Latitude: str
    Longitude: str


class NetworkLocationCollection(BaseModel):
    IpAddress: str
    NetworkType: str


class LocationCollection(BaseModel):
    GeographicLocation: GeographicLocationCollection
    NetworkLocation: NetworkLocationCollection

class EvaluateOperationReviewTransactionCollection(BaseModel):
    Transaction: TransactionCollection
    InitiatingParty: PartyCollection
    CounterParty: PartyCollection
    Channel: ChannelCollection
    Device: DeviceCollection
    Location: LocationCollection

class FraudTransactionCollection(BaseModel):
    EvaluateOperationReviewTransaction: EvaluateOperationReviewTransactionCollection