from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from app.db.database import Base

class ResearchTask(Base):
    __tablename__ = 'research_tasks'

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey('research_projects.id'), nullable=False)
    title = Column(String(100), nullable=False)
    description = Column(Text)
    assignee_id = Column(Integer, ForeignKey('users.id'))
    status = Column(String(20), default='TODO', nullable=False)
    priority = Column(String(10), default='MEDIUM', nullable=False)
    due_date = Column(DateTime, default=datetime.now(timezone.utc))
    created_at = Column(DateTime, default=datetime.now(timezone.utc), nullable=False)

    # Quan hệ với research_projects
    project = relationship('ResearchProject', back_populates='tasks')

    # Quan hệ với users
    assignee = relationship('User', back_populates='tasks')