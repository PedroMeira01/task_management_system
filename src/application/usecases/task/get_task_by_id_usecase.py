from domain.contracts.task_repository_interface import TaskRepositoryInterface
from application.usecases.base_usecase import BaseUseCase
from application.usecases.task.dto.input.task_input_dtos import GetTaskInputDTO
from application.usecases.task.dto.output.task_output_dtos import GetTaskOutputDTO


class GetTaskByIdUseCase(BaseUseCase[GetTaskInputDTO, GetTaskOutputDTO]):
    """Use case for getting a task by its ID"""
    
    def __init__(self, repository: TaskRepositoryInterface):
        self._repository = repository
    
    def execute(self, input_dto: GetTaskInputDTO) -> GetTaskOutputDTO:
        """Execute the get task by ID use case
        
        Args:
            input_dto: Input data containing the task ID
            
        Returns:
            GetTaskOutputDTO: Result containing the task or error message
        """
        try:
            # Get the task by ID
            task = self._repository.get_by_id(input_dto.task_id)
            
            if task:
                return GetTaskOutputDTO(
                    success=True,
                    message=f"Tarefa encontrada: {task.title}",
                    task=task
                )
            else:
                return GetTaskOutputDTO(
                    success=False,
                    message=f"Tarefa com ID {input_dto.task_id} não encontrada"
                )
                
        except Exception as e:
            return GetTaskOutputDTO(
                success=False,
                message=f"Erro inesperado ao buscar tarefa: {str(e)}"
            )