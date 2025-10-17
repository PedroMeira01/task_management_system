"""
Base configuration for all database entities
"""
from sqlalchemy.ext.declarative import declarative_base

# Base class que todas as entidades herdarão
Base = declarative_base()