"""
Category database entity definition (exemplo futuro)
"""
from sqlalchemy import Column, String, DateTime, Text
from datetime import datetime
from .base import Base


class CategoryEntity(Base):
    """Database entity for Category (exemplo para futuras expansões)"""
    __tablename__ = 'categories'
    
    id = Column(String, primary_key=True)
    name = Column(String(100), nullable=False, unique=True)
    description = Column(Text, nullable=True)
    color = Column(String(7), nullable=True)  # Hex color code
    created_at = Column(DateTime, nullable=False, default=datetime.now)