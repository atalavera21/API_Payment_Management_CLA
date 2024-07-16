from pydantic import BaseModel
from typing import Any, Optional

class ModuleEntity(BaseModel):
    ModuleReference:Optional[int]=None