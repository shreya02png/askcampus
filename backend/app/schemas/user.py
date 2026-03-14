from pydantic import BaseModel
from app.models.user import RoleEnum

class UserCreate(BaseModel):
    name: str
    email: str
    password: str
    role: RoleEnum

class UserOut(BaseModel):
    id: int
    name: str
    email: str
    role: RoleEnum

    class Config:
        from_attributes = True

class LoginRequest(BaseModel):
    email: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"