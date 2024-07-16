from pydantic import BaseModel
from typing import Optional

class ChannelEntity(BaseModel):
    ChannelReference:Optional[int]=None
    ChannelDescription:Optional[str]=None