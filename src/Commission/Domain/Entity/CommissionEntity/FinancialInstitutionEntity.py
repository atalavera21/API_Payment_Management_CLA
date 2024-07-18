from pydantic import BaseModel
from typing import Optional

class FinancialInstitutionEntity(BaseModel):
    Identification: Optional[str]=None
    Name: Optional[str]=None