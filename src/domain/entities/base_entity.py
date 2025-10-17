from typing import Any
import uuid


class BaseEntity:
    """Mixin providing common entity behaviors
    
    Provides standard implementations for:
    - Equality comparison by ID
    - Hashing by ID  
    - Debug representation
    - ID generation utility
    
    Any model that has an 'id' attribute can inherit from this class
    to get consistent entity behavior across the application.
    """
    
    def __eq__(self, other: Any) -> bool:
        """Entities are equal if same type and same ID"""
        if not isinstance(other, self.__class__):
            return False
        return (hasattr(self, 'id') and hasattr(other, 'id') 
                and self.id == other.id)
    
    def __hash__(self) -> int:
        """Hash based on entity ID for use in sets/dicts"""
        if hasattr(self, 'id') and self.id is not None:
            return hash(self.id)
        return super().__hash__()
    
    def __repr__(self) -> str:
        """Generic debug representation showing class and ID"""
        class_name = self.__class__.__name__
        if hasattr(self, 'id') and self.id:
            # Show only first 8 chars of ID for readability
            id_display = self.id[:8] if len(str(self.id)) > 8 else str(self.id)
            return f"{class_name}(id='{id_display}...')"
        return f"{class_name}(no_id)"
    
    @staticmethod
    def generate_id() -> str:
        """Utility method for generating unique IDs"""
        return str(uuid.uuid4())
    
    def get_entity_info(self) -> dict:
        """Get basic entity information (useful for debugging/logging)"""
        return {
            'class': self.__class__.__name__,
            'id': getattr(self, 'id', None),
            'has_id': hasattr(self, 'id')
        }