"""Utilities for converting between API models and application DTOs"""

from typing import Optional, List
from datetime import date

from domain.entities.task import Task
from domain.enums.priority import Priority
from domain.enums.status import Status
from application.usecases.task.dto.input.task_input_dtos import (
    CreateTaskInputDTO,
    UpdateTaskInputDTO,
    ListTasksInputDTO,
    GetTaskByIdInputDTO,
    DeleteTaskInputDTO,
    FilterTasksByStatusInputDTO,
    FilterTasksByPriorityInputDTO,
    FilterTasksByCategoryInputDTO
)
from application.usecases.task.dto.output.task_output_dtos import (
    CreateTaskOutputDTO,
    UpdateTaskOutputDTO,
    ListTasksOutputDTO,
    GetTaskByIdOutputDTO,
    DeleteTaskOutputDTO
)

try:
    from .task_models import (
        CreateTaskRequest,
        UpdateTaskRequest,
        TaskFilterRequest,
        TaskResponse,
        TaskListResponse,
        TaskCreateResponse,
        ApiResponse,
        PriorityModel,
        StatusModel
    )
except ImportError:
    # Fallback for when pydantic is not installed
    pass


class ModelConverter:
    """Converter between API models and application DTOs"""

    @staticmethod
    def priority_to_domain(api_priority: str) -> Priority:
        """Convert API priority to domain priority"""
        mapping = {
            "LOW": Priority.LOW,
            "MEDIUM": Priority.MEDIUM,
            "HIGH": Priority.HIGH
        }
        return mapping.get(api_priority, Priority.MEDIUM)

    @staticmethod
    def priority_from_domain(domain_priority: Priority) -> str:
        """Convert domain priority to API priority"""
        mapping = {
            Priority.LOW: "LOW",
            Priority.MEDIUM: "MEDIUM",
            Priority.HIGH: "HIGH"
        }
        return mapping.get(domain_priority, "MEDIUM")

    @staticmethod
    def status_to_domain(api_status: str) -> Status:
        """Convert API status to domain status"""
        mapping = {
            "PENDING": Status.PENDING,
            "IN_PROGRESS": Status.IN_PROGRESS,
            "COMPLETED": Status.COMPLETED,
            "CANCELLED": Status.CANCELLED
        }
        return mapping.get(api_status, Status.PENDING)

    @staticmethod
    def status_from_domain(domain_status: Status) -> str:
        """Convert domain status to API status"""
        mapping = {
            Status.PENDING: "PENDING",
            Status.IN_PROGRESS: "IN_PROGRESS",
            Status.COMPLETED: "COMPLETED",
            Status.CANCELLED: "CANCELLED"
        }
        return mapping.get(domain_status, "PENDING")

    @staticmethod
    def create_request_to_dto(request: dict) -> CreateTaskInputDTO:
        """Convert CreateTaskRequest to CreateTaskInputDTO"""
        return CreateTaskInputDTO(
            title=request.get("title"),
            description=request.get("description", ""),
            category=request.get("category", "General"),
            priority=ModelConverter.priority_to_domain(request.get("priority", "MEDIUM")),
            due_date=request.get("due_date")
        )

    @staticmethod
    def update_request_to_dto(task_id: str, request: dict) -> UpdateTaskInputDTO:
        """Convert UpdateTaskRequest to UpdateTaskInputDTO"""
        return UpdateTaskInputDTO(
            task_id=task_id,
            title=request.get("title"),
            description=request.get("description"),
            category=request.get("category"),
            priority=ModelConverter.priority_to_domain(request["priority"]) if request.get("priority") else None,
            status=ModelConverter.status_to_domain(request["status"]) if request.get("status") else None,
            due_date=request.get("due_date")
        )

    @staticmethod
    def task_to_response(task: Task) -> dict:
        """Convert Task entity to TaskResponse dict"""
        return {
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "category": task.category,
            "priority": ModelConverter.priority_from_domain(task.priority),
            "status": ModelConverter.status_from_domain(task.status),
            "created_at": task.created_at,
            "due_date": task.due_date,
            "completed_at": task.completed_at
        }

    @staticmethod
    def create_output_to_response(output: CreateTaskOutputDTO) -> dict:
        """Convert CreateTaskOutputDTO to API response"""
        response = {
            "success": output.success,
            "message": output.message,
            "timestamp": output.timestamp
        }
        
        if output.success and output.task_id:
            # In a real implementation, you'd fetch the created task
            # For now, we'll return minimal data
            response["data"] = {"id": output.task_id}
        
        return response

    @staticmethod
    def list_output_to_response(output: ListTasksOutputDTO, page: int = 1, page_size: int = 10) -> dict:
        """Convert ListTasksOutputDTO to TaskListResponse dict"""
        tasks_data = [ModelConverter.task_to_response(task) for task in output.tasks]
        total_tasks = len(output.tasks)
        total_pages = max(1, (total_tasks + page_size - 1) // page_size)
        
        return {
            "tasks": tasks_data,
            "total": total_tasks,
            "page": page,
            "page_size": page_size,
            "total_pages": total_pages
        }

    @staticmethod
    def get_task_output_to_response(output: GetTaskByIdOutputDTO) -> dict:
        """Convert GetTaskByIdOutputDTO to API response"""
        if output.success and output.task:
            return {
                "success": True,
                "message": output.message,
                "timestamp": output.timestamp,
                "data": ModelConverter.task_to_response(output.task)
            }
        else:
            return {
                "success": False,
                "message": output.message,
                "timestamp": output.timestamp,
                "data": None
            }

    @staticmethod
    def delete_output_to_response(output: DeleteTaskOutputDTO) -> dict:
        """Convert DeleteTaskOutputDTO to API response"""
        return {
            "success": output.success,
            "message": output.message,
            "timestamp": output.timestamp
        }

    @staticmethod
    def filter_request_to_dtos(filter_request: dict):
        """Convert TaskFilterRequest to appropriate filter DTOs"""
        dtos = []
        
        if filter_request.get("status"):
            dtos.append(FilterTasksByStatusInputDTO(
                status=ModelConverter.status_to_domain(filter_request["status"])
            ))
        
        if filter_request.get("priority"):
            dtos.append(FilterTasksByPriorityInputDTO(
                priority=ModelConverter.priority_to_domain(filter_request["priority"])
            ))
        
        if filter_request.get("category"):
            dtos.append(FilterTasksByCategoryInputDTO(
                category=filter_request["category"]
            ))
        
        return dtos

    @staticmethod
    def error_to_response(error: Exception, error_code: Optional[str] = None) -> dict:
        """Convert exception to ErrorResponse dict"""
        return {
            "success": False,
            "message": str(error),
            "error_code": error_code,
            "details": getattr(error, 'details', None),
            "timestamp": None  # Will be set by the response model
        }