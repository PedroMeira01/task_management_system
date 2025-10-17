"""
User database entity definition (exemplo futuro)
"""
from sqlalchemy import Column, String, DateTime, Boolean
from datetime import datetime
from .base import Base


class UserEntity(Base):
    """Database entity for User (exemplo para futuras expansões)"""
    __tablename__ = 'users'
    
    id = Column(String, primary_key=True)
    username = Column(String(100), nullable=False, unique=True)
    email = Column(String(200), nullable=False, unique=True)
    password_hash = Column(String(500), nullable=False)
    is_active = Column(Boolean, nullable=False, default=True)
    created_at = Column(DateTime, nullable=False, default=datetime.now)
    last_login = Column(DateTime, nullable=True)