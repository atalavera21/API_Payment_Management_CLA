from pydantic import BaseModel
from typing import Optional

class ProductIdentificationEntity(BaseModel):
    Identifier:Optional[int]=None