"""Pydantic models for API requests and responses"""

from datetime import date, datetime
from typing import Optional, List
from pydantic import BaseModel, Field, validator
from enum import Enum

from domain.enums.priority import Priority
from domain.enums.status import Status


class PriorityModel(str, Enum):
    """API Priority enum"""
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"


class StatusModel(str, Enum):
    """API Status enum"""
    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"


# Request Models
class CreateTaskRequest(BaseModel):
    """Request model for creating a task"""
    title: str = Field(..., min_length=1, max_length=200, description="Task title")
    description: str = Field(default="", max_length=1000, description="Task description")
    category: str = Field(default="General", min_length=1, max_length=50, description="Task category")
    priority: PriorityModel = Field(default=PriorityModel.MEDIUM, description="Task priority")
    due_date: Optional[date] = Field(default=None, description="Task due date")

    @validator('title')
    def title_must_not_be_empty(cls, v):
        if not v or not v.strip():
            raise ValueError('Title cannot be empty')
        return v.strip()

    @validator('category')
    def category_must_not_be_empty(cls, v):
        if not v or not v.strip():
            raise ValueError('Category cannot be empty')
        return v.strip()

    @validator('due_date')
    def due_date_must_be_future(cls, v):
        if v and v < date.today():
            raise ValueError('Due date must be in the future')
        return v

    class Config:
        schema_extra = {
            "example": {
                "title": "Implement API endpoints",
                "description": "Create REST API endpoints for task management",
                "category": "Development",
                "priority": "HIGH",
                "due_date": "2024-12-31"
            }
        }


class UpdateTaskRequest(BaseModel):
    """Request model for updating a task"""
    title: Optional[str] = Field(None, min_length=1, max_length=200, description="Task title")
    description: Optional[str] = Field(None, max_length=1000, description="Task description")
    category: Optional[str] = Field(None, min_length=1, max_length=50, description="Task category")
    priority: Optional[PriorityModel] = Field(None, description="Task priority")
    status: Optional[StatusModel] = Field(None, description="Task status")
    due_date: Optional[date] = Field(None, description="Task due date")

    @validator('title')
    def title_must_not_be_empty(cls, v):
        if v is not None and (not v or not v.strip()):
            raise ValueError('Title cannot be empty')
        return v.strip() if v else v

    @validator('category')
    def category_must_not_be_empty(cls, v):
        if v is not None and (not v or not v.strip()):
            raise ValueError('Category cannot be empty')
        return v.strip() if v else v

    @validator('due_date')
    def due_date_must_be_future(cls, v):
        if v and v < date.today():
            raise ValueError('Due date must be in the future')
        return v

    class Config:
        schema_extra = {
            "example": {
                "title": "Updated task title",
                "status": "IN_PROGRESS",
                "priority": "HIGH"
            }
        }


class TaskFilterRequest(BaseModel):
    """Request model for filtering tasks"""
    status: Optional[StatusModel] = Field(None, description="Filter by status")
    priority: Optional[PriorityModel] = Field(None, description="Filter by priority")
    category: Optional[str] = Field(None, description="Filter by category")
    page: int = Field(1, ge=1, description="Page number")
    page_size: int = Field(10, ge=1, le=100, description="Page size")

    class Config:
        schema_extra = {
            "example": {
                "status": "PENDING",
                "priority": "HIGH",
                "category": "Development",
                "page": 1,
                "page_size": 10
            }
        }


# Response Models
class TaskResponse(BaseModel):
    """Response model for a task"""
    id: str = Field(..., description="Task ID")
    title: str = Field(..., description="Task title")
    description: str = Field(..., description="Task description")
    category: str = Field(..., description="Task category")
    priority: PriorityModel = Field(..., description="Task priority")
    status: StatusModel = Field(..., description="Task status")
    created_at: datetime = Field(..., description="Creation timestamp")
    due_date: Optional[date] = Field(None, description="Due date")
    completed_at: Optional[datetime] = Field(None, description="Completion timestamp")

    class Config:
        orm_mode = True
        schema_extra = {
            "example": {
                "id": "123e4567-e89b-12d3-a456-426614174000",
                "title": "Implement API endpoints",
                "description": "Create REST API endpoints for task management",
                "category": "Development",
                "priority": "HIGH",
                "status": "PENDING",
                "created_at": "2024-01-15T10:30:00Z",
                "due_date": "2024-12-31",
                "completed_at": None
            }
        }


class TaskListResponse(BaseModel):
    """Response model for task list"""
    tasks: List[TaskResponse] = Field(..., description="List of tasks")
    total: int = Field(..., description="Total number of tasks")
    page: int = Field(..., description="Current page")
    page_size: int = Field(..., description="Page size")
    total_pages: int = Field(..., description="Total pages")

    class Config:
        schema_extra = {
            "example": {
                "tasks": [],
                "total": 50,
                "page": 1,
                "page_size": 10,
                "total_pages": 5
            }
        }


class ApiResponse(BaseModel):
    """Generic API response model"""
    success: bool = Field(..., description="Operation success status")
    message: str = Field(..., description="Response message")
    timestamp: datetime = Field(default_factory=datetime.now, description="Response timestamp")

    class Config:
        schema_extra = {
            "example": {
                "success": True,
                "message": "Operation completed successfully",
                "timestamp": "2024-01-15T10:30:00Z"
            }
        }


class TaskCreateResponse(ApiResponse):
    """Response model for task creation"""
    data: Optional[TaskResponse] = Field(None, description="Created task data")

    class Config:
        schema_extra = {
            "example": {
                "success": True,
                "message": "Task created successfully",
                "timestamp": "2024-01-15T10:30:00Z",
                "data": {
                    "id": "123e4567-e89b-12d3-a456-426614174000",
                    "title": "New task",
                    "description": "Task description",
                    "category": "General",
                    "priority": "MEDIUM",
                    "status": "PENDING",
                    "created_at": "2024-01-15T10:30:00Z",
                    "due_date": None,
                    "completed_at": None
                }
            }
        }


class ErrorResponse(BaseModel):
    """Error response model"""
    success: bool = Field(False, description="Always false for errors")
    message: str = Field(..., description="Error message")
    error_code: Optional[str] = Field(None, description="Error code")
    details: Optional[dict] = Field(None, description="Error details")
    timestamp: datetime = Field(default_factory=datetime.now, description="Error timestamp")

    class Config:
        schema_extra = {
            "example": {
                "success": False,
                "message": "Task not found",
                "error_code": "TASK_NOT_FOUND",
                "details": {"task_id": "invalid-id"},
                "timestamp": "2024-01-15T10:30:00Z"
            }
        }


class HealthResponse(BaseModel):
    """Health check response model"""
    status: str = Field(..., description="Service status")
    timestamp: datetime = Field(default_factory=datetime.now, description="Health check timestamp")
    version: str = Field("1.0.0", description="API version")
    database: str = Field(..., description="Database status")

    class Config:
        schema_extra = {
            "example": {
                "status": "healthy",
                "timestamp": "2024-01-15T10:30:00Z",
                "version": "1.0.0",
                "database": "connected"
            }
        }


class StatisticsResponse(BaseModel):
    """Statistics response model"""
    total_tasks: int = Field(..., description="Total number of tasks")
    completed_tasks: int = Field(..., description="Number of completed tasks")
    pending_tasks: int = Field(..., description="Number of pending tasks")
    overdue_tasks: int = Field(..., description="Number of overdue tasks")
    completion_rate: float = Field(..., description="Task completion rate")

    class Config:
        schema_extra = {
            "example": {
                "total_tasks": 100,
                "completed_tasks": 75,
                "pending_tasks": 20,
                "overdue_tasks": 5,
                "completion_rate": 0.75
            }
        }