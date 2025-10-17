"""FastAPI application factory and configuration"""

import sys
import os
from contextlib import asynccontextmanager

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

try:
    from fastapi import FastAPI
    from fastapi.middleware.cors import CORSMiddleware
    from fastapi.middleware.trustedhost import TrustedHostMiddleware
    FASTAPI_AVAILABLE = True
except ImportError:
    FastAPI = None
    CORSMiddleware = None  
    TrustedHostMiddleware = None
    FASTAPI_AVAILABLE = False

from infrastructure.config import get_settings
from infrastructure.logging_config import setup_logging, LoggerMixin
from infrastructure.database import init_database


class FastAPIApp(LoggerMixin):
    """FastAPI application factory"""
    
    def __init__(self):
        self.settings = get_settings()
        self.app = None
        
    def create_app(self) -> FastAPI:
        """Create and configure FastAPI application"""
        if not FASTAPI_AVAILABLE:
            raise ImportError("FastAPI is not installed. Please install it with: pip install fastapi uvicorn[standard]")
        
        # Setup logging
        setup_logging()
        self.logger.info("Starting FastAPI application initialization")
        
        # Lifespan events
        @asynccontextmanager
        async def lifespan(app: FastAPI):
            # Startup
            self.logger.info("Application startup")
            try:
                # Initialize database
                init_database()
                self.logger.info("Database initialized successfully")
            except Exception as e:
                self.logger.error(f"Failed to initialize database: {e}")
                raise
            
            yield
            
            # Shutdown
            self.logger.info("Application shutdown")
        
        # Create FastAPI app
        self.app = FastAPI(
            title="Task Management API",
            description="A comprehensive task management system built with Clean Architecture",
            version="1.0.0",
            docs_url="/docs" if self.settings.api.enable_docs else None,
            redoc_url="/redoc" if self.settings.api.enable_docs else None,
            lifespan=lifespan
        )
        
        # Setup middleware
        self._setup_middleware()
        
        # Setup routers
        self._setup_routers()
        
        # Setup exception handlers
        self._setup_exception_handlers()
        
        self.logger.info("FastAPI application initialized successfully")
        return self.app
    
    def _setup_middleware(self):
        """Setup FastAPI middleware"""
        if not self.app:
            return
            
        # CORS middleware
        if self.settings.api.enable_cors:
            self.app.add_middleware(
                CORSMiddleware,
                allow_origins=self.settings.api.cors_origins,
                allow_credentials=True,
                allow_methods=["*"],
                allow_headers=["*"],
            )
            self.logger.info("CORS middleware enabled")
        
        # Trusted host middleware
        if self.settings.api.trusted_hosts:
            self.app.add_middleware(
                TrustedHostMiddleware,
                allowed_hosts=self.settings.api.trusted_hosts
            )
            self.logger.info("Trusted host middleware enabled")
    
    def _setup_routers(self):
        """Setup API routers"""
        if not self.app:
            return
            
        try:
            # Import simplified routers first
            from .routers.tasks_simple import get_task_router
            
            # Include routers
            task_router = get_task_router()
            
            if task_router:
                self.app.include_router(task_router)
                self.logger.info("Task router included")
                
        except ImportError as e:
            self.logger.warning(f"Could not import routers: {e}")
        
        # Root endpoint
        @self.app.get("/", tags=["root"])
        async def root():
            """Root endpoint"""
            return {
                "message": "Task Management API",
                "version": "1.0.0",
                "docs": "/docs" if self.settings.api.enable_docs else "disabled",
                "health": "/api/v1/system/health"
            }
    
    def _setup_exception_handlers(self):
        """Setup exception handlers"""
        if not self.app:
            return
            
        try:
            from .exception_handlers import setup_exception_handlers
            setup_exception_handlers(self.app)
            self.logger.info("Exception handlers setup completed")
        except ImportError as e:
            self.logger.warning(f"Could not setup exception handlers: {e}")


def create_app() -> FastAPI:
    """Factory function to create FastAPI app"""
    app_factory = FastAPIApp()
    return app_factory.create_app()


def run_dev_server():
    """Run development server"""
    if not FASTAPI_AVAILABLE:
        print("FastAPI is not installed. Please install it with:")
        print("pip install fastapi uvicorn[standard]")
        return
    
    try:
        import uvicorn
        
        settings = get_settings()
        
        print(f"Starting development server on {settings.api.host}:{settings.api.port}")
        print(f"Documentation available at: http://{settings.api.host}:{settings.api.port}/docs")
        
        uvicorn.run(
            "src.presentation.api.app:create_app",
            factory=True,
            host=settings.api.host,
            port=settings.api.port,
            reload=settings.api.debug,
            log_level="info"
        )
    except ImportError:
        print("Uvicorn is not installed. Please install it with:")
        print("pip install uvicorn[standard]")
    except Exception as e:
        print(f"Error starting server: {e}")


if __name__ == "__main__":
    run_dev_server()