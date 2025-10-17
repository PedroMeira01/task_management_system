from abc import ABC, abstractmethod
from typing import List, TypeVar, Generic, Optional

# Generic type for entities
T = TypeVar('T')


class BaseRepositoryInterface(ABC, Generic[T]):
    @abstractmethod
    def save(self, entity: T) -> bool:
        """Save a single entity (create or update)"""
        pass
    
    @abstractmethod
    def save_all(self, entities: List[T]) -> bool:
        """Save multiple entities (bulk operation)"""
        pass
    
    # === READ Operations ===
    @abstractmethod
    def find_by_id(self, entity_id: str) -> Optional[T]:
        """Find entity by ID"""
        pass
    
    @abstractmethod
    def find_all(self) -> List[T]:
        """Find all entities"""
        pass
    
    @abstractmethod
    def exists_by_id(self, entity_id: str) -> bool:
        """Check if entity exists by ID"""
        pass
    
    @abstractmethod
    def delete_by_id(self, entity_id: str) -> bool:
        """Delete entity by ID"""
        pass
    
    @abstractmethod
    def count(self) -> int:
        """Count total entities"""
        pass