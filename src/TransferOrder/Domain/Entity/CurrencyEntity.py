from pydantic import BaseModel
from typing import Optional

class CurrencyEntity(BaseModel):
    CurrencyInternalIdentifier: Optional[str] | None
    CurrencyCodeIdentifier: Optional[str] | None
    CurrencyCode: Optional[str] | None
    CurrencyName: Optional[str] | None