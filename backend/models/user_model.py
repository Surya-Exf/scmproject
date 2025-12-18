# backend/models/user_model.py
from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    role: Optional[str] = "user"   # "admin" or "user"

class UserDB(BaseModel):
    id: str = Field(..., alias="_id")
    email: EmailStr
    hashed_password: str
    role: str

