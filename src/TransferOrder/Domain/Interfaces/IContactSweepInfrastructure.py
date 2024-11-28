from abc import ABC, abstractmethod
from typing import Optional

from TransferOrder.Domain.Entity.ContactSweep.ContactSweepRegisterRequestEntity import ContactSweepRegisterRequestEntity
from TransferOrder.Domain.Entity.ContactSweep.ContactSweepUpdateRequestEntity import ContactSweepUpdateRequestEntity
from TransferOrder.Domain.Entity.ContactSweep.ContactSweepRegisterResponseEntity import ContactSweepRegisterResponseEntity
from TransferOrder.Domain.Entity.ContactSweep.ContactSweepUpdateResponseEntity import ContactSweepUpdateResponseEntity
from TransferOrder.Domain.Entity.ContactSweep.ContactSweepControlResponseEntity import ContactSweepControlResponseEntity

class IContactSweepInfrastructure(ABC):
    @abstractmethod
    async def contact_sweep_phone_register(self, channelIdentification:Optional[str], messageIdentification:Optional[str], identificationForAccount:Optional[str], request: ContactSweepRegisterRequestEntity)->ContactSweepRegisterResponseEntity:
        pass
    
    @abstractmethod
    async def contact_sweep_account_update(self, channelIdentification:Optional[str], messageIdentification:Optional[str], customerIdentificationNumber: Optional[str], request: ContactSweepUpdateRequestEntity)->ContactSweepUpdateResponseEntity:
        pass
    
    @abstractmethod
    async def contact_sweep_phone_control(self, channelIdentification:Optional[str], messageIdentification:Optional[str], customerIdentificationNumber: Optional[str]) -> ContactSweepControlResponseEntity:
        pass