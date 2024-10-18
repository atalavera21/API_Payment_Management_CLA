from abc import ABC, abstractmethod

from TransferOrder.Domain.Entity import MailServiceResponse

class IMailServiceInfrastructure(ABC):
    
    @abstractmethod
    async def send_mail(self, body:str) -> MailServiceResponse:
        pass