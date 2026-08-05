from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class CreateUser(BaseModel):
    username: str
    full_name: Optional[str] = None


class ResponseUser(BaseModel):
    id: int
    username: str
    full_name: Optional[str] = None
    created_at: datetime
