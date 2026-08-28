from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from datetime import datetime, timezone
from sqlalchemy.orm import relationship
from app.db.database import Base

class ResearchProject(Base):
    __tablename__ = 'research_projects'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    owner_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    created_at = Column(DateTime, default=datetime.now(timezone.utc))

    # Quan hệ với users
    owner = relationship('User', back_populates='owned_projects')

    # Quan hệ với research_members
    members = relationship('ResearchMember', back_populates='project', cascade='all, delete-orphan')

    # Quan hệ với research_tasks
    tasks = relationship('ResearchTask', back_populates='project')