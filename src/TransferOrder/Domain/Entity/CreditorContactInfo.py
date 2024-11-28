from pydantic import BaseModel
from typing import Optional

class CreditorContactInfo(BaseModel):
    numero_celular_creditor: Optional[str]
    numero_CCI_creditor: Optional[str]