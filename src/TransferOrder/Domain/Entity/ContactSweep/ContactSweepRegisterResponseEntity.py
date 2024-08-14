from typing import List, Optional
from pydantic import BaseModel
from TransferOrder.Domain.Entity.FieldErrorEntity import FieldErrorEntity

class RegisterContactSweepPhoneResponse(BaseModel):
    RecordIdentification: Optional[str]
    RecordStatus: Optional[str]
    
class ContactSweepRegisterResponseEntity(BaseModel):
    RegisterContactSweepPhoneResponse: Optional[RegisterContactSweepPhoneResponse]
    errors: Optional[List[FieldErrorEntity]]
    # sys_api_data: 
    
    def dict(self, *args, **kwargs):
        original_dict = super().dict(*args, **kwargs)
        if self.RegisterContactSweepPhoneResponse is not None:
            original_dict.pop('errors', None)
        if self.errors is not None:
            original_dict.pop('RegisterContactSweepPhoneResponse', None)
        return original_dict