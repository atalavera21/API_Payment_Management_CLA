from TransferOrder.Domain.Entity.FieldErrorEntity import FieldErrorEntity
from pydantic import BaseModel, Field
from typing import List, Optional

class PartyIdentification(BaseModel):
    IdentificationNumber: Optional[int]
    Name: Optional[str]

class Account(BaseModel):
    CCIIdentification: Optional[str]

class PhoneAddress(BaseModel):
    MobileNumber: Optional[str]

class BankOperation(BaseModel):
    CustomerIndicator: Optional[bool]

class Creditor(BaseModel):
    PartyIdentification: Optional[PartyIdentification]
    Account: Optional[Account]
    PhoneAddress: Optional[PhoneAddress]
    BankOperation: Optional[BankOperation]

class Location(BaseModel):
    LocationCode: Optional[int]

class FinancialInstitution(BaseModel):
    Identification: Optional[str]

class CreditorAgent(BaseModel):
    Location: Optional[Location]
    FinancialInstitution: Optional[FinancialInstitution]

class PersonName(BaseModel):
    FullName: Optional[str]

class BankAccount(BaseModel):
    AccountIdentification: Optional[str]
    CCIIdentification: Optional[str]
    ProductIdentification: Optional[int]

class Debtor(BaseModel):
    PersonName: Optional[PersonName]
    BankAccounts: Optional[List[BankAccount]]

class RetrieveExternalTransfersResponse(BaseModel):
    InstructionIdentification: Optional[str]
    Creditor: Optional[Creditor]
    CreditorAgent: Optional[CreditorAgent]
    Debtor: Optional[Debtor]
    
class GetOrderDataResponseEntity(BaseModel):
    RetrieveExternalTransfersResponse: Optional[RetrieveExternalTransfersResponse] | None
    errors: List[FieldErrorEntity] | None