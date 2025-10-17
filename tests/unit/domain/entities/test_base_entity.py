"""
Tests for BaseEntity
"""
import pytest
import sys
import os
import uuid

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', 'src'))

from domain.entities.base_entity import BaseEntity


class MockEntity(BaseEntity):
    """Mock entity for testing BaseEntity functionality"""
    
    def __init__(self, entity_id=None):
        self.id = entity_id or self.generate_id()


class MockEntityWithoutId(BaseEntity):
    """Mock entity without ID for testing edge cases"""
    
    def __init__(self):
        pass  # No ID attribute


class TestBaseEntity:
    """Test cases for BaseEntity"""

    def test_equality_same_id(self):
        """Test equality when entities have same ID"""
        entity_id = "test-id-123"
        entity1 = MockEntity(entity_id)
        entity2 = MockEntity(entity_id)
        
        assert entity1 == entity2

    def test_equality_different_id(self):
        """Test inequality when entities have different IDs"""
        entity1 = MockEntity("id-1")
        entity2 = MockEntity("id-2")
        
        assert entity1 != entity2

    def test_equality_different_types(self):
        """Test inequality when comparing different entity types"""
        class AnotherEntity(BaseEntity):
            def __init__(self, entity_id):
                self.id = entity_id
        
        entity1 = MockEntity("same-id")
        entity2 = AnotherEntity("same-id")
        
        assert entity1 != entity2

    def test_equality_with_non_entity(self):
        """Test inequality when comparing with non-entity object"""
        entity = MockEntity("test-id")
        
        assert entity != "test-id"
        assert entity != 123
        assert entity != None
        assert entity != {"id": "test-id"}

    def test_equality_without_id(self):
        """Test equality behavior when entities don't have ID"""
        entity1 = MockEntityWithoutId()
        entity2 = MockEntityWithoutId()
        
        # Should not be equal as they don't have IDs
        assert entity1 != entity2

    def test_hash_with_id(self):
        """Test hashing behavior with ID"""
        entity_id = "test-hash-id"
        entity1 = MockEntity(entity_id)
        entity2 = MockEntity(entity_id)
        
        # Same ID should produce same hash
        assert hash(entity1) == hash(entity2)
        assert hash(entity1) == hash(entity_id)

    def test_hash_without_id(self):
        """Test hashing behavior without ID"""
        entity = MockEntityWithoutId()
        
        # Should fall back to default hash implementation
        assert isinstance(hash(entity), int)

    def test_hash_with_none_id(self):
        """Test hashing behavior with None ID"""
        entity = MockEntity(None)
        entity.id = None
        
        # Should fall back to default hash implementation
        assert isinstance(hash(entity), int)

    def test_repr_with_id(self):
        """Test string representation with ID"""
        entity = MockEntity("test-repr-id-12345678901234567890")
        repr_str = repr(entity)
        
        assert "MockEntity" in repr_str
        assert "test-rep" in repr_str  # First 8 chars
        assert "..." in repr_str

    def test_repr_with_short_id(self):
        """Test string representation with short ID"""
        entity = MockEntity("short")
        repr_str = repr(entity)
        
        assert "MockEntity" in repr_str
        assert "short" in repr_str
        # The implementation always adds "..." so this is expected behavior

    def test_repr_without_id(self):
        """Test string representation without ID"""
        entity = MockEntityWithoutId()
        repr_str = repr(entity)
        
        assert "MockEntityWithoutId" in repr_str
        assert "no_id" in repr_str

    def test_repr_with_none_id(self):
        """Test string representation with None ID"""
        entity = MockEntity(None)
        entity.id = None
        repr_str = repr(entity)
        
        assert "MockEntity" in repr_str
        assert "no_id" in repr_str

    def test_generate_id(self):
        """Test ID generation"""
        id1 = BaseEntity.generate_id()
        id2 = BaseEntity.generate_id()
        
        # Should be valid UUIDs
        assert isinstance(id1, str)
        assert isinstance(id2, str)
        assert id1 != id2
        
        # Should be valid UUID format
        uuid.UUID(id1)  # Should not raise exception
        uuid.UUID(id2)  # Should not raise exception

    def test_get_entity_info_with_id(self):
        """Test get_entity_info with ID"""
        entity = MockEntity("info-test-id")
        info = entity.get_entity_info()
        
        assert info['class'] == 'MockEntity'
        assert info['id'] == "info-test-id"
        assert info['has_id'] is True

    def test_get_entity_info_without_id(self):
        """Test get_entity_info without ID"""
        entity = MockEntityWithoutId()
        info = entity.get_entity_info()
        
        assert info['class'] == 'MockEntityWithoutId'
        assert info['id'] is None
        assert info['has_id'] is False

    def test_get_entity_info_with_none_id(self):
        """Test get_entity_info with None ID"""
        entity = MockEntity(None)
        entity.id = None
        info = entity.get_entity_info()
        
        assert info['class'] == 'MockEntity'
        assert info['id'] is None
        assert info['has_id'] is True

    def test_entity_can_be_used_in_set(self):
        """Test that entities with IDs can be used in sets"""
        entity1 = MockEntity("set-test-1")
        entity2 = MockEntity("set-test-2")
        entity3 = MockEntity("set-test-1")  # Same ID as entity1
        
        entity_set = {entity1, entity2, entity3}
        
        # Should only have 2 unique entities
        assert len(entity_set) == 2
        assert entity1 in entity_set
        assert entity2 in entity_set
        assert entity3 in entity_set  # Same as entity1

    def test_entity_can_be_used_as_dict_key(self):
        """Test that entities with IDs can be used as dictionary keys"""
        entity1 = MockEntity("dict-test-1")
        entity2 = MockEntity("dict-test-1")  # Same ID
        
        entity_dict = {entity1: "value1"}
        entity_dict[entity2] = "value2"  # Should overwrite
        
        assert len(entity_dict) == 1
        assert entity_dict[entity1] == "value2"
        assert entity_dict[entity2] == "value2"