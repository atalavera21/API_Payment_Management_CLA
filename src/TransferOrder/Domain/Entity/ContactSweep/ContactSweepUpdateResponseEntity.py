from typing import List, Optional
from pydantic import BaseModel
from TransferOrder.Domain.Entity.FieldErrorEntity import FieldErrorEntity

class UpdateContactSweepAccountResponse(BaseModel):
    RecordIdentification: Optional[str]
    RecordStatus: Optional[str]
    
class ContactSweepUpdateResponseEntity(BaseModel):
    UpdateContactSweepAccountResponse: Optional[UpdateContactSweepAccountResponse]
    errors: Optional[List[FieldErrorEntity]] | None
    # sys_api_data: 
    
    def dict(self, *args, **kwargs):
        original_dict = super().dict(*args, **kwargs)
        if self.UpdateContactSweepAccountResponse is not None:
            original_dict.pop('errors', None)
        if self.errors is not None:
            original_dict.pop('UpdateContactSweepAccountResponse', None)
        return original_dict