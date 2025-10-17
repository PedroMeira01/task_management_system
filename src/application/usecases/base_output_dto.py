from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class BaseOutputDTO:
    """Base class for all output DTOs"""
    success: bool = False
    message: str = ""
    timestamp: Optional[datetime] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()