from pydantic import BaseModel
from typing import Optional, List
from ContactSweep.Domain.Entity.FieldErrorEntity import FieldErrorEntity

class FinancialInstitution(BaseModel):
    Identification: str

class CreditorAgent(BaseModel):
    FinancialInstitution: FinancialInstitution

class BankingServiceDetail(BaseModel):
    DirectoryCode: str
    CreditorAgent: CreditorAgent

class Contact(BaseModel):
    PhoneNumber: str

class ContactEntry(BaseModel):
    Contact: Contact
    BankingServiceDetails: List[BankingServiceDetail]

class RetrieveContactSweepResponseItem(BaseModel):
    ContactList: List[ContactEntry]

class RetrieveContactSweepResponse(BaseModel):
    RetrieveContactSweepResponse: List[RetrieveContactSweepResponseItem]