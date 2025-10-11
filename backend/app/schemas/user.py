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

    model_config = {
        "from_attributes": True
    }

class UserTokenData(BaseModel):
    id: int
    username: str
    role: str | None = None

class UserLogin(UserBase):
    password: str



