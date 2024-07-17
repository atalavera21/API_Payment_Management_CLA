from Core.Domain.Entities import BianErrorResponseEntity, BianErrorResponseEntity
from typing import Any, List, Optional
from pydantic import BaseModel

class BaseResponseEntity (BaseModel):
    statusCode: Optional[int] = None
    data: Optional[Any] = None
    errors: Optional[list[BianErrorResponseEntity]] = None
    