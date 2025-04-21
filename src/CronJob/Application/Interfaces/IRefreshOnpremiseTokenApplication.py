from abc import ABC, abstractmethod

class IRefreshOnpremiseTokenApplication(ABC):
    
    @abstractmethod
    async def get_token_client(self) -> str:
        pass

    @abstractmethod
    def start_get_token(self, loop):
        pass

    @abstractmethod
    def start_token_job(loop):
        pass