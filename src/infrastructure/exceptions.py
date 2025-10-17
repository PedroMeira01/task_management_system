"""Custom exceptions for the task management system"""

from typing import Optional, Dict, Any


class TaskManagerError(Exception):
    """Base exception for all task manager errors"""
    
    def __init__(self, message: str, error_code: Optional[str] = None, details: Optional[Dict[str, Any]] = None):
        super().__init__(message)
        self.message = message
        self.error_code = error_code or self.__class__.__name__
        self.details = details or {}
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert exception to dictionary for API responses"""
        return {
            "error": self.error_code,
            "message": self.message,
            "details": self.details
        }


# Domain Exceptions
class DomainError(TaskManagerError):
    """Base class for domain-related errors"""
    pass


class ValidationError(DomainError):
    """Raised when domain validation fails"""
    
    def __init__(self, field: str, value: Any, message: str):
        super().__init__(f"Validation failed for '{field}': {message}")
        self.field = field
        self.value = value
        self.details = {"field": field, "value": str(value)}


class TaskNotFoundError(DomainError):
    """Raised when a task is not found"""
    
    def __init__(self, task_id: str):
        super().__init__(f"Task with ID '{task_id}' not found")
        self.task_id = task_id
        self.details = {"task_id": task_id}


class InvalidTaskStatusError(DomainError):
    """Raised when trying to set an invalid task status"""
    
    def __init__(self, current_status: str, new_status: str):
        super().__init__(f"Cannot change task status from '{current_status}' to '{new_status}'")
        self.current_status = current_status
        self.new_status = new_status
        self.details = {"current_status": current_status, "new_status": new_status}


class InvalidPriorityError(DomainError):
    """Raised when an invalid priority is provided"""
    
    def __init__(self, priority: str, valid_priorities: list):
        super().__init__(f"Invalid priority '{priority}'. Valid priorities: {', '.join(valid_priorities)}")
        self.priority = priority
        self.valid_priorities = valid_priorities
        self.details = {"priority": priority, "valid_priorities": valid_priorities}


class InvalidDateError(DomainError):
    """Raised when an invalid date is provided"""
    
    def __init__(self, date_field: str, date_value: str, message: str):
        super().__init__(f"Invalid {date_field}: {message}")
        self.date_field = date_field
        self.date_value = date_value
        self.details = {"date_field": date_field, "date_value": date_value}


# Application Exceptions  
class ApplicationError(TaskManagerError):
    """Base class for application-related errors"""
    pass


class UseCaseError(ApplicationError):
    """Raised when a use case fails"""
    pass


class InvalidInputError(ApplicationError):
    """Raised when use case input is invalid"""
    
    def __init__(self, input_name: str, message: str):
        super().__init__(f"Invalid input '{input_name}': {message}")
        self.input_name = input_name
        self.details = {"input_name": input_name}


class BusinessRuleViolationError(ApplicationError):
    """Raised when a business rule is violated"""
    
    def __init__(self, rule_name: str, message: str):
        super().__init__(f"Business rule violation '{rule_name}': {message}")
        self.rule_name = rule_name
        self.details = {"rule_name": rule_name}


class DuplicateTaskError(ApplicationError):
    """Raised when trying to create a duplicate task"""
    
    def __init__(self, title: str):
        super().__init__(f"Task with title '{title}' already exists")
        self.title = title
        self.details = {"title": title}


# Infrastructure Exceptions
class InfrastructureError(TaskManagerError):
    """Base class for infrastructure-related errors"""
    pass


class DatabaseError(InfrastructureError):
    """Raised when database operations fail"""
    
    def __init__(self, operation: str, message: str, original_error: Optional[Exception] = None):
        super().__init__(f"Database {operation} failed: {message}")
        self.operation = operation
        self.original_error = original_error
        self.details = {"operation": operation}
        if original_error:
            self.details["original_error"] = str(original_error)


class ConnectionError(InfrastructureError):
    """Raised when database connection fails"""
    
    def __init__(self, database_url: str, original_error: Optional[Exception] = None):
        super().__init__(f"Failed to connect to database: {database_url}")
        self.database_url = database_url
        self.original_error = original_error
        self.details = {"database_url": database_url}


class FileOperationError(InfrastructureError):
    """Raised when file operations fail"""
    
    def __init__(self, operation: str, file_path: str, message: str):
        super().__init__(f"File {operation} failed for '{file_path}': {message}")
        self.operation = operation
        self.file_path = file_path
        self.details = {"operation": operation, "file_path": file_path}


class BackupError(InfrastructureError):
    """Raised when backup operations fail"""
    
    def __init__(self, message: str, backup_path: Optional[str] = None):
        super().__init__(f"Backup failed: {message}")
        self.backup_path = backup_path
        if backup_path:
            self.details = {"backup_path": backup_path}


class ExportError(InfrastructureError):
    """Raised when export operations fail"""
    
    def __init__(self, export_format: str, message: str, file_path: Optional[str] = None):
        super().__init__(f"{export_format.upper()} export failed: {message}")
        self.export_format = export_format
        self.file_path = file_path
        self.details = {"export_format": export_format}
        if file_path:
            self.details["file_path"] = file_path


# Presentation Exceptions
class PresentationError(TaskManagerError):
    """Base class for presentation-related errors"""
    pass


class InvalidCommandError(PresentationError):
    """Raised when an invalid command is provided"""
    
    def __init__(self, command: str, available_commands: list):
        super().__init__(f"Invalid command '{command}'. Available commands: {', '.join(available_commands)}")
        self.command = command
        self.available_commands = available_commands
        self.details = {"command": command, "available_commands": available_commands}


class UserInputError(PresentationError):
    """Raised when user input is invalid"""
    
    def __init__(self, input_type: str, message: str):
        super().__init__(f"Invalid {input_type}: {message}")
        self.input_type = input_type
        self.details = {"input_type": input_type}


# Configuration Exceptions
class ConfigurationError(TaskManagerError):
    """Raised when configuration is invalid"""
    
    def __init__(self, config_key: str, message: str):
        super().__init__(f"Configuration error for '{config_key}': {message}")
        self.config_key = config_key
        self.details = {"config_key": config_key}


class EnvironmentVariableError(ConfigurationError):
    """Raised when required environment variable is missing"""
    
    def __init__(self, var_name: str):
        super().__init__(var_name, f"Required environment variable '{var_name}' is not set")
        self.var_name = var_name
        self.details = {"var_name": var_name}


# Exception handler utilities
class ExceptionHandler:
    """Utility class for handling exceptions consistently"""
    
    @staticmethod
    def handle_domain_error(error: DomainError) -> Dict[str, Any]:
        """Handle domain errors consistently"""
        return {
            "success": False,
            "error_type": "domain_error",
            "error": error.to_dict()
        }
    
    @staticmethod
    def handle_application_error(error: ApplicationError) -> Dict[str, Any]:
        """Handle application errors consistently"""
        return {
            "success": False,
            "error_type": "application_error", 
            "error": error.to_dict()
        }
    
    @staticmethod
    def handle_infrastructure_error(error: InfrastructureError) -> Dict[str, Any]:
        """Handle infrastructure errors consistently"""
        return {
            "success": False,
            "error_type": "infrastructure_error",
            "error": error.to_dict()
        }
    
    @staticmethod
    def handle_unexpected_error(error: Exception) -> Dict[str, Any]:
        """Handle unexpected errors consistently"""
        return {
            "success": False,
            "error_type": "unexpected_error",
            "error": {
                "error": "UnexpectedError",
                "message": f"An unexpected error occurred: {str(error)}",
                "details": {"original_error": str(error), "error_type": type(error).__name__}
            }
        }
    
    @staticmethod
    def get_error_response(error: Exception) -> Dict[str, Any]:
        """Get standardized error response for any exception"""
        if isinstance(error, DomainError):
            return ExceptionHandler.handle_domain_error(error)
        elif isinstance(error, ApplicationError):
            return ExceptionHandler.handle_application_error(error)
        elif isinstance(error, InfrastructureError):
            return ExceptionHandler.handle_infrastructure_error(error)
        else:
            return ExceptionHandler.handle_unexpected_error(error)