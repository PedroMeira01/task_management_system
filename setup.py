#!/usr/bin/env python3
"""
Setup script for Task Management System
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README for long description
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text(encoding="utf-8") if readme_file.exists() else ""

setup(
    name="Task-management-system",
    version="1.0.0",
    description="A professional Task management system with clean architecture",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Task Management Team",
    author_email="dev@taskmanagement.com",
    url="https://github.com/yourorg/Task-management-system",
    
    # Package configuration
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    
    # Python version requirement
    python_requires=">=3.8",
    
    # Dependencies
    install_requires=[
        "colorama>=0.4.4",
    ],
    
    # Optional dependencies for development
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "black>=22.0.0",
            "flake8>=5.0.0",
            "mypy>=1.0.0",
        ],
        "test": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
        ],
    },
    
    # Entry points for CLI
    entry_points={
        "console_scripts": [
            "task-manager=main:main",
            "tm=main:main",  # Short alias
        ],
    },
    
    # Classifiers
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Office/Business :: Scheduling",
        "Topic :: Utilities",
    ],
    
    # Include additional files
    include_package_data=True,
    zip_safe=False,
    
    # Keywords
    keywords="Task management, productivity, cli, terminal, organization",
    
    # Project URLs
    project_urls={
        "Bug Reports": "https://github.com/yourorg/Task-management-system/issues",
        "Source": "https://github.com/yourorg/Task-management-system",
        "Documentation": "https://github.com/yourorg/Task-management-system/blob/main/DEVELOPER_GUIDE.md",
    },
)