"""System API router for health checks and statistics"""

from typing import Dict, Any
from datetime import datetime

try:
    from fastapi import APIRouter, Depends
    from fastapi import status as http_status
except ImportError:
    # Fallback when FastAPI is not installed
    APIRouter = None
    Depends = None
    http_status = None

from infrastructure.logging_config import LoggerMixin
from infrastructure.database import get_session
from ..dependencies import (
    get_list_tasks_use_case,
    get_get_overdue_tasks_use_case,
    get_get_all_categories_use_case,
    get_create_backup_use_case,
    get_clear_completed_tasks_use_case
)


class SystemRouter(LoggerMixin):
    """System API router class"""
    
    def __init__(self):
        self.router = APIRouter(prefix="/api/v1/system", tags=["system"]) if APIRouter else None
        self.setup_routes()
    
    def setup_routes(self):
        """Setup all system routes"""
        if not self.router:
            return
            
        # GET /api/v1/system/health - Health check
        @self.router.get("/health", response_model=Dict[str, Any])
        async def health_check():
            """Health check endpoint"""
            self.logger.info("Health check requested")
            
            # Check database connection
            database_status = "connected"
            try:
                session = get_session()
                # Try a simple query to test connection
                session.execute("SELECT 1")
                session.close()
            except Exception as e:
                self.logger.error(f"Database connection failed: {e}")
                database_status = "disconnected"
            
            response = {
                "status": "healthy" if database_status == "connected" else "unhealthy",
                "timestamp": datetime.now().isoformat(),
                "version": "1.0.0",
                "database": database_status
            }
            
            self.logger.info("Health check completed", extra=response)
            return response

        # GET /api/v1/system/statistics - Get system statistics
        @self.router.get("/statistics", response_model=Dict[str, Any])
        async def get_statistics(
            list_use_case = Depends(get_list_tasks_use_case),
            overdue_use_case = Depends(get_get_overdue_tasks_use_case)
        ):
            """Get system statistics"""
            self.logger.info("Statistics requested")
            
            try:
                from application.usecases.task.dto.input.task_input_dtos import (
                    ListTasksInputDTO,
                    GetOverdueTasksInputDTO
                )
                from domain.enums.status import Status
                from datetime import date
                
                # Get all tasks
                all_tasks_output = list_use_case.execute(ListTasksInputDTO())
                all_tasks = all_tasks_output.tasks if all_tasks_output.success else []
                
                # Get overdue tasks
                overdue_output = overdue_use_case.execute(GetOverdueTasksInputDTO(reference_date=date.today()))
                overdue_tasks = overdue_output.tasks if overdue_output.success else []
                
                # Calculate statistics
                total_tasks = len(all_tasks)
                completed_tasks = len([t for t in all_tasks if t.status == Status.COMPLETED])
                pending_tasks = len([t for t in all_tasks if t.status == Status.PENDING])
                in_progress_tasks = len([t for t in all_tasks if t.status == Status.IN_PROGRESS])
                overdue_count = len(overdue_tasks)
                
                completion_rate = (completed_tasks / total_tasks) if total_tasks > 0 else 0.0
                
                response = {
                    "total_tasks": total_tasks,
                    "completed_tasks": completed_tasks,
                    "pending_tasks": pending_tasks,
                    "in_progress_tasks": in_progress_tasks,
                    "overdue_tasks": overdue_count,
                    "completion_rate": round(completion_rate, 2),
                    "timestamp": datetime.now().isoformat()
                }
                
                self.logger.info("Statistics calculated successfully", extra=response)
                return response
                
            except Exception as e:
                self.logger.error(f"Error calculating statistics: {e}", exc_info=True)
                return {
                    "error": "Failed to calculate statistics",
                    "message": str(e),
                    "timestamp": datetime.now().isoformat()
                }

        # GET /api/v1/system/categories - Get all categories
        @self.router.get("/categories", response_model=Dict[str, Any])
        async def get_categories(
            container: UseCaseContainer = Depends(self.get_container)
        ):
            """Get all task categories"""
            self.logger.info("Categories requested")
            
            try:
                from application.usecases.task.dto.input.task_input_dtos import GetAllCategoriesInputDTO
                
                use_case = container.get_get_all_categories_use_case()
                output = use_case.execute(GetAllCategoriesInputDTO())
                
                if output.success:
                    response = {
                        "success": True,
                        "categories": output.categories,
                        "count": len(output.categories),
                        "timestamp": output.timestamp.isoformat() if output.timestamp else datetime.now().isoformat()
                    }
                else:
                    response = {
                        "success": False,
                        "message": output.message,
                        "categories": [],
                        "count": 0,
                        "timestamp": datetime.now().isoformat()
                    }
                
                self.logger.info("Categories retrieved successfully", extra={
                    "count": len(output.categories) if output.success else 0
                })
                return response
                
            except Exception as e:
                self.logger.error(f"Error getting categories: {e}", exc_info=True)
                return {
                    "success": False,
                    "error": "Failed to get categories",
                    "message": str(e),
                    "categories": [],
                    "count": 0,
                    "timestamp": datetime.now().isoformat()
                }

        # POST /api/v1/system/backup - Create backup
        @self.router.post("/backup", response_model=Dict[str, Any])
        async def create_backup(
            container: UseCaseContainer = Depends(self.get_container)
        ):
            """Create a system backup"""
            self.logger.info("Backup creation requested")
            
            try:
                from application.usecases.task.dto.input.task_input_dtos import CreateBackupInputDTO
                
                use_case = container.get_create_backup_use_case()
                output = use_case.execute(CreateBackupInputDTO())
                
                response = {
                    "success": output.success,
                    "message": output.message,
                    "backup_path": getattr(output, 'backup_path', None),
                    "tasks_count": getattr(output, 'tasks_count', 0),
                    "timestamp": output.timestamp.isoformat() if output.timestamp else datetime.now().isoformat()
                }
                
                if output.success:
                    self.logger.info("Backup created successfully", extra={
                        "backup_path": response["backup_path"],
                        "tasks_count": response["tasks_count"]
                    })
                else:
                    self.logger.warning(f"Backup creation failed: {output.message}")
                
                return response
                
            except Exception as e:
                self.logger.error(f"Error creating backup: {e}", exc_info=True)
                return {
                    "success": False,
                    "error": "Failed to create backup",
                    "message": str(e),
                    "timestamp": datetime.now().isoformat()
                }

        # DELETE /api/v1/system/tasks/completed - Clear completed tasks
        @self.router.delete("/tasks/completed", response_model=Dict[str, Any])
        async def clear_completed_tasks(
            container: UseCaseContainer = Depends(self.get_container)
        ):
            """Clear all completed tasks"""
            self.logger.info("Clear completed tasks requested")
            
            try:
                from application.usecases.task.dto.input.task_input_dtos import ClearCompletedTasksInputDTO
                
                use_case = container.get_clear_completed_tasks_use_case()
                output = use_case.execute(ClearCompletedTasksInputDTO())
                
                response = {
                    "success": output.success,
                    "message": output.message,
                    "deleted_count": getattr(output, 'deleted_count', 0),
                    "timestamp": output.timestamp.isoformat() if output.timestamp else datetime.now().isoformat()
                }
                
                if output.success:
                    self.logger.info("Completed tasks cleared successfully", extra={
                        "deleted_count": response["deleted_count"]
                    })
                else:
                    self.logger.warning(f"Clear completed tasks failed: {output.message}")
                
                return response
                
            except Exception as e:
                self.logger.error(f"Error clearing completed tasks: {e}", exc_info=True)
                return {
                    "success": False,
                    "error": "Failed to clear completed tasks",
                    "message": str(e),
                    "timestamp": datetime.now().isoformat()
                }

    def get_router(self):
        """Get the FastAPI router"""
        return self.router


def get_system_router():
    """Factory function to get system router"""
    system_router = SystemRouter()
    return system_router.get_router()