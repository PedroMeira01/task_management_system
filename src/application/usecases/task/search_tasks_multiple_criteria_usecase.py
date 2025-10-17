from datetime import datetime
from typing import List, Dict, Any
from application.usecases.base_usecase import BaseUseCase
from domain.contracts.task_repository_interface import TaskRepositoryInterface
from domain.entities.task import Task

class SearchTasksMultipleCriteriaInputDTO:
    """Input DTO for searching tasks with multiple criteria."""
    
    def __init__(self, criteria: Dict[str, Any]):
        self.criteria = criteria or {}
        self.timestamp = datetime.now()
    
    def validate(self):
        if not isinstance(self.criteria, dict):
            raise ValueError("criteria must be a dictionary")
        if not self.criteria:
            raise ValueError("At least one search criterion must be provided")

class SearchTasksMultipleCriteriaOutputDTO:
    """Output DTO for multiple criteria search results."""
    
    def __init__(self, tasks: List[Task], criteria_description: str, success: bool = True, message: str = "Multiple criteria search completed"):
        self.tasks = tasks
        self.criteria_description = criteria_description
        self.success = success
        self.message = message
        self.timestamp = datetime.now()

class SearchTasksMultipleCriteriaUseCase(BaseUseCase):
    """Use case for searching tasks using multiple criteria simultaneously."""
    
    def __init__(self, task_repository: TaskRepositoryInterface):
        self._task_repository = task_repository
    
    def execute(self, input_dto: SearchTasksMultipleCriteriaInputDTO) -> SearchTasksMultipleCriteriaOutputDTO:
        """
        Search tasks using multiple criteria.
        
        Args:
            input_dto: SearchTasksMultipleCriteriaInputDTO with search criteria
            
        Returns:
            SearchTasksMultipleCriteriaOutputDTO with matching tasks
        """
        try:
            input_dto.validate()
            
            # Use repository's search method if available
            if hasattr(self._task_repository, 'search_tasks'):
                tasks = self._task_repository.search_tasks(**input_dto.criteria)
            else:
                # Fallback: manual filtering
                all_tasks = self._task_repository.get_all()
                tasks = self._filter_tasks_manually(all_tasks, input_dto.criteria)
            
            # Generate description of criteria used
            criteria_description = self._generate_criteria_description(input_dto.criteria)
            
            return SearchTasksMultipleCriteriaOutputDTO(
                tasks=tasks,
                criteria_description=criteria_description,
                success=True,
                message=f"Found {len(tasks)} tasks matching criteria: {criteria_description}"
            )
            
        except Exception as e:
            return SearchTasksMultipleCriteriaOutputDTO(
                tasks=[],
                criteria_description="",
                success=False,
                message=f"Error searching tasks with multiple criteria: {str(e)}"
            )
    
    def _filter_tasks_manually(self, tasks: List[Task], criteria: Dict[str, Any]) -> List[Task]:
        """Manual filtering when repository doesn't support complex search."""
        filtered_tasks = tasks
        
        for criterion, value in criteria.items():
            if criterion == 'title' and value:
                filtered_tasks = [task for task in filtered_tasks if value.lower() in task.title.lower()]
            elif criterion == 'description' and value:
                filtered_tasks = [task for task in filtered_tasks if value.lower() in (task.description or '').lower()]
            elif criterion == 'status' and value:
                filtered_tasks = [task for task in filtered_tasks if task.status.name == value]
            elif criterion == 'priority' and value:
                filtered_tasks = [task for task in filtered_tasks if task.priority.name == value]
            elif criterion == 'category' and value:
                filtered_tasks = [task for task in filtered_tasks if task.category and task.category.lower() == value.lower()]
            elif criterion == 'overdue' and value:
                filtered_tasks = [task for task in filtered_tasks if task.is_overdue()]
            elif criterion == 'has_due_date' and value:
                filtered_tasks = [task for task in filtered_tasks if task.due_date is not None]
            elif criterion == 'tags' and value:
                # Filter by tags (if task has any of the specified tags)
                if isinstance(value, list):
                    filtered_tasks = [task for task in filtered_tasks 
                                    if task.tags and any(tag in task.tags for tag in value)]
                else:
                    filtered_tasks = [task for task in filtered_tasks 
                                    if task.tags and value in task.tags]
        
        return filtered_tasks
    
    def _generate_criteria_description(self, criteria: Dict[str, Any]) -> str:
        """Generate a human-readable description of the search criteria."""
        descriptions = []
        
        for criterion, value in criteria.items():
            if criterion == 'title' and value:
                descriptions.append(f"title contains '{value}'")
            elif criterion == 'description' and value:
                descriptions.append(f"description contains '{value}'")
            elif criterion == 'status' and value:
                descriptions.append(f"status is '{value}'")
            elif criterion == 'priority' and value:
                descriptions.append(f"priority is '{value}'")
            elif criterion == 'category' and value:
                descriptions.append(f"category is '{value}'")
            elif criterion == 'overdue' and value:
                descriptions.append("is overdue")
            elif criterion == 'has_due_date' and value:
                descriptions.append("has due date")
            elif criterion == 'tags' and value:
                if isinstance(value, list):
                    descriptions.append(f"has tags: {', '.join(value)}")
                else:
                    descriptions.append(f"has tag '{value}'")
        
        return " and ".join(descriptions)