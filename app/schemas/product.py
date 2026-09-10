from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class CreateProduct(BaseModel):
    name: str
    description: Optional[str]
    price: float
    stock: int = 0


class UpdateProduct(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    stock: Optional[int] = None


class ResponseProduct(BaseModel):
    id: int
    name: str
    description: Optional[str]
    price: float
    stock: int
    created_at: datetime


class PaginatedProducts(BaseModel):
    total: int
    items: list[ResponseProduct]
