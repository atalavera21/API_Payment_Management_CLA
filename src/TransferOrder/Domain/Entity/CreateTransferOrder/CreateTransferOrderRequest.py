from pydantic import BaseModel
from typing import Optional

class Account(BaseModel):
    CCIIdentification: Optional[str]

class Debtor(BaseModel):
    Account: Optional[Account]

class Amount(BaseModel):
    Value: Optional[float]

class Commission(BaseModel):
    Amount: Optional[Amount]

class Transaction(BaseModel):
    Amount: Optional[Amount]
    Commission: Optional[Commission]

class MoneyTransferInstruction(BaseModel):
    MoneyTransferInstructionAmount: Optional[Amount]

class PartyReference(BaseModel):
    Identification: Optional[int]

class DeviceEntity(BaseModel):
    Identity: Optional[str] = None
    IpAddress: Optional[str] = None
    DeviceType : Optional[str] = None
    Ubication: Optional[str] = None
    GeolocationLatitude: Optional[str] = None
    GeolocationLongitude: Optional[str] = None

class CreateExternalTransfers(BaseModel):
    Debtor: Optional[Debtor]
    Transaction: Optional[Transaction]
    PartyReference: Optional[PartyReference]
    MoneyTransferInstruction: Optional[MoneyTransferInstruction]
    CurrencyInternalIdentifier: Optional[int]
    Device: Optional[DeviceEntity] = None


class CreateTransferOrderRequest(BaseModel):
    CreateExternalTransfers: Optional[CreateExternalTransfers]
    
    def validate_empty_fields(self):
        empty_fields = []
        for field, value in self:
            if value is None or (isinstance(value, str) and not value.strip()):
                empty_fields.append(field)
        return empty_fields