"""
Tests for BasePresenter
"""
import pytest
import sys
import os
from unittest.mock import Mock, patch
from datetime import datetime
from abc import ABC

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', 'src'))

from presentation.presenters.base_presenter import BasePresenter


class MockEntity:
    """Mock entity for testing"""
    def __init__(self, id, name):
        self.id = id
        self.name = name


class TestablePresenter(BasePresenter[MockEntity]):
    """Concrete implementation for testing abstract BasePresenter"""
    
    def to_dict(self, entity: MockEntity) -> dict:
        return {
            'id': entity.id,
            'name': entity.name
        }
    
    def from_dict(self, data: dict) -> MockEntity:
        return MockEntity(data['id'], data['name'])
    
    def _to_txt_format(self, entities):
        lines = ["Test Format", "=" * 20]
        for i, entity in enumerate(entities, 1):
            lines.append(f"{i}. {entity.name} (ID: {entity.id})")
        return "\n".join(lines)


class TestBasePresenter:
    """Test cases for BasePresenter"""

    def setup_method(self):
        """Set up test fixtures"""
        self.presenter = TestablePresenter()
        self.entities = [
            MockEntity("1", "Entity One"),
            MockEntity("2", "Entity Two"),
            MockEntity("3", "Entity Three")
        ]

    def test_abstract_nature(self):
        """Test that BasePresenter cannot be instantiated directly"""
        with pytest.raises(TypeError):
            BasePresenter()

    def test_to_dict_abstract_method(self):
        """Test that subclass implements to_dict"""
        entity = MockEntity("test-id", "Test Entity")
        result = self.presenter.to_dict(entity)
        
        assert result == {'id': 'test-id', 'name': 'Test Entity'}

    def test_from_dict_abstract_method(self):
        """Test that subclass implements from_dict"""
        data = {'id': 'dict-id', 'name': 'Dict Entity'}
        result = self.presenter.from_dict(data)
        
        assert result.id == 'dict-id'
        assert result.name == 'Dict Entity'

    @patch('presentation.presenters.base_presenter.datetime')
    def test_to_export_format_json(self, mock_datetime):
        """Test exporting to JSON format"""
        # Arrange
        mock_now = Mock()
        mock_now.isoformat.return_value = "2025-01-15T14:30:00"
        mock_datetime.now.return_value = mock_now
        
        # Act
        result = self.presenter.to_export_format(self.entities, 'json')
        
        # Assert
        assert 'exportacao' in result
        assert result['exportacao']['total_itens'] == 3
        assert result['exportacao']['data'] == "2025-01-15T14:30:00"
        assert 'items' in result
        assert len(result['items']) == 3
        assert result['items'][0] == {'id': '1', 'name': 'Entity One'}

    @patch('presentation.presenters.base_presenter.datetime')
    def test_to_export_format_json_case_insensitive(self, mock_datetime):
        """Test exporting to JSON format with different cases"""
        # Arrange
        mock_now = Mock()
        mock_now.isoformat.return_value = "2025-01-15T14:30:00"
        mock_datetime.now.return_value = mock_now
        
        # Act
        result_upper = self.presenter.to_export_format(self.entities, 'JSON')
        result_mixed = self.presenter.to_export_format(self.entities, 'Json')
        
        # Assert
        assert 'exportacao' in result_upper
        assert 'exportacao' in result_mixed
        assert result_upper['exportacao']['total_itens'] == 3
        assert result_mixed['exportacao']['total_itens'] == 3

    def test_to_export_format_json_empty_list(self):
        """Test exporting empty list to JSON"""
        # Act
        result = self.presenter.to_export_format([], 'json')
        
        # Assert
        assert result['exportacao']['total_itens'] == 0
        assert result['items'] == []

    def test_to_export_format_txt(self):
        """Test exporting to TXT format"""
        # Act
        result = self.presenter.to_export_format(self.entities, 'txt')
        
        # Assert
        assert isinstance(result, str)
        assert "Test Format" in result
        assert "1. Entity One (ID: 1)" in result
        assert "2. Entity Two (ID: 2)" in result
        assert "3. Entity Three (ID: 3)" in result

    def test_to_export_format_txt_case_insensitive(self):
        """Test exporting to TXT format with different cases"""
        # Act
        result_upper = self.presenter.to_export_format(self.entities, 'TXT')
        result_mixed = self.presenter.to_export_format(self.entities, 'Txt')
        
        # Assert
        assert isinstance(result_upper, str)
        assert isinstance(result_mixed, str)
        assert "Test Format" in result_upper
        assert "Test Format" in result_mixed

    def test_to_export_format_txt_empty_list(self):
        """Test exporting empty list to TXT"""
        # Act
        result = self.presenter.to_export_format([], 'txt')
        
        # Assert
        assert isinstance(result, str)
        assert "Test Format" in result

    def test_to_export_format_unsupported(self):
        """Test exporting to unsupported format raises error"""
        # Act & Assert
        with pytest.raises(ValueError) as exc_info:
            self.presenter.to_export_format(self.entities, 'xml')
        
        assert "Unsupported export format: xml" in str(exc_info.value)

    def test_to_export_format_unsupported_case_insensitive(self):
        """Test unsupported format error with different cases"""
        # Act & Assert
        with pytest.raises(ValueError) as exc_info:
            self.presenter.to_export_format(self.entities, 'XML')
        
        assert "Unsupported export format: XML" in str(exc_info.value)

    @patch('presentation.presenters.base_presenter.datetime')
    def test_to_metadata(self, mock_datetime):
        """Test generating metadata"""
        # Arrange
        mock_now = Mock()
        mock_now.isoformat.return_value = "2025-01-15T14:30:00"
        mock_datetime.now.return_value = mock_now
        
        # Act
        result = self.presenter.to_metadata(self.entities)
        
        # Assert
        assert result['total_itens'] == 3
        assert result['data_geracao'] == "2025-01-15T14:30:00"
        assert result['versao'] == '1.0'

    def test_to_metadata_empty_list(self):
        """Test generating metadata for empty list"""
        # Act
        result = self.presenter.to_metadata([])
        
        # Assert
        assert result['total_itens'] == 0
        assert 'data_geracao' in result
        assert result['versao'] == '1.0'

    def test_to_metadata_single_entity(self):
        """Test generating metadata for single entity"""
        # Act
        result = self.presenter.to_metadata([self.entities[0]])
        
        # Assert
        assert result['total_itens'] == 1
        assert 'data_geracao' in result
        assert result['versao'] == '1.0'

    def test_generic_type_annotation(self):
        """Test that presenter maintains type information"""
        # This is more of a static typing test, but we can verify runtime behavior
        assert hasattr(self.presenter, '__orig_bases__')
        
    def test_to_dict_called_by_export_json(self):
        """Test that to_dict is called for each entity during JSON export"""
        # Create a spy presenter to track calls
        class SpyPresenter(TestablePresenter):
            def __init__(self):
                super().__init__()
                self.to_dict_calls = []
            
            def to_dict(self, entity):
                self.to_dict_calls.append(entity)
                return super().to_dict(entity)
        
        spy = SpyPresenter()
        
        # Act
        spy.to_export_format(self.entities[:2], 'json')
        
        # Assert
        assert len(spy.to_dict_calls) == 2
        assert spy.to_dict_calls[0] == self.entities[0]
        assert spy.to_dict_calls[1] == self.entities[1]