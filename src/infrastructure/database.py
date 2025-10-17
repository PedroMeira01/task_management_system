from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from typing import Optional

# Import Base and all entities from the models module
# This ensures all entities are registered with Base.metadata for migrations
from infrastructure.models import Base, TaskEntity


class DatabaseConfig:
    """Database configuration and session management"""
    
    def __init__(self, database_url: str = "sqlite:///./tasks.db"):
        self.database_url = database_url
        self.engine = create_engine(
            database_url,
            echo=False,  # Set to True for SQL debugging
            connect_args={"check_same_thread": False} if "sqlite" in database_url else {}
        )
        self.SessionLocal = sessionmaker(bind=self.engine)
        self.create_tables()
    
    def create_tables(self) -> None:
        """Create all tables in the database"""
        Base.metadata.create_all(bind=self.engine)
    
    def get_session(self) -> Session:
        """Get a database session"""
        return self.SessionLocal()
    
    def drop_all_tables(self) -> None:
        """Drop all tables (useful for testing)"""
        Base.metadata.drop_all(bind=self.engine)


# Global database instance
_db_config: Optional[DatabaseConfig] = None


def get_database() -> DatabaseConfig:
    """Get the global database configuration instance"""
    global _db_config
    if _db_config is None:
        _db_config = DatabaseConfig()
    return _db_config


def init_database(database_url: str = "sqlite:///./tasks.db") -> DatabaseConfig:
    """Initialize the database with a specific URL"""
    global _db_config
    _db_config = DatabaseConfig(database_url)
    return _db_config


def get_session() -> Session:
    """Get a database session from the global database instance"""
    return get_database().get_session()