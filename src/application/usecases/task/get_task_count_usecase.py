from datetime import datetime
from typing import Dict, Any
from application.usecases.base_usecase import BaseUseCase
from domain.contracts.task_repository_interface import TaskRepositoryInterface

class GetTaskCountInputDTO:
    """Input DTO for getting task count."""
    
    def __init__(self):
        self.timestamp = datetime.now()
    
    def validate(self):
        # No validation needed for this use case
        pass

class GetTaskCountOutputDTO:
    """Output DTO for getting task count."""
    
    def __init__(self, count: int, success: bool = True, message: str = "Task count retrieved successfully"):
        self.count = count
        self.success = success
        self.message = message
        self.timestamp = datetime.now()

class GetTaskCountUseCase(BaseUseCase):
    """Use case for getting total count of tasks."""
    
    def __init__(self, task_repository: TaskRepositoryInterface):
        self._task_repository = task_repository
    
    def execute(self, input_dto: GetTaskCountInputDTO) -> GetTaskCountOutputDTO:
        """
        Get total count of tasks.
        
        Args:
            input_dto: GetTaskCountInputDTO
            
        Returns:
            GetTaskCountOutputDTO with task count
        """
        try:
            input_dto.validate()
            
            # Use repository's count method if available
            if hasattr(self._task_repository, 'count_all'):
                count = self._task_repository.count_all()
            else:
                # Fallback: count by getting all tasks
                tasks = self._task_repository.get_all()
                count = len(tasks)
            
            return GetTaskCountOutputDTO(
                count=count,
                success=True,
                message=f"Total tasks: {count}"
            )
            
        except Exception as e:
            return GetTaskCountOutputDTO(
                count=0,
                success=False,
                message=f"Error getting task count: {str(e)}"
            )