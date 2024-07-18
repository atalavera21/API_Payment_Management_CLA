from pydantic import BaseModel
from .AmountEntity import AmountEntity
from .VariableAmountEntity import VariableAmountEntity
from typing import Optional

class CommissionsEntity(BaseModel):
    InterplazaTransactionIndicator: Optional[bool]=None
    VariableRateIndicator: Optional[bool]=None
    MonthlyFreeOperationCount: Optional[int]=None
    ActiveCommissionIndicator: Optional[bool]=None
    Amount: Optional[AmountEntity]=None
    VariableAmount: Optional[VariableAmountEntity]=None