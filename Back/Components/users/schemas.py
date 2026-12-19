from pydantic import BaseModel, Field
from datetime import datetime

class UserUpdate(BaseModel):
    name: str = Field(min_length=3, max_length=32)
    password: str = Field(min_length=8, max_length=128)

class UserLogin(BaseModel):
    name:str
    password: str

class UserPublic(BaseModel):
    id: str
    name: str
    createdAt: datetime
    updatedAt: datetime