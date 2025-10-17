from datetime import datetime
from typing import List, Dict, Any
from application.usecases.base_usecase import BaseUseCase
from domain.contracts.task_repository_interface import TaskRepositoryInterface

class CreateBackupInputDTO:
    """Input DTO for creating backup."""
    
    def __init__(self, filename: str = None):
        self.filename = filename or f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        self.timestamp = datetime.now()
    
    def validate(self):
        if not isinstance(self.filename, str):
            raise ValueError("filename must be a string")

class CreateBackupOutputDTO:
    """Output DTO for creating backup."""
    
    def __init__(self, backup_path: str, tasks_count: int = 0, success: bool = True, message: str = "Backup created successfully"):
        self.backup_path = backup_path
        self.tasks_count = tasks_count
        self.success = success
        self.message = message
        self.timestamp = datetime.now()

class CreateBackupUseCase(BaseUseCase):
    """Use case for creating backup of tasks."""
    
    def __init__(self, task_repository: TaskRepositoryInterface):
        self._task_repository = task_repository
    
    def execute(self, input_dto: CreateBackupInputDTO) -> CreateBackupOutputDTO:
        """
        Create backup of all tasks.
        
        Args:
            input_dto: CreateBackupInputDTO with backup parameters
            
        Returns:
            CreateBackupOutputDTO with backup result
        """
        try:
            input_dto.validate()
            
            tasks = self._task_repository.get_all()
            tasks_count = len(tasks)
            
            # Use repository's backup functionality if available
            if hasattr(self._task_repository, 'create_backup'):
                success = self._task_repository.create_backup()
                if success:
                    return CreateBackupOutputDTO(
                        backup_path=input_dto.filename,
                        tasks_count=tasks_count,
                        success=True,
                        message=f"Backup created successfully with {tasks_count} tasks"
                    )
            
            # Fallback: manual backup creation
            backup_data = {
                'backup_info': {
                    'created_at': datetime.now().isoformat(),
                    'total_tasks': tasks_count,
                    'version': '1.0'
                },
                'tasks': []
            }
            
            for task in tasks:
                task_dict = {
                    'id': task.id,
                    'title': task.title,
                    'description': task.description,
                    'priority': task.priority.name,
                    'status': task.status.name,
                    'category': task.category,
                    'created_at': task.created_at.isoformat() if task.created_at else None,
                    'updated_at': task.updated_at.isoformat() if task.updated_at else None,
                    'due_date': task.due_date.isoformat() if task.due_date else None,
                    'completed_at': task.completed_at.isoformat() if task.completed_at else None,
                    'tags': task.tags or []
                }
                backup_data['tasks'].append(task_dict)
            
            import json
            with open(input_dto.filename, 'w', encoding='utf-8') as f:
                json.dump(backup_data, f, indent=2, ensure_ascii=False)
            
            return CreateBackupOutputDTO(
                backup_path=input_dto.filename,
                tasks_count=tasks_count,
                success=True,
                message=f"Manual backup created successfully with {tasks_count} tasks"
            )
            
        except Exception as e:
            return CreateBackupOutputDTO(
                backup_path=input_dto.filename,
                tasks_count=0,
                success=False,
                message=f"Error creating backup: {str(e)}"
            )