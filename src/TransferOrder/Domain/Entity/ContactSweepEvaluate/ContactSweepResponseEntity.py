from typing import List, Optional
from pydantic import BaseModel
from TransferOrder.Domain.Entity.FieldErrorEntity import FieldErrorEntity

class FinancialInstitution(BaseModel):
    Identification: Optional[str]

class CreditorAgent(BaseModel):
    FinancialInstitution: Optional[FinancialInstitution]

class BankingServiceDetail(BaseModel):
    DirectoryCode: Optional[str]
    CreditorAgent: Optional[CreditorAgent]

class Contact(BaseModel):
    PhoneNumber: Optional[str]

class ContactListItem(BaseModel):
    Contact: Optional[Contact]
    BankingServiceDetails: List[BankingServiceDetail]

class EvaluateContactSweepResponse(BaseModel):
    ResponseCode: Optional[str] | None
    ReasonCode: Optional[str] = None
    ContactList: Optional[List[ContactListItem]] | None

class ContactSweepResponseEntity(BaseModel):
    EvaluateContactSweepResponse: Optional[EvaluateContactSweepResponse] | None
    errors: Optional[List[FieldErrorEntity]] | None
    # sys_api_data: 
    
    def dict(self, *args, **kwargs):
        original_dict = super().dict(*args, **kwargs)
        if self.EvaluateContactSweepResponse is not None:
            original_dict.pop('errors', None)
        if self.errors is not None:
            original_dict.pop('EvaluateContactSweepResponse', None)
        return original_dict