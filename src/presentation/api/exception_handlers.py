"""Exception handlers for FastAPI"""

from datetime import datetime
from typing import Dict, Any
import logging

try:
    from fastapi import Request, HTTPException, status
    from fastapi.responses import JSONResponse
    from fastapi.exceptions import RequestValidationError
    from pydantic import ValidationError
except ImportError:
    # Fallback when FastAPI is not installed
    Request = None
    HTTPException = None
    status = None
    JSONResponse = None
    RequestValidationError = None
    ValidationError = None

from infrastructure.exceptions import (
    TaskManagerError,
    DomainError,
    ApplicationError,
    InfrastructureError,
    PresentationError,
    TaskNotFoundError,
    ValidationError as DomainValidationError,
    InvalidInputError,
    UseCaseError
)
from infrastructure.logging_config import LoggerMixin


class ExceptionHandlers(LoggerMixin):
    """Exception handlers for FastAPI application"""

    @staticmethod
    def create_error_response(
        message: str,
        error_code: str = None,
        details: Dict[str, Any] = None,
        status_code: int = 500
    ) -> JSONResponse:
        """Create standardized error response"""
        if not JSONResponse:
            return {"error": "FastAPI not available"}
            
        return JSONResponse(
            status_code=status_code,
            content={
                "success": False,
                "message": message,
                "error_code": error_code,
                "details": details,
                "timestamp": datetime.now().isoformat()
            }
        )

    @classmethod
    def task_manager_error_handler(cls, request: Request, exc: TaskManagerError) -> JSONResponse:
        """Handle TaskManagerError and its subclasses"""
        logger = logging.getLogger(__name__)
        
        # Log the error
        logger.error(f"TaskManagerError occurred: {exc}", extra={
            "error_type": type(exc).__name__,
            "error_code": getattr(exc, 'error_code', None),
            "details": getattr(exc, 'details', None),
            "path": str(request.url) if request else "unknown"
        })

        # Determine status code based on exception type
        if isinstance(exc, TaskNotFoundError):
            status_code = 404
            error_code = "TASK_NOT_FOUND"
        elif isinstance(exc, (DomainValidationError, InvalidInputError)):
            status_code = 400
            error_code = "VALIDATION_ERROR"
        elif isinstance(exc, UseCaseError):
            status_code = 422
            error_code = "USE_CASE_ERROR"
        elif isinstance(exc, DomainError):
            status_code = 400
            error_code = "DOMAIN_ERROR"
        elif isinstance(exc, ApplicationError):
            status_code = 422
            error_code = "APPLICATION_ERROR"
        elif isinstance(exc, InfrastructureError):
            status_code = 503
            error_code = "INFRASTRUCTURE_ERROR"
        elif isinstance(exc, PresentationError):
            status_code = 400
            error_code = "PRESENTATION_ERROR"
        else:
            status_code = 500
            error_code = "INTERNAL_ERROR"

        return cls.create_error_response(
            message=str(exc),
            error_code=error_code,
            details=getattr(exc, 'details', None),
            status_code=status_code
        )

    @classmethod
    def validation_error_handler(cls, request: Request, exc: Exception) -> JSONResponse:
        """Handle Pydantic validation errors"""
        logger = logging.getLogger(__name__)
        
        # Handle both RequestValidationError and ValidationError
        if hasattr(exc, 'errors'):
            errors = exc.errors()
            error_details = []
            
            for error in errors:
                error_details.append({
                    "field": ".".join(str(loc) for loc in error.get("loc", [])),
                    "message": error.get("msg", ""),
                    "type": error.get("type", ""),
                    "input": error.get("input")
                })
        else:
            error_details = [{"message": str(exc)}]

        logger.warning(f"Validation error: {exc}", extra={
            "error_details": error_details,
            "path": str(request.url) if request else "unknown"
        })

        return cls.create_error_response(
            message="Validation failed",
            error_code="VALIDATION_ERROR",
            details={"errors": error_details},
            status_code=422
        )

    @classmethod
    def http_exception_handler(cls, request: Request, exc: HTTPException) -> JSONResponse:
        """Handle HTTPException"""
        logger = logging.getLogger(__name__)
        
        logger.warning(f"HTTP exception: {exc.status_code} - {exc.detail}", extra={
            "status_code": exc.status_code,
            "path": str(request.url) if request else "unknown"
        })

        return cls.create_error_response(
            message=exc.detail,
            error_code=f"HTTP_{exc.status_code}",
            status_code=exc.status_code
        )

    @classmethod
    def general_exception_handler(cls, request: Request, exc: Exception) -> JSONResponse:
        """Handle general exceptions"""
        logger = logging.getLogger(__name__)
        
        logger.error(f"Unhandled exception: {exc}", extra={
            "error_type": type(exc).__name__,
            "path": str(request.url) if request else "unknown"
        }, exc_info=True)

        return cls.create_error_response(
            message="Internal server error",
            error_code="INTERNAL_ERROR",
            details={"error_type": type(exc).__name__},
            status_code=500
        )


def setup_exception_handlers(app):
    """Setup exception handlers for FastAPI app"""
    if not app:
        return
        
    handlers = ExceptionHandlers()

    # Custom exception handlers
    app.add_exception_handler(TaskManagerError, handlers.task_manager_error_handler)
    
    # Only add these handlers if the classes are available (FastAPI installed)
    if RequestValidationError:
        app.add_exception_handler(RequestValidationError, handlers.validation_error_handler)
    if ValidationError:
        app.add_exception_handler(ValidationError, handlers.validation_error_handler)
    if HTTPException:
        app.add_exception_handler(HTTPException, handlers.http_exception_handler)
    
    # General exception handler
    app.add_exception_handler(Exception, handlers.general_exception_handler)