from domain.contracts.task_repository_interface import TaskRepositoryInterface
from application.usecases.base_usecase import BaseUseCase
from application.usecases.task.dto.input.search_input_dtos import FilterTasksByPriorityInputDTO
from application.usecases.task.dto.output.search_output_dtos import SearchTasksOutputDTO


class FilterTasksByPriorityUseCase(BaseUseCase[FilterTasksByPriorityInputDTO, SearchTasksOutputDTO]):
    """Use case for filtering tasks by priority"""
    
    def __init__(self, repository: TaskRepositoryInterface):
        self._repository = repository
    
    def execute(self, input_dto: FilterTasksByPriorityInputDTO) -> SearchTasksOutputDTO:
        """Execute the filter tasks by priority use case
        
        Args:
            input_dto: Input data for filtering tasks by priority
            
        Returns:
            SearchTasksOutputDTO: Result containing filtered tasks
        """
        try:
            # Filter tasks by priority
            tasks = self._repository.find_by_priority(input_dto.priority)
            
            return SearchTasksOutputDTO(
                success=True,
                message=f"Encontradas {len(tasks)} tarefa(s) com prioridade '{input_dto.priority.value}'",
                tasks=tasks,
                search_criteria=f"prioridade = {input_dto.priority.value}"
            )
                
        except Exception as e:
            return SearchTasksOutputDTO(
                success=False,
                message=f"Erro ao filtrar tarefas por prioridade: {str(e)}",
                search_criteria=f"prioridade = {input_dto.priority.value}"
            )