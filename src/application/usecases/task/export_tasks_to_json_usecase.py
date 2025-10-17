from datetime import datetime
from typing import List, Dict, Any
from application.usecases.base_usecase import BaseUseCase
from domain.contracts.task_repository_interface import TaskRepositoryInterface
from domain.entities.task import Task
import json

class ExportTasksToJsonInputDTO:
    """Input DTO for exporting tasks to JSON."""
    
    def __init__(self, filepath: str = None):
        self.filepath = filepath or f"tasks_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        self.timestamp = datetime.now()
    
    def validate(self):
        if not isinstance(self.filepath, str):
            raise ValueError("filepath must be a string")
        if not self.filepath.endswith('.json'):
            raise ValueError("filepath must have .json extension")

class ExportTasksToJsonOutputDTO:
    """Output DTO for exporting tasks to JSON."""
    
    def __init__(self, filepath: str, tasks_count: int = 0, success: bool = True, message: str = "Tasks exported to JSON successfully"):
        self.filepath = filepath
        self.tasks_count = tasks_count
        self.success = success
        self.message = message
        self.timestamp = datetime.now()

class ExportTasksToJsonUseCase(BaseUseCase):
    """Use case for exporting tasks to JSON format."""
    
    def __init__(self, task_repository: TaskRepositoryInterface):
        self._task_repository = task_repository
    
    def execute(self, input_dto: ExportTasksToJsonInputDTO) -> ExportTasksToJsonOutputDTO:
        """
        Export tasks to JSON format.
        
        Args:
            input_dto: ExportTasksToJsonInputDTO with export parameters
            
        Returns:
            ExportTasksToJsonOutputDTO with export result
        """
        try:
            input_dto.validate()
            
            tasks = self._task_repository.get_all()
            
            # Convert tasks to dictionary format
            tasks_data = []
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
                tasks_data.append(task_dict)
            
            # Write to file
            export_data = {
                'export_info': {
                    'exported_at': datetime.now().isoformat(),
                    'total_tasks': len(tasks_data),
                    'format_version': '1.0'
                },
                'tasks': tasks_data
            }
            
            with open(input_dto.filepath, 'w', encoding='utf-8') as f:
                json.dump(export_data, f, indent=2, ensure_ascii=False)
            
            return ExportTasksToJsonOutputDTO(
                filepath=input_dto.filepath,
                tasks_count=len(tasks_data),
                success=True,
                message=f"Successfully exported {len(tasks_data)} tasks to {input_dto.filepath}"
            )
            
        except Exception as e:
            return ExportTasksToJsonOutputDTO(
                filepath=input_dto.filepath,
                tasks_count=0,
                success=False,
                message=f"Error exporting tasks to JSON: {str(e)}"
            )