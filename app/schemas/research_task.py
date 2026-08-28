from pydantic import BaseModel, Field, field_validator
from datetime import datetime

class ResearchTaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    description: str | None = None
    due_date: datetime | None = None
    priority: str = Field(..., min_length=1, max_length=10)
    assignee_id: int

class ResearchTaskUpdate(BaseModel):
    title: str | None = Field(default=None, max_length=100)
    description: str | None = None
    due_date: datetime | None = None
    status: str | None = None
    priority: str | None = None

    @field_validator('title')
    @classmethod
    def validate_title(cls, value):
        if value is not None:
            value = value.strip()

            if value == '':
                raise ValueError('Tiêu đề nhiệm vụ không được trống')

            return value
        return value

    @field_validator('priority')
    @classmethod
    def validate_priority(cls, value):
        if value is not None:
            value = value.strip().upper()

            allowed_priority = ['LOW', 'MEDIUM', 'HIGH']

            if value not in allowed_priority:
                raise ValueError('Priority phải là LOW, MEDIUM hoặc HIGH')

            return value
        return value

    @field_validator('status')
    @classmethod
    def validate_status(cls, value):
        if value is not None:
            value = value.strip().upper()

            allowed_status = ['TODO', 'IN_PROGRESS', 'DONE']

            if value not in allowed_status:
                raise ValueError('Status phải là TODO, IN_PROGRESS hoặc DONE')

            return value
        return value

    
class AssignTaskRequest(BaseModel):
    assignee_id: int


class ResearchTaskResponse(BaseModel):
    id: int
    project_id: int
    title: str
    description: str | None
    assignee_id: int | None = None
    status: str
    priority: str
    due_date: datetime | None
    created_at: datetime

    class Config:
        from_attributes = True