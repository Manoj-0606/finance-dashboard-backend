from pydantic import BaseModel, Field
from datetime import date
from typing import Literal


class UserCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    email: str
    role: Literal["viewer", "analyst", "admin"]


class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    role: str
    status: str

    class Config:
        from_attributes = True


class RecordCreate(BaseModel):
    amount: float = Field(..., gt=0)  # amount must be > 0
    type: Literal["income", "expense"]
    category: str = Field(..., min_length=2, max_length=50)
    date: date
    notes: str


class RecordResponse(BaseModel):
    id: int
    amount: float
    type: str
    category: str
    date: date
    notes: str

    class Config:
        from_attributes = True