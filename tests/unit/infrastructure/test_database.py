"""
Tests for Database configuration
"""
import pytest
import sys
import os
from unittest.mock import Mock, patch, MagicMock
from sqlalchemy.orm import Session

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', 'src'))

from infrastructure.database import DatabaseConfig, get_database, init_database, get_session


class TestDatabaseConfig:
    """Test cases for DatabaseConfig"""

    def test_init_with_default_url(self):
        """Test DatabaseConfig initialization with default URL"""
        # Act
        db = DatabaseConfig()
        
        # Assert
        assert db.database_url == "sqlite:///:memory:"
        assert db.engine is not None
        assert db.SessionLocal is not None

    def test_init_with_custom_url(self):
        """Test DatabaseConfig initialization with custom URL"""
        # Arrange
        custom_url = "sqlite:///test.db"
        
        # Act
        db = DatabaseConfig(custom_url)
        
        # Assert
        assert db.database_url == custom_url
        assert db.engine is not None

    @patch('infrastructure.database.create_engine')
    def test_init_calls_create_engine(self, mock_create_engine):
        """Test that initialization calls create_engine with correct parameters"""
        # Arrange
        mock_engine = Mock()
        mock_create_engine.return_value = mock_engine
        
        # Act
        db = DatabaseConfig("sqlite:///test.db")
        
        # Assert
        mock_create_engine.assert_called_once()
        call_args = mock_create_engine.call_args
        assert call_args[0][0] == "sqlite:///test.db"
        assert call_args[1]["echo"] is False
        assert "connect_args" in call_args[1]

    @patch('infrastructure.database.create_engine')
    def test_init_with_non_sqlite_url(self, mock_create_engine):
        """Test initialization with non-SQLite URL"""
        # Arrange
        mock_engine = Mock()
        mock_create_engine.return_value = mock_engine
        
        # Act
        db = DatabaseConfig("postgresql://user:pass@localhost/db")
        
        # Assert
        mock_create_engine.assert_called_once()
        call_args = mock_create_engine.call_args
        # Should not have check_same_thread for non-SQLite
        assert "check_same_thread" not in str(call_args)

    @patch('infrastructure.database.sessionmaker')
    @patch('infrastructure.database.create_engine')
    def test_sessionmaker_called_with_engine(self, mock_create_engine, mock_sessionmaker):
        """Test that sessionmaker is called with the engine"""
        # Arrange
        mock_engine = Mock()
        mock_create_engine.return_value = mock_engine
        mock_session_factory = Mock()
        mock_sessionmaker.return_value = mock_session_factory
        
        # Act
        db = DatabaseConfig()
        
        # Assert
        mock_sessionmaker.assert_called_once_with(bind=mock_engine)
        assert db.SessionLocal == mock_session_factory

    @patch('infrastructure.database.Base')
    def test_create_tables_called(self, mock_base):
        """Test that create_tables is called during initialization"""
        # Arrange
        mock_metadata = Mock()
        mock_base.metadata = mock_metadata
        
        # Act
        with patch('infrastructure.database.create_engine'):
            db = DatabaseConfig()
        
        # Assert
        mock_metadata.create_all.assert_called_once()

    def test_get_session_returns_session(self):
        """Test that get_session returns a session instance"""
        # Arrange
        db = DatabaseConfig()
        
        # Act
        session = db.get_session()
        
        # Assert
        assert isinstance(session, Session)

    @patch('infrastructure.database.Base')
    def test_drop_all_tables(self, mock_base):
        """Test drop_all_tables method"""
        # Arrange
        mock_metadata = Mock()
        mock_base.metadata = mock_metadata
        db = DatabaseConfig()
        
        # Act
        db.drop_all_tables()
        
        # Assert
        mock_metadata.drop_all.assert_called_once_with(bind=db.engine)


class TestGlobalDatabaseFunctions:
    """Test cases for global database functions"""

    def setup_method(self):
        """Reset global database state before each test"""
        import infrastructure.database
        infrastructure.database._db_config = None

    def test_get_database_creates_instance(self):
        """Test that get_database creates a global instance"""
        # Act
        db1 = get_database()
        db2 = get_database()
        
        # Assert
        assert db1 is db2  # Same instance returned
        assert isinstance(db1, DatabaseConfig)

    def test_init_database_sets_global(self):
        """Test that init_database sets the global instance"""
        # Act
        db = init_database("sqlite:///custom.db")
        global_db = get_database()
        
        # Assert
        assert db is global_db
        assert db.database_url == "sqlite:///custom.db"

    def test_init_database_replaces_existing(self):
        """Test that init_database replaces existing global instance"""
        # Arrange
        old_db = get_database()  # Create first instance
        
        # Act
        new_db = init_database("sqlite:///new.db")
        current_db = get_database()
        
        # Assert
        assert new_db is current_db
        assert old_db is not current_db
        assert new_db.database_url == "sqlite:///new.db"

    def test_get_session_uses_global_database(self):
        """Test that get_session uses the global database instance"""
        # Arrange
        db = init_database()
        
        # Act
        session1 = get_session()
        session2 = db.get_session()
        
        # Assert
        # Both should be Session instances (different instances but same type)
        assert isinstance(session1, Session)
        assert isinstance(session2, Session)
        assert type(session1) == type(session2)