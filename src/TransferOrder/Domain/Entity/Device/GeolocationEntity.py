from pydantic import BaseModel
from typing import Optional

class GeolocationEntity(BaseModel):
    LatitudeAddress: Optional[str] = None
    LongitudeAddress: Optional[str] = None