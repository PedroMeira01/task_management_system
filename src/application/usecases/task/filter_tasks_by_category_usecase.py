from domain.contracts.task_repository_interface import TaskRepositoryInterface
from application.usecases.base_usecase import BaseUseCase
from application.usecases.task.dto.input.search_input_dtos import FilterTasksByCategoryInputDTO
from application.usecases.task.dto.output.search_output_dtos import SearchTasksOutputDTO


class FilterTasksByCategoryUseCase(BaseUseCase[FilterTasksByCategoryInputDTO, SearchTasksOutputDTO]):
    """Use case for filtering tasks by category"""
    
    def __init__(self, repository: TaskRepositoryInterface):
        self._repository = repository
    
    def execute(self, input_dto: FilterTasksByCategoryInputDTO) -> SearchTasksOutputDTO:
        """Execute the filter tasks by category use case
        
        Args:
            input_dto: Input data for filtering tasks by category
            
        Returns:
            SearchTasksOutputDTO: Result containing filtered tasks
        """
        try:
            # Filter tasks by category
            tasks = self._repository.find_by_category(input_dto.category)
            
            return SearchTasksOutputDTO(
                success=True,
                message=f"Encontradas {len(tasks)} tarefa(s) na categoria '{input_dto.category}'",
                tasks=tasks,
                search_criteria=f"categoria = {input_dto.category}"
            )
                
        except Exception as e:
            return SearchTasksOutputDTO(
                success=False,
                message=f"Erro ao filtrar tarefas por categoria: {str(e)}",
                search_criteria=f"categoria = {input_dto.category}"
            )