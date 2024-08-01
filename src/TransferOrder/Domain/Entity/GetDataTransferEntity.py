from typing import Optional
from pydantic import BaseModel

class GetDataTransferEntity(BaseModel):
    channelIdentification: Optional[str] = None
    messageIdentification: Optional[str] = None
    cceTrace: Optional[str] = None
    typeOfIdentification: Optional[int] = None
    identityCardNumber: Optional[str] = None
    identificationOrContactInformation: Optional[int] = None
    identificationOrContactValue: Optional[str] = None
    financialInstitutionIdentification: Optional[str] = None
    currencyInternalIdentifier: Optional[int] = None
    personTypeIdentifier: Optional[int] = None
    
    def validate_empty_fields(self):
        empty_fields = []
        for field, value in self:
            if value is None or (isinstance(value, str) and not value.strip()):
                empty_fields.append(field)
        return empty_fields