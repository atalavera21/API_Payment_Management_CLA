from pydantic import BaseModel
from typing import Optional, List
from TransferOrder.Domain.Entity.FieldErrorEntity import FieldErrorEntity

class PartyIdentification(BaseModel):
    IdentificationNumber: Optional[int] = None
    Name: Optional[str] = None

class CreditorAccount(BaseModel):
    CCIIdentification: Optional[str] = None

class PhoneAddress(BaseModel):
    MobileNumber: Optional[str] = None

class BankOperation(BaseModel):
    CustomerIndicator: Optional[bool] = None

class Creditor(BaseModel):
    PartyIdentification: Optional[PartyIdentification] = None
    Account: Optional[CreditorAccount] = None
    PhoneAddress: Optional[PhoneAddress] = None
    BankOperation: Optional[BankOperation] = None

class Location(BaseModel):
    LocationCode: Optional[int] = None

class FinancialInstitution(BaseModel):
    Identification: Optional[str] = None

class CreditorAgent(BaseModel):
    Location: Optional[Location] = None
    FinancialInstitution: Optional[FinancialInstitution] = None

class PersonName(BaseModel):
    FullName: Optional[str] = None

class BankAccount(BaseModel):
    AccountIdentification: Optional[str] = None
    CCIIdentification: Optional[str] = None
    ProductIdentification: Optional[int] = None

class Debtor(BaseModel):
    PersonName: Optional[PersonName] = None
    BankAccounts: Optional[List[BankAccount]] = None

class RetrieveExternalTransfersResponse(BaseModel):
    InstructionIdentification: Optional[str] = None
    Creditor: Optional[Creditor] = None
    CreditorAgent: Optional[CreditorAgent] = None
    Debtor: Optional[Debtor] = None

class RetrieveExternalTransfersDataResponse(BaseModel):
    RetrieveExternalTransfersDataResponse: RetrieveExternalTransfersResponse | None
    error: list[FieldErrorEntity] | None
    error_flag: Optional[int] = None