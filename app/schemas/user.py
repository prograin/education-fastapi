from pydantic import BaseModel
from datetime import datetime


class GetMeResponse(BaseModel):
    id: int
    username: str
    full_name: str
    is_active: bool
    created_at: datetime
