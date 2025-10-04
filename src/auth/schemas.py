# Validate data before they actualy send to the server
from pydantic import BaseModel, EmailStr, Field
from uuid import UUID
from datetime import datetime


class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    email: EmailStr
    first_name: str = Field(min_length=1, max_length=50)
    last_name: str = Field(min_length=1, max_length=50)
    password: str = Field(min_length=5)  

class UserModel(BaseModel):
    uid: UUID
    username: str
    email: EmailStr
    first_name: str
    last_name: str
    is_verified: bool= Field(default=False)
    password_hash: str=Field(exclude=True)
    created_at: datetime
    updated_at: datetime

    