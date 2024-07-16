from abc import ABC, abstractmethod

from ContactSweep.Domain.Entity.ContactSweepRequest import ContactSweepRequest
from ContactSweep.Domain.Entity.RetrieveContactSweepResponse import RetrieveContactSweepResponse

class IContactSweepInfrastructure(ABC):

    @abstractmethod
    async def get_contactsweep_data(self, channelIdentification:str, messageIdentification:str, request:ContactSweepRequest) -> RetrieveContactSweepResponse:
        pass