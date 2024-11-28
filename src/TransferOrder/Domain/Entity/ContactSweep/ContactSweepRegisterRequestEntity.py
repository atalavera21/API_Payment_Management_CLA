from typing import List, Optional
from pydantic import BaseModel

class PersonIdentification(BaseModel):
    CustomerIdentificationNumber: Optional[int]
    TypeOfIdentification: Optional[int]
    IdentityCardNumber: Optional[str]

class PersonName(BaseModel):
    GivenName: Optional[str]
    FamilyName: Optional[str]
    
class IdentifierValue(BaseModel):
    Value: Optional[int]
    
class AccountIdentification(BaseModel):
    IdentifierValue: Optional[IdentifierValue]
    
class Account(BaseModel):
    AccountIdentification: Optional[AccountIdentification]
    CCIIdentification: Optional[str]

class Contact(BaseModel):
    PhoneNumber: Optional[str]
    
class RegisterContactSweepPhone(BaseModel):
    PersonIdentification: Optional[PersonIdentification]
    PersonName: Optional[PersonName]
    Account: Optional[Account]
    Contact: Optional[Contact]
    
class ContactSweepRegisterRequestEntity(BaseModel):
    RegisterContactSweepPhone: Optional[RegisterContactSweepPhone]