from datetime import datetime
from typing import List
from application.usecases.base_usecase import BaseUseCase
from domain.contracts.task_repository_interface import TaskRepositoryInterface
from domain.entities.task import Task
import csv
import io

class ExportTasksToCsvInputDTO:
    """Input DTO for exporting tasks to CSV."""
    
    def __init__(self, filepath: str = None):
        self.filepath = filepath or f"tasks_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        self.timestamp = datetime.now()
    
    def validate(self):
        if not isinstance(self.filepath, str):
            raise ValueError("filepath must be a string")
        if not self.filepath.endswith('.csv'):
            raise ValueError("filepath must have .csv extension")

class ExportTasksToCsvOutputDTO:
    """Output DTO for exporting tasks to CSV."""
    
    def __init__(self, filepath: str, tasks_count: int = 0, success: bool = True, message: str = "Tasks exported to CSV successfully"):
        self.filepath = filepath
        self.tasks_count = tasks_count
        self.success = success
        self.message = message
        self.timestamp = datetime.now()

class ExportTasksToCsvUseCase(BaseUseCase):
    """Use case for exporting tasks to CSV format."""
    
    def __init__(self, task_repository: TaskRepositoryInterface):
        self._task_repository = task_repository
    
    def execute(self, input_dto: ExportTasksToCsvInputDTO) -> ExportTasksToCsvOutputDTO:
        """
        Export tasks to CSV format.
        
        Args:
            input_dto: ExportTasksToCsvInputDTO with export parameters
            
        Returns:
            ExportTasksToCsvOutputDTO with export result
        """
        try:
            input_dto.validate()
            
            tasks = self._task_repository.get_all()
            
            # Write to CSV file
            with open(input_dto.filepath, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = [
                    'ID', 'Title', 'Description', 'Priority', 'Status', 'Category',
                    'Created At', 'Updated At', 'Due Date', 'Completed At', 'Tags'
                ]
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                # Write header
                writer.writeheader()
                
                # Write tasks
                for task in tasks:
                    writer.writerow({
                        'ID': task.id,
                        'Title': task.title,
                        'Description': task.description or '',
                        'Priority': task.priority.name,
                        'Status': task.status.name,
                        'Category': task.category or '',
                        'Created At': task.created_at.strftime('%Y-%m-%d %H:%M:%S') if task.created_at else '',
                        'Updated At': task.updated_at.strftime('%Y-%m-%d %H:%M:%S') if task.updated_at else '',
                        'Due Date': task.due_date.strftime('%Y-%m-%d %H:%M:%S') if task.due_date else '',
                        'Completed At': task.completed_at.strftime('%Y-%m-%d %H:%M:%S') if task.completed_at else '',
                        'Tags': ', '.join(task.tags) if task.tags else ''
                    })
            
            return ExportTasksToCsvOutputDTO(
                filepath=input_dto.filepath,
                tasks_count=len(tasks),
                success=True,
                message=f"Successfully exported {len(tasks)} tasks to {input_dto.filepath}"
            )
            
        except Exception as e:
            return ExportTasksToCsvOutputDTO(
                filepath=input_dto.filepath,
                tasks_count=0,
                success=False,
                message=f"Error exporting tasks to CSV: {str(e)}"
            )