from pydantic import BaseModel
from .CurrencyDetailsEntity import CurrencyDetailsEntity
from .ChannelEntity import ChannelEntity
from typing import Optional

class TransactionEntity(BaseModel):
    TransactionTypeIdentifier: Optional[int]=None
    TransactionTypeName: Optional[str]=None
    CurrencyDetails: Optional[CurrencyDetailsEntity]=None
    Channel: Optional[ChannelEntity]=None