"""Logging configuration and utilities for the task management system"""

import logging
import logging.config
import sys
from pathlib import Path
from datetime import datetime
from typing import Dict, Any, Optional


class TaskManagerFormatter(logging.Formatter):
    """Custom formatter for task management system"""
    
    # Color codes for different log levels
    COLORS = {
        'DEBUG': '\033[36m',    # Cyan
        'INFO': '\033[32m',     # Green  
        'WARNING': '\033[33m',  # Yellow
        'ERROR': '\033[31m',    # Red
        'CRITICAL': '\033[35m', # Magenta
    }
    RESET = '\033[0m'
    
    def format(self, record):
        # Add color to level name
        if hasattr(record, 'levelname'):
            color = self.COLORS.get(record.levelname, '')
            record.levelname_colored = f"{color}{record.levelname}{self.RESET}"
        
        # Add timestamp
        record.timestamp = datetime.fromtimestamp(record.created).strftime('%Y-%m-%d %H:%M:%S')
        
        return super().format(record)


def get_logging_config(log_level: str = "INFO", log_file: Optional[str] = None) -> Dict[str, Any]:
    """Get logging configuration dictionary"""
    
    config = {
        'version': 1,
        'disable_existing_loggers': False,
        'formatters': {
            'detailed': {
                '()': TaskManagerFormatter,
                'format': '[{timestamp}] {levelname_colored} {name}: {message}',
                'style': '{'
            },
            'simple': {
                'format': '[{levelname}] {name}: {message}',
                'style': '{'
            },
            'json': {
                'format': '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "logger": "%(name)s", "message": "%(message)s", "module": "%(module)s", "function": "%(funcName)s"}',
                'datefmt': '%Y-%m-%d %H:%M:%S'
            }
        },
        'handlers': {
            'console': {
                'class': 'logging.StreamHandler',
                'level': log_level,
                'formatter': 'detailed',
                'stream': sys.stdout
            }
        },
        'loggers': {
            'task_manager': {
                'level': log_level,
                'handlers': ['console'],
                'propagate': False
            },
            'task_manager.application': {
                'level': log_level,
                'handlers': ['console'],
                'propagate': False
            },
            'task_manager.domain': {
                'level': log_level,
                'handlers': ['console'], 
                'propagate': False
            },
            'task_manager.infrastructure': {
                'level': log_level,
                'handlers': ['console'],
                'propagate': False
            },
            'task_manager.presentation': {
                'level': log_level,
                'handlers': ['console'],
                'propagate': False
            }
        },
        'root': {
            'level': 'WARNING',
            'handlers': ['console']
        }
    }
    
    # Add file handler if log_file is specified
    if log_file:
        config['handlers']['file'] = {
            'class': 'logging.handlers.RotatingFileHandler',
            'level': log_level,
            'formatter': 'json',
            'filename': log_file,
            'maxBytes': 10 * 1024 * 1024,  # 10MB
            'backupCount': 5,
            'encoding': 'utf-8'
        }
        
        # Add file handler to all loggers
        for logger_config in config['loggers'].values():
            logger_config['handlers'].append('file')
    
    return config


def setup_logging(log_level: str = "INFO", log_file: Optional[str] = None) -> None:
    """Setup logging for the application"""
    
    # Create logs directory if using file logging
    if log_file:
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Configure logging
    config = get_logging_config(log_level, log_file)
    logging.config.dictConfig(config)
    
    # Get root logger and log startup
    logger = logging.getLogger('task_manager')
    logger.info("🚀 Task Manager logging system initialized")
    logger.debug(f"Log level: {log_level}")
    if log_file:
        logger.debug(f"Log file: {log_file}")


def get_logger(name: str) -> logging.Logger:
    """Get a logger with the specified name"""
    return logging.getLogger(f'task_manager.{name}')


class LoggerMixin:
    """Mixin class to add logging capabilities to any class"""
    
    @property
    def logger(self) -> logging.Logger:
        """Get logger for this class"""
        module_name = self.__class__.__module__.replace('src.', '')
        class_name = self.__class__.__name__
        return get_logger(f'{module_name}.{class_name}')


class AuditLogger:
    """Special logger for audit events"""
    
    def __init__(self):
        self.logger = get_logger('audit')
    
    def log_task_created(self, task_id: str, title: str, user_id: Optional[str] = None):
        """Log task creation event"""
        self.logger.info(f"TASK_CREATED: id={task_id}, title='{title}', user={user_id or 'system'}")
    
    def log_task_updated(self, task_id: str, changes: Dict[str, Any], user_id: Optional[str] = None):
        """Log task update event"""
        changes_str = ', '.join(f"{k}={v}" for k, v in changes.items())
        self.logger.info(f"TASK_UPDATED: id={task_id}, changes=({changes_str}), user={user_id or 'system'}")
    
    def log_task_deleted(self, task_id: str, user_id: Optional[str] = None):
        """Log task deletion event"""
        self.logger.info(f"TASK_DELETED: id={task_id}, user={user_id or 'system'}")
    
    def log_task_completed(self, task_id: str, user_id: Optional[str] = None):
        """Log task completion event"""
        self.logger.info(f"TASK_COMPLETED: id={task_id}, user={user_id or 'system'}")
    
    def log_export_operation(self, format_type: str, task_count: int, user_id: Optional[str] = None):
        """Log export operation"""
        self.logger.info(f"EXPORT_{format_type.upper()}: tasks={task_count}, user={user_id or 'system'}")
    
    def log_backup_operation(self, task_count: int, user_id: Optional[str] = None):
        """Log backup operation"""
        self.logger.info(f"BACKUP_CREATED: tasks={task_count}, user={user_id or 'system'}")


# Global audit logger instance
audit_logger = AuditLogger()