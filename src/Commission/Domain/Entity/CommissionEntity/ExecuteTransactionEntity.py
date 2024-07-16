from pydantic import BaseModel
from .CurrencyDetailsEntity import CurrencyDetailsEntity
from Commission.Domain.Entity.CommissionEntity.ChannelEntity import ChannelEntity
from typing import Optional

class AmountExecute(BaseModel):
    Value: Optional[float]

class ExecuteTransactionEntity(BaseModel):
    TransactionTypeIdentifier: Optional[int]
    Amount: Optional[AmountExecute]
    Channel: Optional[ChannelEntity]
    CurrencyDetails: Optional[CurrencyDetailsEntity]