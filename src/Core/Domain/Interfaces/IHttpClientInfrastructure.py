from abc import ABC, abstractmethod

from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity

class IHttpClientInfrastructure(ABC):
    
    @abstractmethod
    async def get_async(self, url:str, params=None, headers=None) -> HttpResponseEntity:
        pass

    @abstractmethod
    async def post_async(self, url:str, data=None, params=None, headers=None) -> HttpResponseEntity:
        pass

    @abstractmethod
    async def put_async(self, url:str, data=None, params=None, headers=None) -> HttpResponseEntity:
        pass
    
    @abstractmethod
    async def patch_async(self, url: str, data: dict, params: dict, headers: dict) -> HttpResponseEntity:
        pass

    @abstractmethod
    async def post_form_async(self, url: str, data=None, params=None, headers=None) -> HttpResponseEntity:
        pass