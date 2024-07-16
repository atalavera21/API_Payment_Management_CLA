from abc import ABC, abstractmethod

from ContactSweep.Domain.Entity.ContactSweepRequest import ContactSweepRequest
from Core.Application.Adpaters.ResponseAdapter import ResponseAdapter

from Core.Application.Adpaters.ExternalExecute.ExternalResponseAdapter import ExternalResponseAdapter

class IContactSweepCaseApplication(ABC):

    @abstractmethod
    async def retrieve_contactsweep_data(self, channelIdentification:str, messageIdentification:str, request:ContactSweepRequest) -> ResponseAdapter:
        pass