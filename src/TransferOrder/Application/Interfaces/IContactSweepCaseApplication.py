from abc import ABC, abstractmethod
from typing import Optional

from TransferOrder.Domain.Entity.ContactSweep.ContactSweepRegisterRequestEntity import ContactSweepRegisterRequestEntity
from TransferOrder.Domain.Entity.ContactSweep.ContactSweepUpdateRequestEntity import ContactSweepUpdateRequestEntity
from TransferOrder.Application.Adapters.ResponseAdapter import ResponseAdapter

class IContactSweepCaseApplication(ABC):
    @abstractmethod
    async def contact_sweep_phone_register(self, channelIdentification:Optional[str], messageIdentification:Optional[str], identificationForAccount:Optional[str], request: Optional[ContactSweepRegisterRequestEntity])->ResponseAdapter:
        pass
    
    @abstractmethod
    async def contact_sweep_account_update(self, channelIdentification:Optional[str], messageIdentification:Optional[str], customerIdentificationNumber: Optional[str], request: Optional[ContactSweepUpdateRequestEntity])->ResponseAdapter:
        pass
    
    @abstractmethod
    async def contact_sweep_phone_control(self, channelIdentification:Optional[str], messageIdentification:Optional[str], customerIdentificationNumber: Optional[str]) -> ResponseAdapter:
        pass