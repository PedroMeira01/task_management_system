"""Simplified Task API router for testing"""

from typing import Dict, Any, Optional

try:
    from fastapi import APIRouter, Depends, HTTPException, Query, Path
    from fastapi import status as http_status
except ImportError:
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
    get_mark_task_completed_use_case,
)


# Create router directly (simplified approach)
router = APIRouter(prefix="/api/v1/tasks", tags=["tasks"]) if APIRouter else None

if router:
    @router.get("/", response_model=Dict[str, Any])
    async def list_tasks(
        page: int = Query(1, ge=1, description="Page number"),
        page_size: int = Query(10, ge=1, le=100, description="Page size"),
        use_case = Depends(get_list_tasks_use_case)
    ):
        """List all tasks"""
        try:
            from application.usecases.task.dto.input.task_input_dtos import ListTasksInputDTO
            
            output = use_case.execute(ListTasksInputDTO())
            
            if output.success:
                # Apply pagination
                tasks = output.tasks or []
                start_idx = (page - 1) * page_size
                end_idx = start_idx + page_size
                paginated_tasks = tasks[start_idx:end_idx]
                
                # Simple response format
                return {
                    "success": True,
                    "tasks": [
                        {
                            "id": task.id,
                            "title": task.title,
                            "description": task.description,
                            "category": task.category,
                            "priority": task.priority.value,
                            "status": task.status.value,
                            "created_at": task.created_at.isoformat(),
                            "due_date": task.due_date.isoformat() if task.due_date else None,
                            "completed_at": task.completed_at.isoformat() if task.completed_at else None
                        }
                        for task in paginated_tasks
                    ],
                    "total": len(tasks),
                    "page": page,
                    "page_size": page_size
                }
            else:
                return {"success": False, "message": output.message, "tasks": []}
                
        except Exception as e:
            if HTTPException:
                raise HTTPException(status_code=500, detail=str(e))
            return {"success": False, "error": str(e)}

    @router.post("/", response_model=Dict[str, Any])
    async def create_task(
        task_data: Dict[str, Any],
        use_case = Depends(get_create_task_use_case)
    ):
        """Create a new task"""
        try:
            from application.usecases.task.dto.input.task_input_dtos import CreateTaskInputDTO
            from domain.enums.priority import Priority
            
            # Simple conversion
            priority_map = {"LOW": Priority.LOW, "MEDIUM": Priority.MEDIUM, "HIGH": Priority.HIGH}
            priority = priority_map.get(task_data.get("priority", "MEDIUM"), Priority.MEDIUM)
            
            dto = CreateTaskInputDTO(
                title=task_data.get("title", ""),
                description=task_data.get("description", ""),
                category=task_data.get("category", "General"),
                priority=priority,
                due_date=None  # Simplified for now
            )
            
            output = use_case.execute(dto)
            
            return {
                "success": output.success,
                "message": output.message,
                "task_id": output.task_id if output.success else None
            }
                
        except Exception as e:
            if HTTPException:
                raise HTTPException(status_code=400, detail=str(e))
            return {"success": False, "error": str(e)}

    @router.get("/{task_id}", response_model=Dict[str, Any])
    async def get_task(
        task_id: str = Path(..., description="Task ID"),
        use_case = Depends(get_get_task_by_id_use_case)
    ):
        """Get a task by ID"""
        try:
            from application.usecases.task.dto.input.task_input_dtos import GetTaskInputDTO
            
            dto = GetTaskInputDTO(task_id=task_id)
            output = use_case.execute(dto)
            
            if output.success and output.task:
                task = output.task
                return {
                    "success": True,
                    "task": {
                        "id": task.id,
                        "title": task.title,
                        "description": task.description,
                        "category": task.category,
                        "priority": task.priority.value,
                        "status": task.status.value,
                        "created_at": task.created_at.isoformat(),
                        "due_date": task.due_date.isoformat() if task.due_date else None,
                        "completed_at": task.completed_at.isoformat() if task.completed_at else None
                    }
                }
            else:
                if HTTPException:
                    raise HTTPException(status_code=404, detail=output.message)
                return {"success": False, "message": output.message}
                
        except Exception as e:
            if HTTPException:
                raise HTTPException(status_code=500, detail=str(e))
            return {"success": False, "error": str(e)}

    @router.put("/{task_id}", response_model=Dict[str, Any])
    async def update_task(
        task_id: str = Path(..., description="Task ID"),
        task_data: Dict[str, Any] = {},
        use_case = Depends(get_update_task_use_case),
        get_task_use_case = Depends(get_get_task_by_id_use_case)
    ):
        """Update a task"""
        try:
            from application.usecases.task.dto.input.task_input_dtos import UpdateTaskInputDTO, GetTaskInputDTO
            from domain.enums.priority import Priority
            
            # First get the existing task to fill in missing values
            get_dto = GetTaskInputDTO(task_id=task_id)
            existing_task_output = get_task_use_case.execute(get_dto)
            
            if not existing_task_output.success:
                if HTTPException:
                    raise HTTPException(status_code=404, detail="Task not found")
                return {"success": False, "message": "Task not found"}
            
            existing_task = existing_task_output.task
            
            # Simple conversion
            priority_map = {"LOW": Priority.LOW, "MEDIUM": Priority.MEDIUM, "HIGH": Priority.HIGH}
            
            # Use existing values as defaults, update only provided fields
            dto = UpdateTaskInputDTO(
                task_id=task_id,
                title=task_data.get("title", existing_task.title),
                description=task_data.get("description", existing_task.description),
                category=task_data.get("category", existing_task.category),
                priority=priority_map.get(task_data.get("priority"), existing_task.priority) if "priority" in task_data else existing_task.priority,
                due_date=existing_task.due_date  # Keep existing due_date for now
            )
            
            output = use_case.execute(dto)
            
            return {
                "success": output.success,
                "message": output.message,
                "task_id": output.task.id if output.success and output.task else None
            }
                
        except Exception as e:
            if HTTPException:
                raise HTTPException(status_code=400, detail=str(e))
            return {"success": False, "error": str(e)}

    @router.delete("/{task_id}", response_model=Dict[str, Any])
    async def delete_task(
        task_id: str = Path(..., description="Task ID"),
        use_case = Depends(get_delete_task_use_case)
    ):
        """Delete a task"""
        try:
            from application.usecases.task.dto.input.task_input_dtos import DeleteTaskInputDTO
            
            dto = DeleteTaskInputDTO(task_id=task_id)
            output = use_case.execute(dto)
            
            return {
                "success": output.success,
                "message": output.message
            }
                
        except Exception as e:
            if HTTPException:
                raise HTTPException(status_code=400, detail=str(e))
            return {"success": False, "error": str(e)}

    @router.patch("/{task_id}/complete", response_model=Dict[str, Any])
    async def mark_task_completed(
        task_id: str = Path(..., description="Task ID"),
        use_case = Depends(get_mark_task_completed_use_case)
    ):
        """Mark a task as completed"""
        try:
            from application.usecases.task.dto.input.task_input_dtos import MarkTaskCompletedInputDTO
            
            dto = MarkTaskCompletedInputDTO(task_id=task_id)
            output = use_case.execute(dto)
            
            return {
                "success": output.success,
                "message": output.message
            }
                
        except Exception as e:
            if HTTPException:
                raise HTTPException(status_code=400, detail=str(e))
            return {"success": False, "error": str(e)}


def get_task_router():
    """Get the simplified task router"""
    return router