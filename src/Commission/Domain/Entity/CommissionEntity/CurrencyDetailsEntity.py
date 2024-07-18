from pydantic import BaseModel
from typing import Optional

class CurrencyDetailsEntity(BaseModel):
    CurrencyInternalIdentifier:Optional[int]=None
    CurrencyCodeIdentifier:Optional[int]=None
    CurrencyCode:Optional[str]=None
    CurrencyName:Optional[str]=None