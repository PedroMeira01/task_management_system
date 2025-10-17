from dataclasses import dataclass
from typing import Optional
from datetime import datetime, date
from infrastructure.exceptions import ValidationError
from domain.enums.priority import Priority


@dataclass
class CreateTaskInputDTO:
    """Input DTO for creating a new task"""
    title: str
    description: str = ""
    category: str = "General"
    priority: Priority = Priority.MEDIUM
    due_date: Optional[date] = None
    
    def validate(self) -> None:
        """Validate the input data"""
        if not self.title or not self.title.strip():
            raise ValidationError("title", self.title, "Título não pode estar vazio")
        
        if len(self.title) > 200:
            raise ValidationError("title", self.title, "Título não pode ter mais de 200 caracteres")
        
        if self.description and len(self.description) > 1000:
            raise ValidationError("description", self.description, "Descrição não pode ter mais de 1000 caracteres")
        
        if self.category and len(self.category) > 50:
            raise ValidationError("category", self.category, "Categoria não pode ter mais de 50 caracteres")
        
        if self.due_date and self.due_date < datetime.now().date():
            raise ValidationError("due_date", self.due_date, "Data de vencimento não pode ser no passado")


@dataclass
class UpdateTaskInputDTO:
    """Input DTO for updating an existing task"""
    task_id: str
    title: str
    description: str = ""
    category: str = "General"
    priority: Priority = Priority.MEDIUM
    due_date: Optional[date] = None
    
    def validate(self) -> None:
        """Validate the input data"""
        if not self.task_id or not self.task_id.strip():
            raise ValidationError("task_id", self.task_id, "ID da tarefa não pode estar vazio")
        
        if not self.title or not self.title.strip():
            raise ValidationError("title", self.title, "Título não pode estar vazio")
        
        if len(self.title) > 200:
            raise ValidationError("title", self.title, "Título não pode ter mais de 200 caracteres")
        
        if self.description and len(self.description) > 1000:
            raise ValidationError("description", self.description, "Descrição não pode ter mais de 1000 caracteres")
        
        if self.category and len(self.category) > 50:
            raise ValidationError("category", self.category, "Categoria não pode ter mais de 50 caracteres")


@dataclass
class DeleteTaskInputDTO:
    """Input DTO for deleting a task"""
    task_id: str


@dataclass
class GetTaskInputDTO:
    """Input DTO for getting a task by ID"""
    task_id: str


@dataclass
class MarkTaskCompletedInputDTO:
    """Input DTO for marking a task as completed"""
    task_id: str


@dataclass
class ListTasksInputDTO:
    """Input DTO for listing tasks (can be extended with filters)"""
    pass


@dataclass
class ClearCompletedTasksInputDTO:
    """Input DTO for clearing completed tasks"""
    pass