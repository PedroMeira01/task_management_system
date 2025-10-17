import punq

from domain.contracts.task_repository_interface import TaskRepositoryInterface
from infrastructure.repositories.task_repository import TaskRepository
from infrastructure.database import init_database


class ServiceContainer:
    """Lightweight service container for presentation services only
    
    Note: Business logic now uses Use Cases instead of Services
    """
    
    def __init__(self, database_url: str = "sqlite:///:memory:"):
        self.database_url = database_url
        self.container = punq.Container()
        self._initialize_database()
        self._configure_services()
    
    def _initialize_database(self) -> None:
        """Initialize the database"""
        init_database(self.database_url)
    
    def _configure_services(self) -> None:
        """Configure remaining services - only repository for database access"""
        # Register repository for backward compatibility with presentation services
        self.container.register(TaskRepository, scope=punq.Scope.singleton)
        self.container.register(TaskRepositoryInterface, TaskRepository, scope=punq.Scope.singleton)
    
    def get_repository(self) -> TaskRepositoryInterface:
        """Get the repository (for backward compatibility)"""
        return self.container.resolve(TaskRepositoryInterface)
    
    def get_display_service(self):
        """Get the display service for UI"""
        from presentation.display_service import DisplayService
        return DisplayService()
    
    def get_input_service(self):
        """Get the input service for UI"""
        from presentation.input_service import InputService
        return InputService(self.get_display_service())


# Factory function for easy container creation
def create_container(database_url: str = "sqlite:///:memory:") -> ServiceContainer:
    """Create and configure the service container"""
    return ServiceContainer(database_url)