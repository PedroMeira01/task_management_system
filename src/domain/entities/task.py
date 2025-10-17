from datetime import datetime, date
from typing import Optional
from .base_entity import BaseEntity
from ..enums.priority import Priority
from ..enums.status import Status
from ..exceptions.task_error import TaskError
from ..validators.task_validator import TaskValidator

class Task(BaseEntity):
    def __init__(
        self, 
        title: str, 
        description: str = "", 
        category: str = "General", 
        priority: Priority = Priority.MEDIUM, 
        due_date: Optional[date] = None
    ) -> None:
        TaskValidator.validate_task_creation(title, description, category, priority, due_date)
        
        self.id: str = self.generate_id()
        self.title: str = title.strip()
        self.description: str = description.strip()
        self.category: str = category.strip()
        self.priority: Priority = priority
        self.status: Status = Status.PENDING
        self.created_at: datetime = datetime.now()
        self.due_date: Optional[date] = due_date
        self.completed_at: Optional[datetime] = None
    
    @classmethod
    def _create_from_storage(
        cls,
        title: str, 
        description: str = "", 
        category: str = "General", 
        priority: Priority = Priority.MEDIUM, 
        due_date: Optional[date] = None
    ) -> 'Task':
        instance = cls.__new__(cls)
        BaseEntity.__init__(instance)
        instance.id = instance.generate_id()
        instance.title = title.strip()
        instance.description = description.strip()
        instance.category = category.strip()
        instance.priority = priority
        instance.status = Status.PENDING
        instance.created_at = datetime.now()
        instance.due_date = due_date
        instance.completed_at = None
        
        return instance
    
    def change_status(self, new_status: Status) -> bool:
        if self.status.is_completed() and new_status != Status.COMPLETED:
            raise TaskError("Cannot change status of completed task")
        
        self.status = new_status
        
        if new_status.is_completed():
            self.completed_at = datetime.now()
        elif new_status.is_active():
            self.completed_at = None
            
        return True
    
    def update(
        self,
        title: str,
        description: str,
        category: str,
        priority: Priority,
        due_date: Optional[date]
    ) -> 'Task':
        updated_task = Task(title, description, category, priority, due_date)
        updated_task.id = self.id
        updated_task.status = self.status
        updated_task.created_at = self.created_at
        updated_task.completed_at = self.completed_at
        
        return updated_task
    
    def is_overdue(self) -> bool:
        if self.due_date is None or self.status.is_completed():
            return False
        
        return date.today() > self.due_date
    
    def days_until_due(self) -> Optional[int]:
        if self.due_date is None:
            return None
        
        delta = self.due_date - date.today()
        return delta.days
    
    def time_since_creation(self) -> int:
        delta = datetime.now() - self.created_at
        return delta.days
    
    def __str__(self) -> str:
        return f"{self.title} [{self.status.value}]"