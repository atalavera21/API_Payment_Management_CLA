from pydantic import BaseModel
from typing import Optional

class PersonTypeEntity(BaseModel):
    tipo_persona_tipo: Optional[str]
    tipo_persona_id: Optional[int]