from domain.contracts.task_repository_interface import TaskRepositoryInterface
from application.usecases.base_usecase import BaseUseCase
from application.usecases.task.dto.input.task_input_dtos import ListTasksInputDTO
from application.usecases.task.dto.output.task_output_dtos import ListTasksOutputDTO


class ListTasksUseCase(BaseUseCase[ListTasksInputDTO, ListTasksOutputDTO]):
    """Use case for listing all tasks"""
    
    def __init__(self, repository: TaskRepositoryInterface):
        self._repository = repository
    
    def execute(self, input_dto: ListTasksInputDTO) -> ListTasksOutputDTO:
        """Execute the list tasks use case
        
        Args:
            input_dto: Input data for listing tasks
            
        Returns:
            ListTasksOutputDTO: Result containing all tasks
        """
        try:
            # Get all tasks from repository
            tasks = self._repository.load_all()
            
            return ListTasksOutputDTO(
                success=True,
                message=f"Carregadas {len(tasks)} tarefas com sucesso",
                tasks=tasks
            )
                
        except Exception as e:
            return ListTasksOutputDTO(
                success=False,
                message=f"Erro ao carregar tarefas: {str(e)}",
                tasks=[]
            )