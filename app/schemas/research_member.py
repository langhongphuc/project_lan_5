from pydantic import BaseModel
from datetime import datetime

class ResearchMemberBase(BaseModel):
    project_id: int
    user_id: int
    role: str

class ResearchMemberCreate(ResearchMemberBase):
    pass

class ResearchMemberResponse(ResearchMemberBase):
    joined_at: datetime

    class Config:
        from_attributes = True