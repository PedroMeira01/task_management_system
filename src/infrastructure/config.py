"""Configuration management for the task management system"""

import os
from pathlib import Path
from typing import Optional, List
from dataclasses import dataclass, field
from enum import Enum


class Environment(str, Enum):
    """Application environments"""
    DEVELOPMENT = "development"
    TESTING = "testing"
    PRODUCTION = "production"


@dataclass
class DatabaseConfig:
    """Database configuration"""
    url: str = field(default_factory=lambda: os.getenv("DATABASE_URL", "sqlite:///tasks.db"))
    echo: bool = field(default_factory=lambda: os.getenv("DATABASE_ECHO", "False").lower() == "true")
    pool_size: int = field(default_factory=lambda: int(os.getenv("DATABASE_POOL_SIZE", "5")))
    max_overflow: int = field(default_factory=lambda: int(os.getenv("DATABASE_MAX_OVERFLOW", "10")))
    
    @property
    def is_sqlite(self) -> bool:
        """Check if using SQLite database"""
        return self.url.startswith("sqlite")
    
    @property
    def is_postgresql(self) -> bool:
        """Check if using PostgreSQL database"""
        return self.url.startswith("postgresql")


@dataclass
class LoggingConfig:
    """Logging configuration"""
    level: str = field(default_factory=lambda: os.getenv("LOG_LEVEL", "INFO"))
    file_path: Optional[str] = field(default_factory=lambda: os.getenv("LOG_FILE_PATH"))
    max_file_size_mb: int = field(default_factory=lambda: int(os.getenv("LOG_MAX_FILE_SIZE_MB", "10")))
    backup_count: int = field(default_factory=lambda: int(os.getenv("LOG_BACKUP_COUNT", "5")))
    enable_console: bool = field(default_factory=lambda: os.getenv("LOG_ENABLE_CONSOLE", "True").lower() == "true")
    enable_json_format: bool = field(default_factory=lambda: os.getenv("LOG_ENABLE_JSON", "False").lower() == "true")


@dataclass
class BackupConfig:
    """Backup configuration"""
    directory: str = field(default_factory=lambda: os.getenv("BACKUP_DIRECTORY", "backups"))
    max_backups: int = field(default_factory=lambda: int(os.getenv("BACKUP_MAX_COUNT", "10")))
    auto_backup_enabled: bool = field(default_factory=lambda: os.getenv("BACKUP_AUTO_ENABLED", "True").lower() == "true")
    auto_backup_interval_hours: int = field(default_factory=lambda: int(os.getenv("BACKUP_INTERVAL_HOURS", "24")))


@dataclass
class ExportConfig:
    """Export configuration"""
    default_directory: str = field(default_factory=lambda: os.getenv("EXPORT_DEFAULT_DIRECTORY", "exports"))
    max_export_size: int = field(default_factory=lambda: int(os.getenv("EXPORT_MAX_SIZE", "10000")))
    csv_encoding: str = field(default_factory=lambda: os.getenv("EXPORT_CSV_ENCODING", "utf-8"))
    json_indent: int = field(default_factory=lambda: int(os.getenv("EXPORT_JSON_INDENT", "2")))


@dataclass
class SecurityConfig:
    """Security configuration"""
    secret_key: str = field(default_factory=lambda: os.getenv("SECRET_KEY", "dev-key-change-in-production"))
    password_salt: str = field(default_factory=lambda: os.getenv("PASSWORD_SALT", "task-manager-salt"))
    session_timeout_minutes: int = field(default_factory=lambda: int(os.getenv("SESSION_TIMEOUT_MINUTES", "60")))
    max_login_attempts: int = field(default_factory=lambda: int(os.getenv("MAX_LOGIN_ATTEMPTS", "5")))


@dataclass
class APIConfig:
    """API configuration"""
    host: str = field(default_factory=lambda: os.getenv("API_HOST", "localhost"))
    port: int = field(default_factory=lambda: int(os.getenv("API_PORT", "8000")))
    debug: bool = field(default_factory=lambda: os.getenv("API_DEBUG", "False").lower() == "true")
    enable_docs: bool = field(default_factory=lambda: os.getenv("API_ENABLE_DOCS", "True").lower() == "true")
    enable_cors: bool = field(default_factory=lambda: os.getenv("API_ENABLE_CORS", "True").lower() == "true")
    cors_origins: List[str] = field(default_factory=lambda: [origin.strip() for origin in os.getenv("API_CORS_ORIGINS", "*").split(",") if origin.strip()])
    trusted_hosts: List[str] = field(default_factory=lambda: [host.strip() for host in os.getenv("API_TRUSTED_HOSTS", "localhost,127.0.0.1").split(",") if host.strip()])
    rate_limit_per_minute: int = field(default_factory=lambda: int(os.getenv("API_RATE_LIMIT", "60")))
    request_timeout_seconds: int = field(default_factory=lambda: int(os.getenv("API_REQUEST_TIMEOUT", "30")))
    max_request_size: int = field(default_factory=lambda: int(os.getenv("API_MAX_REQUEST_SIZE", "1048576")))  # 1MB


@dataclass
class ValidationConfig:
    """Validation configuration"""
    max_title_length: int = field(default_factory=lambda: int(os.getenv("VALIDATION_MAX_TITLE_LENGTH", "200")))
    max_description_length: int = field(default_factory=lambda: int(os.getenv("VALIDATION_MAX_DESCRIPTION_LENGTH", "1000")))
    max_category_length: int = field(default_factory=lambda: int(os.getenv("VALIDATION_MAX_CATEGORY_LENGTH", "50")))
    min_title_length: int = field(default_factory=lambda: int(os.getenv("VALIDATION_MIN_TITLE_LENGTH", "1")))
    allowed_priorities: List[str] = field(default_factory=lambda: os.getenv("VALIDATION_ALLOWED_PRIORITIES", "Baixa,Média,Alta").split(","))


@dataclass
class AppSettings:
    """Main application settings"""
    environment: Environment = field(default_factory=lambda: Environment(os.getenv("ENVIRONMENT", "development")))
    debug: bool = field(default_factory=lambda: os.getenv("DEBUG", "False").lower() == "true")
    version: str = "1.0.0"
    app_name: str = "Task Manager"
    
    # Configuration sections
    database: DatabaseConfig = field(default_factory=DatabaseConfig)
    logging: LoggingConfig = field(default_factory=LoggingConfig)
    backup: BackupConfig = field(default_factory=BackupConfig)
    export: ExportConfig = field(default_factory=ExportConfig)
    security: SecurityConfig = field(default_factory=SecurityConfig)
    api: APIConfig = field(default_factory=APIConfig)
    validation: ValidationConfig = field(default_factory=ValidationConfig)
    
    @property
    def is_development(self) -> bool:
        """Check if in development environment"""
        return self.environment == Environment.DEVELOPMENT
    
    @property
    def is_testing(self) -> bool:
        """Check if in testing environment"""
        return self.environment == Environment.TESTING
    
    @property
    def is_production(self) -> bool:
        """Check if in production environment"""
        return self.environment == Environment.PRODUCTION
    
    def get_data_directory(self) -> Path:
        """Get data directory based on environment"""
        if self.is_testing:
            return Path("test_data")
        elif self.is_production:
            return Path("/var/lib/taskmanager")
        else:
            return Path("data")
    
    def get_log_file_path(self) -> Optional[Path]:
        """Get log file path if logging to file is enabled"""
        if not self.logging.file_path:
            return None
        
        log_path = Path(self.logging.file_path)
        if not log_path.is_absolute():
            data_dir = self.get_data_directory()
            log_path = data_dir / "logs" / log_path
        
        return log_path
    
    def get_backup_directory(self) -> Path:
        """Get backup directory path"""
        backup_path = Path(self.backup.directory)
        if not backup_path.is_absolute():
            data_dir = self.get_data_directory()
            backup_path = data_dir / backup_path
        
        return backup_path
    
    def get_export_directory(self) -> Path:
        """Get export directory path"""
        export_path = Path(self.export.default_directory)
        if not export_path.is_absolute():
            data_dir = self.get_data_directory()
            export_path = data_dir / export_path
        
        return export_path


def load_settings() -> AppSettings:
    """Load application settings from environment variables"""
    return AppSettings()


def load_dotenv_if_exists() -> None:
    """Load .env file if it exists"""
    try:
        from dotenv import load_dotenv
        env_file = Path(".env")
        if env_file.exists():
            load_dotenv(env_file)
    except ImportError:
        # python-dotenv not installed, skip
        pass


# Global settings instance
_settings: Optional[AppSettings] = None


def get_settings() -> AppSettings:
    """Get application settings (singleton)"""
    global _settings
    if _settings is None:
        load_dotenv_if_exists()
        _settings = load_settings()
    return _settings


def reset_settings() -> None:
    """Reset settings (for testing)"""
    global _settings
    _settings = None