from typing import Any, Dict, List
from datetime import datetime
from .base_presenter import BasePresenter
from domain.entities.task import Task
from domain.enums.priority import Priority
from domain.enums.status import Status
from domain.exceptions.task_validation_error import TaskValidationError


class TaskPresenter(BasePresenter[Task]):
    """Presenter for Task entities - handles conversion and formatting"""
    
    def to_dict(self, task: Task) -> Dict[str, Any]:
        """Convert a task object to dictionary format"""
        return {
            'id': task.id,
            'title': task.title,
            'description': task.description,
            'category': task.category,
            'priority': task.priority.value,
            'status': task.status.value,
            'created_at': task.created_at.isoformat(),
            'due_date': task.due_date.isoformat() if task.due_date else None,
            'completed_at': task.completed_at.isoformat() if task.completed_at else None
        }
    
    def from_dict(self, data: Dict[str, Any]) -> Task:
        """Create task from dictionary data"""
        try:
            # Validate required fields
            required_fields = ['id', 'title', 'description', 'category', 'priority', 'status', 'created_at']
            for field in required_fields:
                if field not in data:
                    raise TaskValidationError(f"Required field missing: {field}")
            
            # Parse due_date
            due_date = None
            if data.get('due_date'):
                due_date = datetime.fromisoformat(data['due_date']).date()
            
            # Create task from storage (data already validated)
            task = Task._create_from_storage(
                title=data['title'],
                description=data['description'],
                category=data['category'],
                priority=Priority(data['priority']),
                due_date=due_date
            )
            
            # Set specific fields
            task.id = data['id']
            task.status = Status(data['status'])
            task.created_at = datetime.fromisoformat(data['created_at'])
            
            if data.get('completed_at'):
                task.completed_at = datetime.fromisoformat(data['completed_at'])
            
            return task
            
        except (KeyError, ValueError, TypeError) as e:
            raise TaskValidationError(f"Error creating task from dictionary: {e}")
    
    def _to_txt_format(self, tasks: List[Task]) -> str:
        """Convert tasks to text format"""
        lines = []
        lines.append("📋 Relatório de Tarefas")
        lines.append("=" * 50)
        lines.append(f"Data: {datetime.now().strftime('%d/%m/%Y %H:%M')}")
        lines.append(f"Total de tarefas: {len(tasks)}")
        lines.append("")
        
        for i, task in enumerate(tasks, 1):
            lines.append(f"{i:3}. {task}")
            if task.description:
                lines.append(f"     Descrição: {task.description}")
            lines.append(f"     Criada em: {task.created_at.strftime('%d/%m/%Y %H:%M')}")
            lines.append("")
        
        return "\n".join(lines)
    
    def to_export_format(self, tasks: List[Task], format_type: str) -> Any:
        """Override to customize JSON structure for tasks"""
        if format_type.lower() == 'json':
            return {
                'exportacao': {
                    'data': datetime.now().isoformat(),
                    'total_tarefas': len(tasks)  # Keep original field name for backward compatibility
                },
                'tasks': [self.to_dict(task) for task in tasks]  # Keep original field name
            }
        else:
            return super().to_export_format(tasks, format_type)