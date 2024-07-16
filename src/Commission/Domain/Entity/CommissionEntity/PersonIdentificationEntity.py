from pydantic import BaseModel
from typing import Optional

class PersonTypeEntity(BaseModel):
    PersonTypeValue: Optional[str]
    PersonTypeIdentifier: Optional[int]
    
class PersonIdentification(BaseModel):
    PersonType: Optional[PersonTypeEntity]
