from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from app.db.database import Base

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(100), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    full_name = Column(String(30), nullable=False)
    role = Column(String(5), default='USER')
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.now(timezone.utc))

    # Quan hệ với research_projects
    owned_projects = relationship('ResearchProject', back_populates='owner')

    # Quan hệ với research_tasks
    tasks = relationship('ResearchTask', back_populates='assignee')

    # Quan hệ với research_members
    memberships = relationship('ResearchMember', back_populates='user')