from abc import ABC, abstractmethod

class ICronJobApplication(ABC):
    @abstractmethod
    async def add_loop_jobs(self):
        pass
