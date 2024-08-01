from pydantic import BaseModel
from typing import Optional

class ServiceEntity(BaseModel):
    sys_api_req: Optional[str]
    sys_api_res: Optional[str]