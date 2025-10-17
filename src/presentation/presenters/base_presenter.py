from abc import ABC, abstractmethod
from typing import Any, Dict, List, TypeVar, Generic
from datetime import datetime

T = TypeVar('T')


class BasePresenter(ABC, Generic[T]):
    """Base presenter for formatting and presenting domain entities
    
    In Clean Architecture, presenters are responsible for:
    - Converting domain entities to appropriate presentation formats
    - Handling serialization/deserialization for external systems
    - Formatting data for different output channels (JSON, TXT, etc.)
    
    This generic base class can be extended for any domain entity.
    """
    
    @abstractmethod
    def to_dict(self, entity: T) -> Dict[str, Any]:
        """Convert entity to dictionary format"""
        pass
    
    @abstractmethod
    def from_dict(self, data: Dict[str, Any]) -> T:
        """Create entity from dictionary data"""
        pass
    
    def to_export_format(self, entities: List[T], format_type: str) -> Any:
        """Convert entities to export format (JSON or TXT)"""
        if format_type.lower() == 'json':
            return {
                'exportacao': {
                    'data': datetime.now().isoformat(),
                    'total_itens': len(entities)
                },
                'items': [self.to_dict(entity) for entity in entities]
            }
        
        elif format_type.lower() == 'txt':
            return self._to_txt_format(entities)
        
        else:
            raise ValueError(f"Unsupported export format: {format_type}")
    
    @abstractmethod
    def _to_txt_format(self, entities: List[T]) -> str:
        """Convert entities to text format - must be implemented by subclasses"""
        pass
    
    def to_metadata(self, entities: List[T]) -> Dict[str, Any]:
        """Generate metadata for entities"""
        return {
            'total_itens': len(entities),
            'data_geracao': datetime.now().isoformat(),
            'versao': '1.0'
        }