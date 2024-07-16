from pydantic import BaseModel
from typing import Optional

class LocationEntity(BaseModel):
    LocationCode: Optional[int]