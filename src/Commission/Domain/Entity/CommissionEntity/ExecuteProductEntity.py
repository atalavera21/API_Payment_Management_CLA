from pydantic import BaseModel
from Commission.Domain.Entity.CommissionEntity.ChannelEntity import ChannelEntity
from typing import Optional

class ProductIdentificationEntity(BaseModel):
    Identifier: Optional[int]

class ExecuteProductEntity(BaseModel):
    ProductIdentification: Optional[ProductIdentificationEntity]
    Channel: Optional[ChannelEntity]