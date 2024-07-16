from pydantic import BaseModel
from typing import Optional

class PersonTypeEntity(BaseModel):
    PersonTypeIdentifier: Optional[int]=None
    
class RegPersonIdentification(BaseModel):
    PersonType: Optional[PersonTypeEntity]=None
