from pydantic import BaseModel, EmailStr
from typing import Optional

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str
    username: str

class UserRead(UserBase):
    id: int
    username: str
    role: Optional[str] = None

class UserLogin(UserBase):
    password: str


    model_config = {
        "from_attributes": True  # вместо orm_mode
    }
