from pydantic import BaseModel
from typing import Optional

class GlobalErrorAdapter(BaseModel):
    status_code:Optional[str]
    message:Optional[str]