"""
Database entities package

Import all entities here so Alembic can discover them automatically.
This ensures that all models are registered with SQLAlchemy's Base metadata.
"""

# Import the base first
from .base import Base

# Import all entities - this registers them with Base.metadata
from .task_entity import TaskEntity
from .user_entity import UserEntity  # Exemplo futuro
from .category_entity import CategoryEntity  # Exemplo futuro

# Export what other modules need
__all__ = [
    'Base',
    'TaskEntity',
    'UserEntity',
    'CategoryEntity'
]