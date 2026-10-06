from datetime import datetime

from pydantic import BaseModel


class RegisterRequest(BaseModel):
    username: str
    password: str
    full_name: str


class RegisterResponse(BaseModel):
    id: int
    username: str
    full_name: str
    is_active: bool
    created_at: datetime


class LoginResponse(BaseModel):
    token: str
    token_type: str


class LoginRequest(BaseModel):
    username: str
    password: str
