from pydantic import BaseModel, Field, field_validator
from datetime import datetime

class ResearchProjectCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: str | None = None

    @field_validator('name')
    @classmethod
    def validate_name(cls, value):
        value = value.strip()
        if value == '':
            raise ValueError('Tên đề tài không được để trống')
        return value

class ResearchProjectUpdate(BaseModel):
    name: str | None = Field(default=None, max_length=255)
    description: str | None = None

    @field_validator('name')
    @classmethod
    def validate_name(cls, value):
        if value is not None:
            value = value.strip()
            if value == '':
                raise ValueError('Tên đề tài không được để trống')
        return value

class ResearchProjectResponse(BaseModel):
    id: int
    name: str
    description: str | None
    owner_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class AddMemberRequest(BaseModel):
    user_id: int

class ResearchMemberResponse(BaseModel):
    user_id: int
    full_name: str
    email: str
    role: str