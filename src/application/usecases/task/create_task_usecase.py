from domain.entities.task import Task
from domain.contracts.task_repository_interface import TaskRepositoryInterface
from application.usecases.base_usecase import BaseUseCase
from application.usecases.task.dto.input.task_input_dtos import CreateTaskInputDTO
from application.usecases.task.dto.output.task_output_dtos import CreateTaskOutputDTO
from infrastructure.logging_config import LoggerMixin, audit_logger
from infrastructure.exceptions import ValidationError, DuplicateTaskError, UseCaseError


class CreateTaskUseCase(BaseUseCase[CreateTaskInputDTO, CreateTaskOutputDTO], LoggerMixin):
    """Use case for creating a new task"""
    
    def __init__(self, repository: TaskRepositoryInterface):
        self._repository = repository
    
    def execute(self, input_dto: CreateTaskInputDTO) -> CreateTaskOutputDTO:
        """Execute the create task use case
        
        Args:
            input_dto: Input data for task creation
            
        Returns:
            CreateTaskOutputDTO: Result of the task creation
        """
        try:
            self.logger.info(f"Creating new task: title='{input_dto.title}', category='{input_dto.category}'")
            
            # Validate input using DTO validation
            input_dto.validate()
            
            # Check for duplicate titles (optional business rule)
            existing_tasks = self._repository.load_all()
            if any(task.title == input_dto.title for task in existing_tasks):
                raise DuplicateTaskError(input_dto.title)
            
            # Create the task entity
            task = Task(
                title=input_dto.title,
                description=input_dto.description,
                category=input_dto.category,
                priority=input_dto.priority,
                due_date=input_dto.due_date
            )
            
            self.logger.debug(f"Task entity created: id={task.id}")
            
            # Save to repository
            success = self._repository.save_all([task])
            
            if success:
                self.logger.info(f"Task created successfully: id={task.id}")
                audit_logger.log_task_created(task.id, task.title)
                
                return CreateTaskOutputDTO(
                    success=True,
                    message=f"Tarefa '{input_dto.title}' criada com sucesso!",
                    task_id=task.id
                )
            else:
                self.logger.error(f"Failed to save task to repository: title='{input_dto.title}'")
                raise UseCaseError(f"Falha ao salvar tarefa '{input_dto.title}' no repositório")
                
        except (ValidationError, DuplicateTaskError, UseCaseError) as e:
            self.logger.warning(f"Task creation failed: {e}")
            return CreateTaskOutputDTO(
                success=False,
                message=str(e)
            )
        except Exception as e:
            self.logger.error(f"Unexpected error creating task: {e}", exc_info=True)
            return CreateTaskOutputDTO(
                success=False,
                message=f"Erro inesperado ao criar tarefa: {str(e)}"
            )