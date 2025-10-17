#!/usr/bin/env python3
"""
API Server launcher for Task Management System

This script provides different ways to run the FastAPI server:
- Development mode with hot reload
- Production mode
- Custom configuration

Usage:
    python api_server.py                    # Development mode
    python api_server.py --prod             # Production mode  
    python api_server.py --host 0.0.0.0     # Custom host
    python api_server.py --port 8080        # Custom port
"""

import sys
import os
import argparse
from pathlib import Path

# Add src to path for imports
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root / "src"))

def check_dependencies():
    """Check if required dependencies are installed"""
    missing_deps = []
    
    try:
        import fastapi
    except ImportError:
        missing_deps.append("fastapi")
    
    try:
        import uvicorn
    except ImportError:
        missing_deps.append("uvicorn[standard]")
    
    try:
        import pydantic
    except ImportError:
        missing_deps.append("pydantic")
    
    if missing_deps:
        print("❌ Missing dependencies:")
        for dep in missing_deps:
            print(f"   - {dep}")
        print("\n💡 Install them with:")
        print(f"   pip install {' '.join(missing_deps)}")
        return False
    
    return True


def run_server(host: str = None, port: int = None, reload: bool = True, workers: int = 1):
    """Run the FastAPI server"""
    
    if not check_dependencies():
        return
    
    try:
        # Import after dependency check
        import uvicorn
        import sys
        import os
        
        # Add src to path
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))
        from infrastructure.config import get_settings
        
        # Get settings
        settings = get_settings()
        
        # Use provided values or fallback to settings
        host = host or settings.api.host
        port = port or settings.api.port
        
        print("🚀 Starting Task Management API Server")
        print(f"   Host: {host}")
        print(f"   Port: {port}")
        print(f"   Mode: {'Development' if reload else 'Production'}")
        
        if reload:
            print(f"   Docs: http://{host}:{port}/docs")
            print(f"   Health: http://{host}:{port}/api/v1/system/health")
        
        print("\n📊 Available endpoints:")
        print("   GET  /                           - API info")
        print("   GET  /docs                       - Interactive documentation")
        print("   GET  /api/v1/system/health       - Health check")
        print("   GET  /api/v1/system/statistics   - System statistics")
        print("   GET  /api/v1/tasks               - List tasks")
        print("   POST /api/v1/tasks               - Create task")
        print("   GET  /api/v1/tasks/{id}          - Get task by ID")
        print("   PUT  /api/v1/tasks/{id}          - Update task")
        print("   DELETE /api/v1/tasks/{id}        - Delete task")
        
        print(f"\n🎯 Starting server...")
        
        # Configure uvicorn
        config = {
            "app": "presentation.api.app:create_app",
            "factory": True,
            "host": host,
            "port": port,
            "log_level": "info",
        }
        
        if reload:
            config.update({
                "reload": True,
                "reload_dirs": [str(project_root / "src")],
            })
        else:
            config.update({
                "workers": workers,
            })
        
        uvicorn.run(**config)
        
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        return 1
    
    return 0


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Task Management API Server",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__
    )
    
    parser.add_argument(
        "--host",
        default=None,
        help="Host to bind to (default: from config)"
    )
    
    parser.add_argument(
        "--port",
        type=int,
        default=None,
        help="Port to bind to (default: from config)"
    )
    
    parser.add_argument(
        "--prod",
        action="store_true",
        help="Run in production mode (no reload)"
    )
    
    parser.add_argument(
        "--workers",
        type=int,
        default=1,
        help="Number of worker processes (production mode only)"
    )
    
    parser.add_argument(
        "--check-deps",
        action="store_true",
        help="Check dependencies and exit"
    )
    
    args = parser.parse_args()
    
    if args.check_deps:
        if check_dependencies():
            print("✅ All dependencies are installed")
            return 0
        else:
            return 1
    
    # Run server
    return run_server(
        host=args.host,
        port=args.port,
        reload=not args.prod,
        workers=args.workers
    )


if __name__ == "__main__":
    sys.exit(main())