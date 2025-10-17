from enum import Enum

class Priority(Enum):
    LOW = "Low"
    MEDIUM = "Medium" 
    HIGH = "High"
    
    @classmethod
    def from_string(cls, valor: str) -> 'Priority':
        for priority in cls:
            if priority.value.lower() == valor.lower():
                return priority
        raise ValueError(f"Invalid priority: {valor}")