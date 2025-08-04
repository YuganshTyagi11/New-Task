from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class FormDataResponse(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    filename: str
    filepath: str
    created_at: datetime

    class Config:
        orm_mode = True
