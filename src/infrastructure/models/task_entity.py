"""
Task database entity definition
"""
from sqlalchemy import Column, String, DateTime, Date, Enum
from datetime import datetime
from domain.enums.priority import Priority
from domain.enums.status import Status
from .base import Base


class TaskEntity(Base):
    """Database entity for Task"""
    __tablename__ = 'tasks'
    
    id = Column(String, primary_key=True)
    title = Column(String(200), nullable=False)
    description = Column(String(1000), nullable=False)
    category = Column(String(50), nullable=False)
    priority = Column(Enum(Priority), nullable=False)
    status = Column(Enum(Status), nullable=False, default=Status.PENDING)
    created_at = Column(DateTime, nullable=False, default=datetime.now)
    due_date = Column(Date, nullable=True)
    completed_at = Column(DateTime, nullable=True)