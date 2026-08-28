from pydantic import BaseModel, EmailStr, Field, field_validator

class UserRegister(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)
    full_name: str = Field(min_length=1, max_length=30)

class UserLogin(BaseModel):
    email: EmailStr
    password: str
    device_name: str | None = None

class TokenResponse(BaseModel):
    access_token: str
    token_type: str

class UserResponse(BaseModel):
    id: int
    email: str
    # full_name: str
    # role: str
    # is_active: bool
    # created_at: datetime

    class Config:
        from_attributes = True