from pydantic import BaseModel
from typing import Optional, List

class FinancialInstitution(BaseModel):
    Identification: Optional[str]

class DebtorAgent(BaseModel):
    FinancialInstitution: Optional[FinancialInstitution]

class MessageIdentification(BaseModel):
    CCEHash: Optional[str]

class Contact(BaseModel):
    CustomerPhoneNumber: Optional[str]


class RetrieveContactSweep(BaseModel):
    DebtorAgent: Optional[DebtorAgent]
    MessageIdentification: Optional[MessageIdentification]
    Contact: Optional[Contact]
    ContactList: Optional[List[str]]

class ContactSweepRequestEntity(BaseModel):
    RetrieveContactSweep: Optional[RetrieveContactSweep]
    
    def validate_empty_fields(self):
        empty_fields = []
        for field, value in self:
            if value is None or (isinstance(value, str) and not value.strip()):
                empty_fields.append(field)
        return empty_fields