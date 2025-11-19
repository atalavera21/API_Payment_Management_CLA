from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity
from Core.Domain.Interfaces.IHttpClientInfrastructure import IHttpClientInfrastructure
import httpx

class HttpClientContext(IHttpClientInfrastructure):
    def __init__(self):
        self.__timeout=30

    async def get_async(self, url:str, params=None, headers=None) -> HttpResponseEntity:   
        async with httpx.AsyncClient(timeout=self.__timeout) as client:            
            response = await client.get(url, params=params, headers=headers)
            try:
                content = response.json()
            except:
                content = None

            return HttpResponseEntity(
                StatusCode=response.status_code,
                Content=content,
                Headers=response.headers,
                Url=str(response.url)
            )

    async def post_async(self, url:str, data=None, params=None, headers=None) -> HttpResponseEntity:
        async with httpx.AsyncClient(timeout=self.__timeout) as client:            
            response = await client.post(url, json=data, params=params, headers=headers)
            try:
                content = response.json()
            except:
                content = None

            return HttpResponseEntity(
                StatusCode=response.status_code,
                Content=content,
                Headers=response.headers,
                Url=str(response.url)
            )

    async def put_async(self, url:str, data=None, params=None, headers=None) -> HttpResponseEntity:
        async with httpx.AsyncClient(timeout=self.__timeout) as client:            
            response = await client.put(url, json=data, params=params, headers=headers)
            
            try:
                content = response.json()
            except:
                content = None

            return HttpResponseEntity(
                StatusCode=response.status_code,
                Content=content,
                Headers=response.headers,
                Url=str(response.url)
            )
        
    async def patch_async(self, url:str, data=None, params=None, headers=None) -> HttpResponseEntity:
        async with httpx.AsyncClient(timeout=self.__timeout) as client:            
            response = await client.patch(url, json=data, params=params, headers=headers)
            
            try:
                content = response.json()
            except:
                content = None

            return HttpResponseEntity(
                StatusCode=response.status_code,
                Content=content,
                Headers=response.headers,
                Url=str(response.url)
            )    

    async def post_form_async(self, url: str, data=None, params=None, headers=None) -> HttpResponseEntity:
        async with httpx.AsyncClient(timeout=self.__timeout) as client:
            response = await client.post(url, data=data, params=params, headers=headers)
            try:
                content = response.json()
            except:
                content = None

            return HttpResponseEntity(
                StatusCode=response.status_code,
                Content=content,
                Headers=response.headers,
                Url=str(response.url)
            )
