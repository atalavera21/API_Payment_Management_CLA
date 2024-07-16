from pydantic import BaseModel
from .ChannelEntity import ChannelEntity
from .ModuleEntity import ModuleEntity
from .ProductIdentificationEntity import ProductIdentificationEntity
from typing import Optional

class ProductEntity(BaseModel):
    Module: Optional[ModuleEntity]=None
    Channel: Optional[ChannelEntity]=None
    ProductIdentification: Optional[ProductIdentificationEntity]=None