from typing import List, Optional
from pydantic import BaseModel
from TransferOrder.Domain.Entity.FieldErrorEntity import FieldErrorEntity

class ControlContactSweepPhoneResponse(BaseModel):
    RecordIdentification: Optional[str]
    RecordStatus: Optional[str]
    
class ContactSweepControlResponseEntity(BaseModel):
    ControlContactSweepPhoneResponse: Optional[ControlContactSweepPhoneResponse]
    errors: Optional[List[FieldErrorEntity]] | None
    # sys_api_data: 
    
    def dict(self, *args, **kwargs):
        original_dict = super().dict(*args, **kwargs)
        if self.ControlContactSweepPhoneResponse is not None:
            original_dict.pop('errors', None)
        if self.errors is not None:
            original_dict.pop('ControlContactSweepPhoneResponse', None)
        return original_dict