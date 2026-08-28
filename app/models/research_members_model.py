from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from datetime import datetime, timezone
from sqlalchemy.orm import relationship
from app.db.database import Base

class ResearchMember(Base):
    __tablename__ = 'research_members'

    project_id = Column(Integer, ForeignKey('research_projects.id', ondelete='CASCADE'), primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), primary_key=True)
    role = Column(String(6), nullable=False)
    joined_at = Column(DateTime, default=datetime.now(timezone.utc))

    # Quan hệ với research_projects
    project = relationship('ResearchProject', back_populates='members')

    # Quan hệ với users
    user = relationship('User', back_populates='memberships')