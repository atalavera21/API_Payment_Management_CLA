from pydantic import BaseModel
from typing import List

class FinancialInstitution(BaseModel):
    Identification: str

class DebtorAgent(BaseModel):
    FinancialInstitution: FinancialInstitution

class MessageIdentification(BaseModel):
    CCEHash: str

class Contact(BaseModel):
    CustomerPhoneNumber: str

class RetrieveContactSweep(BaseModel):
    DebtorAgent: DebtorAgent
    MessageIdentification: MessageIdentification
    Contact: Contact
    ContactList: List[str]

class ContactSweepRequest(BaseModel):
    RetrieveContactSweep: RetrieveContactSweep
