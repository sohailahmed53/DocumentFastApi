from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional
from enum import Enum


class UserRole(str, Enum):
    admin = "admin"
    user = "user"


# ----------------------------
# Request Schemas
# ----------------------------

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    role: Optional[UserRole] = UserRole.user


class UserLogin(BaseModel):
    email: EmailStr
    password: str


# ----------------------------
# Response Schemas
# ----------------------------

class UserResponse(BaseModel):
    id: str
    email: EmailStr
    role: UserRole
    created_at: datetime

    class Config:
        from_attributes = True  # Important for ORM mode


# ----------------------------
# Token Schema
# ----------------------------

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
