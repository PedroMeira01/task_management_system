from typing import Optional
from datetime import date
from ..enums.priority import Priority
from ..exceptions.task_validation_error import TaskValidationError


class TaskValidator:
    
    @staticmethod
    def validate_task_creation(title: str, description: str, category: str, 
                             priority: Priority, due_date: Optional[date] = None) -> bool:
        TaskValidator.validate_title(title)
        TaskValidator.validate_description(description)
        TaskValidator.validate_category(category)
        TaskValidator.validate_priority(priority)
        
        if due_date is not None:
            TaskValidator.validate_due_date(due_date)
        
        return True
    
    @staticmethod
    def validate_title(title: str) -> bool:
        if not isinstance(title, str):
            raise TaskValidationError("Title must be a string")
        
        if not title.strip():
            raise TaskValidationError("Title is required and cannot be empty")
        
        if len(title.strip()) > 200:
            raise TaskValidationError("Title must have at most 200 characters")
        
        return True
    
    @staticmethod
    def validate_description(description: str) -> bool:
        if not isinstance(description, str):
            raise TaskValidationError("Description must be a string")
        
        if len(description.strip()) > 1000:
            raise TaskValidationError("Description must have at most 1000 characters")
        
        return True
    
    @staticmethod
    def validate_category(category: str) -> bool:
        if not isinstance(category, str):
            raise TaskValidationError("Category must be a string")
            
        if not category.strip():
            raise TaskValidationError("Category is required and cannot be empty")
        
        if len(category.strip()) > 50:
            raise TaskValidationError("Category must have at most 50 characters")
        
        return True
    
    @staticmethod
    def validate_priority(priority: Priority) -> bool:
        if not isinstance(priority, Priority):
            raise TaskValidationError("Priority must be a Priority enum instance")
        
        return True
    
    @staticmethod
    def validate_due_date(due_date: Optional[date]) -> bool:
        if due_date is not None and not isinstance(due_date, date):
            raise TaskValidationError("Due date must be a date instance or None")
        
        return True
    
    @staticmethod
    def validate_task_id(task_id: str) -> bool:
        if not isinstance(task_id, str):
            raise TaskValidationError("Task ID must be a string")
        
        if not task_id.strip():
            raise TaskValidationError("Task ID cannot be empty")
        
        return True