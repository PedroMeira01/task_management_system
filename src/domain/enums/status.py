from enum import Enum

class Status(Enum):
    PENDING = "Pending"
    IN_PROGRESS = "In Progress"
    COMPLETED = "Completed"
    
    # Generic status check methods
    def is_completed(self) -> bool:
        """Check if this status represents completion"""
        return self == Status.COMPLETED
    
    def is_in_progress(self) -> bool:
        """Check if this status represents work in progress"""
        return self == Status.IN_PROGRESS
    
    def is_pending(self) -> bool:
        """Check if this status represents pending work"""
        return self == Status.PENDING
    
    def is_active(self) -> bool:
        """Check if this status represents active work (pending or in progress)"""
        return self in (Status.PENDING, Status.IN_PROGRESS)
    
    def is_final(self) -> bool:
        """Check if this status represents a final state"""
        return self == Status.COMPLETED
    
    @classmethod
    def from_string(cls, valor: str) -> 'Status':
        for status in cls:
            if status.value.lower() == valor.lower():
                return status
        raise ValueError(f"Invalid status: {valor}")