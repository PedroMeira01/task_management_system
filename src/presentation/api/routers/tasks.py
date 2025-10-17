"""Task API router - Using FastAPI Dependency Injection"""

from typing import List, Dict, Any, Optional

try:
    from fastapi import APIRouter, Depends, HTTPException, Query, Path
    from fastapi import status as http_status
except ImportError:
    # Fallback when FastAPI is not installed
    APIRouter = None
    Depends = None
    HTTPException = None
    Query = None
    Path = None
    http_status = None

from infrastructure.logging_config import LoggerMixin, audit_logger
from infrastructure.exceptions import TaskNotFoundError, ValidationError
from ..dependencies import (
    get_create_task_use_case,
    get_list_tasks_use_case,
    get_get_task_by_id_use_case,
    get_update_task_use_case,
    get_delete_task_use_case,
    get_filter_tasks_by_status_use_case,
    get_filter_tasks_by_priority_use_case,
    get_filter_tasks_by_category_use_case
)
from ..models.converters import ModelConverter


class TaskRouter(LoggerMixin):
    """Task API router class - Using FastAPI DI"""
    
    def __init__(self):
        self.router = APIRouter(prefix="/api/v1/tasks", tags=["tasks"]) if APIRouter else None
        self.setup_routes()
    
    def setup_routes(self):
        """Setup all task routes"""
        if not self.router:
            return
            
        # GET /api/v1/tasks - List tasks with optional filtering
        @self.router.get("/", response_model=Dict[str, Any])
        async def list_tasks(
            status: Optional[str] = Query(None, description="Filter by status"),
            priority: Optional[str] = Query(None, description="Filter by priority"), 
            category: Optional[str] = Query(None, description="Filter by category"),
            page: int = Query(1, ge=1, description="Page number"),
            page_size: int = Query(10, ge=1, le=100, description="Page size"),
            list_use_case = Depends(get_list_tasks_use_case),
            filter_by_status_use_case = Depends(get_filter_tasks_by_status_use_case),
            filter_by_priority_use_case = Depends(get_filter_tasks_by_priority_use_case),
            filter_by_category_use_case = Depends(get_filter_tasks_by_category_use_case)
        ):
            """List tasks with optional filtering and pagination"""
            self.logger.info("Listing tasks", extra={
                "filters": {"status": status, "priority": priority, "category": category},
                "pagination": {"page": page, "page_size": page_size}
            })
            
            try:
                # Apply filters if provided
                tasks = []
                
                if status:
                    filter_dto = ModelConverter.filter_request_to_dtos({"status": status})[0]
                    output = filter_by_status_use_case.execute(filter_dto)
                    tasks = output.tasks if output.success else []
                elif priority:
                    filter_dto = ModelConverter.filter_request_to_dtos({"priority": priority})[0]
                    output = filter_by_priority_use_case.execute(filter_dto)
                    tasks = output.tasks if output.success else []
                elif category:
                    filter_dto = ModelConverter.filter_request_to_dtos({"category": category})[0]
                    output = filter_by_category_use_case.execute(filter_dto)
                    tasks = output.tasks if output.success else []
                else:
                    # No filters, get all tasks
                    from application.usecases.task.dto.input.task_input_dtos import ListTasksInputDTO
                    output = list_use_case.execute(ListTasksInputDTO())
                    tasks = output.tasks if output.success else []
                
                # Apply pagination
                start_idx = (page - 1) * page_size
                end_idx = start_idx + page_size
                paginated_tasks = tasks[start_idx:end_idx]
                
                # Create mock output for converter
                from application.usecases.task.dto.output.task_output_dtos import ListTasksOutputDTO
                mock_output = ListTasksOutputDTO(
                    success=True,
                    message="Tasks retrieved successfully",
                    tasks=paginated_tasks
                )
                
                response = ModelConverter.list_output_to_response(mock_output, page, page_size)
                response["total"] = len(tasks)  # Update with actual total
                response["total_pages"] = max(1, (len(tasks) + page_size - 1) // page_size)
                
                audit_logger.info("Tasks listed successfully", extra={
                    "total_tasks": len(tasks),
                    "returned_tasks": len(paginated_tasks)
                })
                
                return response
                
            except Exception as e:
                self.logger.error(f"Error listing tasks: {e}", exc_info=True)
                raise HTTPException(status_code=500, detail=str(e)) if HTTPException else e

        # POST /api/v1/tasks - Create new task
        @self.router.post("/", response_model=Dict[str, Any], status_code=201 if http_status else 201)
        async def create_task(
            task_data: Dict[str, Any],
            use_case = Depends(get_create_task_use_case)
        ):
            """Create a new task"""
            self.logger.info("Creating task", extra={"task_data": task_data})
            
            try:
                # Convert request to DTO
                create_dto = ModelConverter.create_request_to_dto(task_data)
                
                # Execute use case
                output = use_case.execute(create_dto)
                
                if output.success:
                    response = ModelConverter.create_output_to_response(output)
                    audit_logger.info("Task created successfully", extra={"task_id": output.task_id})
                    return response
                else:
                    self.logger.warning(f"Task creation failed: {output.message}")
                    raise HTTPException(status_code=400, detail=output.message) if HTTPException else Exception(output.message)
                    
            except ValidationError as e:
                self.logger.warning(f"Validation error creating task: {e}")
                raise HTTPException(status_code=422, detail=str(e)) if HTTPException else e
            except Exception as e:
                self.logger.error(f"Error creating task: {e}", exc_info=True)
                raise HTTPException(status_code=500, detail=str(e)) if HTTPException else e

        # GET /api/v1/tasks/{task_id} - Get task by ID
        @self.router.get("/{task_id}", response_model=Dict[str, Any])
        async def get_task(
            task_id: str = Path(..., description="Task ID"),
            use_case = Depends(get_get_task_by_id_use_case)
        ):
            """Get a task by ID"""
            self.logger.info("Getting task", extra={"task_id": task_id})
            
            try:
                from application.usecases.task.dto.input.task_input_dtos import GetTaskInputDTO
                
                # Execute use case  
                output = use_case.execute(GetTaskInputDTO(task_id=task_id))
                
                response = ModelConverter.get_task_output_to_response(output)
                
                if not output.success:
                    raise HTTPException(status_code=404, detail=output.message) if HTTPException else TaskNotFoundError(task_id)
                
                audit_logger.info("Task retrieved successfully", extra={"task_id": task_id})
                return response
                
            except TaskNotFoundError as e:
                self.logger.warning(f"Task not found: {task_id}")
                raise HTTPException(status_code=404, detail=str(e)) if HTTPException else e
            except Exception as e:
                self.logger.error(f"Error getting task: {e}", exc_info=True)
                raise HTTPException(status_code=500, detail=str(e)) if HTTPException else e

        # PUT /api/v1/tasks/{task_id} - Update task
        @self.router.put("/{task_id}", response_model=Dict[str, Any])
        async def update_task(
            task_id: str = Path(..., description="Task ID"),
            task_data: Dict[str, Any] = None,
            use_case = Depends(get_update_task_use_case)
        ):
            """Update a task"""
            self.logger.info("Updating task", extra={"task_id": task_id, "task_data": task_data})
            
            try:
                # Convert request to DTO
                update_dto = ModelConverter.update_request_to_dto(task_id, task_data or {})
                
                # Execute use case
                output = use_case.execute(update_dto)
                
                if output.success:
                    response = {
                        "success": output.success,
                        "message": output.message,
                        "timestamp": output.timestamp,
                        "data": ModelConverter.task_to_response(output.task) if output.task else None
                    }
                    audit_logger.info("Task updated successfully", extra={"task_id": task_id})
                    return response
                else:
                    raise HTTPException(status_code=404, detail=output.message) if HTTPException else TaskNotFoundError(task_id)
                    
            except TaskNotFoundError as e:
                self.logger.warning(f"Task not found for update: {task_id}")
                raise HTTPException(status_code=404, detail=str(e)) if HTTPException else e
            except ValidationError as e:
                self.logger.warning(f"Validation error updating task: {e}")
                raise HTTPException(status_code=422, detail=str(e)) if HTTPException else e
            except Exception as e:
                self.logger.error(f"Error updating task: {e}", exc_info=True)
                raise HTTPException(status_code=500, detail=str(e)) if HTTPException else e

        # DELETE /api/v1/tasks/{task_id} - Delete task
        @self.router.delete("/{task_id}", response_model=Dict[str, Any])
        async def delete_task(
            task_id: str = Path(..., description="Task ID"),
            use_case = Depends(get_delete_task_use_case)
        ):
            """Delete a task"""
            self.logger.info("Deleting task", extra={"task_id": task_id})
            
            try:
                from application.usecases.task.dto.input.task_input_dtos import DeleteTaskInputDTO
                
                # Execute use case
                output = use_case.execute(DeleteTaskInputDTO(task_id=task_id))
                
                response = ModelConverter.delete_output_to_response(output)
                
                if not output.success:
                    raise HTTPException(status_code=404, detail=output.message) if HTTPException else TaskNotFoundError(task_id)
                
                audit_logger.info("Task deleted successfully", extra={"task_id": task_id})
                return response
                
            except TaskNotFoundError as e:
                self.logger.warning(f"Task not found for deletion: {task_id}")
                raise HTTPException(status_code=404, detail=str(e)) if HTTPException else e
            except Exception as e:
                self.logger.error(f"Error deleting task: {e}", exc_info=True)
                raise HTTPException(status_code=500, detail=str(e)) if HTTPException else e

    def get_router(self):
        """Get the FastAPI router"""
        return self.router


def get_task_router():
    """Factory function to get task router"""
    task_router = TaskRouter()
    return task_router.get_router()