from datetime import datetime
from typing import List
from application.usecases.base_usecase import BaseUseCase
from domain.contracts.task_repository_interface import TaskRepositoryInterface

class GetAllCategoriesInputDTO:
    """Input DTO for getting all categories."""
    
    def __init__(self):
        self.timestamp = datetime.now()
    
    def validate(self):
        # No validation needed for this use case
        pass

class GetAllCategoriesOutputDTO:
    """Output DTO for getting all categories."""
    
    def __init__(self, categories: List[str], success: bool = True, message: str = "Categories retrieved successfully"):
        self.categories = categories
        self.success = success
        self.message = message
        self.timestamp = datetime.now()

class GetAllCategoriesUseCase(BaseUseCase):
    """Use case for getting all unique categories from tasks."""
    
    def __init__(self, task_repository: TaskRepositoryInterface):
        self._task_repository = task_repository
    
    def execute(self, input_dto: GetAllCategoriesInputDTO) -> GetAllCategoriesOutputDTO:
        """
        Get all unique categories from tasks.
        
        Args:
            input_dto: GetAllCategoriesInputDTO
            
        Returns:
            GetAllCategoriesOutputDTO with categories list
        """
        try:
            input_dto.validate()
            
            tasks = self._task_repository.get_all()
            
            # Extract unique categories
            categories = set()
            for task in tasks:
                if task.category:
                    categories.add(task.category)
            
            # Sort categories alphabetically
            sorted_categories = sorted(list(categories))
            
            return GetAllCategoriesOutputDTO(
                categories=sorted_categories,
                success=True,
                message=f"Found {len(sorted_categories)} unique categories"
            )
            
        except Exception as e:
            return GetAllCategoriesOutputDTO(
                categories=[],
                success=False,
                message=f"Error getting categories: {str(e)}"
            )