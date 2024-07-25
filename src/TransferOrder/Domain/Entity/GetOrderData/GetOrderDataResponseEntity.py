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
    LocationCode: Optional[str]

class FinancialInstitution(BaseModel):
    Identification: Optional[str]

class CreditorAgent(BaseModel):
    Location: Optional[Location]
    FinancialInstitution: Optional[FinancialInstitution]

class PersonName(BaseModel):
    FullName: Optional[str]

class AccountType(BaseModel):
    AccountTypeValue: Optional[str] = None
    AccountTypeIdentifier: Optional[int] = None

class BankAccount(BaseModel):
    AccountIdentification: Optional[str]
    AccountType: Optional[AccountType]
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
    
    def dict(self, *args, **kwargs):
        original_dict = super().dict(*args, **kwargs)
        if self.RetrieveExternalTransfersResponse is not None:
            original_dict.pop('errors', None)
        if self.errors is not None:
            original_dict.pop('RetrieveExternalTransfersResponse', None)
        return original_dict