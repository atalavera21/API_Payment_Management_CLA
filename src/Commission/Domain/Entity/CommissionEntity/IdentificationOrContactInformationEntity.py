from pydantic import BaseModel
from typing import Optional

class IdentificationOrContactInformationEntity(BaseModel):
    Identification: Optional[int]=None
    Name: Optional[str]=None