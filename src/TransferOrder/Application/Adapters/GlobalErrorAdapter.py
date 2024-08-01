from pydantic import BaseModel
from typing import Optional

class GlobalErrorAdapter(BaseModel):
    code:Optional[str]
    message:Optional[str]