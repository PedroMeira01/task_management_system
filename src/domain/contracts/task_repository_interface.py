from abc import abstractmethod
from typing import List, Dict, Any
from datetime import date
from ..entities.task import Task
from ..enums.priority import Priority
from ..enums.status import Status
from .base_repository_interface import BaseRepositoryInterface


class TaskRepositoryInterface(BaseRepositoryInterface[Task]):
    
    # === Task-specific search operations ===
    @abstractmethod
    def find_by_category(self, category: str) -> List[Task]:
        """Find tasks by category"""
        pass
    
    @abstractmethod
    def find_by_status(self, status: Status) -> List[Task]:
        """Find tasks by status"""
        pass
    
    @abstractmethod
    def find_by_priority(self, priority: Priority) -> List[Task]:
        """Find tasks by priority"""
        pass
    
    @abstractmethod
    def find_overdue_tasks(self, reference_date: date) -> List[Task]:
        """Find overdue tasks"""
        pass
    
    @abstractmethod
    def find_by_title_containing(self, title_part: str) -> List[Task]:
        """Find tasks with title containing the given text"""
        pass
    
    @abstractmethod
    def search_tasks(self, query: str) -> List[Task]:
        """Search tasks by title or description"""
        pass
    
    @abstractmethod
    def get_tasks_by_date_range(self, start_date: date, end_date: date) -> List[Task]:
        """Get tasks within a date range"""
        pass
    
    # === Backup Operations (specific to tasks) ===
    @abstractmethod
    def create_backup(self) -> bool:
        """Create a backup of current tasks"""
        pass

AbstractTaskRepository = TaskRepositoryInterface