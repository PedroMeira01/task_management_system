from dataclasses import dataclass
from typing import List, Optional
from datetime import datetime
from domain.entities.task import Task


@dataclass
class CreateTaskOutputDTO:
    """Output DTO for task creation"""
    success: bool
    message: str
    task_id: Optional[str] = None
    timestamp: Optional[datetime] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()


@dataclass
class UpdateTaskOutputDTO:
    """Output DTO for task update"""
    success: bool
    message: str
    task: Optional[Task] = None
    timestamp: Optional[datetime] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()


@dataclass
class DeleteTaskOutputDTO:
    """Output DTO for task deletion"""
    success: bool
    message: str
    deleted_task_id: Optional[str] = None
    timestamp: Optional[datetime] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()


@dataclass
class GetTaskOutputDTO:
    """Output DTO for getting a task"""
    success: bool
    message: str
    task: Optional[Task] = None
    timestamp: Optional[datetime] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()


@dataclass
class ListTasksOutputDTO:
    """Output DTO for listing tasks"""
    success: bool
    message: str
    tasks: List[Task] = None
    total_count: int = 0
    timestamp: Optional[datetime] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()
        if self.tasks is None:
            self.tasks = []
        self.total_count = len(self.tasks)


@dataclass
class MarkTaskCompletedOutputDTO:
    """Output DTO for marking task as completed"""
    success: bool
    message: str
    task: Optional[Task] = None
    timestamp: Optional[datetime] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()


@dataclass
class ClearCompletedTasksOutputDTO:
    """Output DTO for clearing completed tasks"""
    success: bool
    message: str
    removed_count: int = 0
    removed_task_ids: List[str] = None
    timestamp: Optional[datetime] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()
        if self.removed_task_ids is None:
            self.removed_task_ids = []


@dataclass
class GetTaskCountOutputDTO:
    """Output DTO for getting task count"""
    success: bool
    message: str
    count: int = 0
    timestamp: Optional[datetime] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()


@dataclass
class ExportTasksOutputDTO:
    """Output DTO for exporting tasks"""
    success: bool
    message: str
    filepath: str
    tasks_count: int = 0
    timestamp: Optional[datetime] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()


@dataclass
class CreateBackupOutputDTO:
    """Output DTO for creating backup"""
    success: bool
    message: str
    backup_path: str
    tasks_count: int = 0
    timestamp: Optional[datetime] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()