from dataclasses import dataclass
from typing import List, Optional
from datetime import datetime
from domain.entities.task import Task


@dataclass
class SearchTasksOutputDTO:
    """Output DTO for task search operations"""
    success: bool
    message: str
    tasks: List[Task] = None
    total_found: int = 0
    search_criteria: str = ""
    timestamp: Optional[datetime] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()
        if self.tasks is None:
            self.tasks = []
        self.total_found = len(self.tasks)


@dataclass
class GetCategoriesOutputDTO:
    """Output DTO for getting categories"""
    success: bool
    message: str
    categories: List[str] = None
    total_categories: int = 0
    timestamp: Optional[datetime] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()
        if self.categories is None:
            self.categories = []
        self.total_categories = len(self.categories)


@dataclass
class SortTasksOutputDTO:
    """Output DTO for sorting tasks"""
    success: bool
    message: str
    tasks: List[Task] = None
    sort_criteria: str = ""
    timestamp: Optional[datetime] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()
        if self.tasks is None:
            self.tasks = []


@dataclass
class FilterTasksOutputDTO:
    """Output DTO for filtering tasks"""
    success: bool
    message: str
    tasks: List[Task] = None
    filter_criteria: str = ""
    timestamp: Optional[datetime] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()
        if self.tasks is None:
            self.tasks = []


@dataclass
class SearchMultipleCriteriaOutputDTO:
    """Output DTO for multiple criteria search"""
    success: bool
    message: str
    tasks: List[Task] = None
    criteria_description: str = ""
    timestamp: Optional[datetime] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()
        if self.tasks is None:
            self.tasks = []