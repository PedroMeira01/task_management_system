from domain.contracts.task_repository_interface import TaskRepositoryInterface
from application.usecases.base_usecase import BaseUseCase
from application.usecases.task.dto.input.search_input_dtos import SearchTasksByTitleInputDTO
from application.usecases.task.dto.output.search_output_dtos import SearchTasksOutputDTO


class SearchTasksByTitleUseCase(BaseUseCase[SearchTasksByTitleInputDTO, SearchTasksOutputDTO]):
    """Use case for searching tasks by title"""
    
    def __init__(self, repository: TaskRepositoryInterface):
        self._repository = repository
    
    def execute(self, input_dto: SearchTasksByTitleInputDTO) -> SearchTasksOutputDTO:
        """Execute the search tasks by title use case
        
        Args:
            input_dto: Input data for task search
            
        Returns:
            SearchTasksOutputDTO: Result containing found tasks
        """
        try:
            if not input_dto.search_term:
                return SearchTasksOutputDTO(
                    success=False,
                    message="Termo de busca não pode estar vazio",
                    search_criteria=f"título contendo '{input_dto.search_term}'"
                )
            
            # Search tasks by title
            tasks = self._repository.find_by_title_containing(input_dto.search_term)
            
            return SearchTasksOutputDTO(
                success=True,
                message=f"Encontradas {len(tasks)} tarefa(s) com '{input_dto.search_term}'",
                tasks=tasks,
                search_criteria=f"título contendo '{input_dto.search_term}'"
            )
                
        except Exception as e:
            return SearchTasksOutputDTO(
                success=False,
                message=f"Erro ao buscar tarefas: {str(e)}",
                search_criteria=f"título contendo '{input_dto.search_term}'"
            )