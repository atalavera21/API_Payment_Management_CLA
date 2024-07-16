from pydantic import BaseModel
from typing import Optional

class ExecuteIdentificationOrContactInformationEntity(BaseModel):
    Identification: Optional[int]