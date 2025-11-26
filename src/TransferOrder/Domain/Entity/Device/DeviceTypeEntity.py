from pydantic import BaseModel
from typing import Optional

class DeviceTypeEntity(BaseModel):
    TypeIdentifier: Optional[int] = 0