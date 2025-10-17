"""
Tests for Priority and Status enums
"""
import pytest
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', 'src'))

from domain.enums.priority import Priority
from domain.enums.status import Status


class TestPriority:
    """Test cases for Priority enum"""

    def test_priority_values(self):
        """Test that all priority values are correct"""
        assert Priority.LOW.value == "Low"
        assert Priority.MEDIUM.value == "Medium"
        assert Priority.HIGH.value == "High"

    def test_from_string_exact_case(self):
        """Test from_string with exact case match"""
        assert Priority.from_string("Low") == Priority.LOW
        assert Priority.from_string("Medium") == Priority.MEDIUM
        assert Priority.from_string("High") == Priority.HIGH

    def test_from_string_case_insensitive(self):
        """Test from_string with case insensitive matching"""
        assert Priority.from_string("low") == Priority.LOW
        assert Priority.from_string("MEDIUM") == Priority.MEDIUM
        assert Priority.from_string("high") == Priority.HIGH
        assert Priority.from_string("MeDiUm") == Priority.MEDIUM

    def test_from_string_invalid_value(self):
        """Test from_string with invalid value"""
        with pytest.raises(ValueError) as exc_info:
            Priority.from_string("invalid")
        
        assert "Invalid priority: invalid" in str(exc_info.value)

    def test_from_string_empty_value(self):
        """Test from_string with empty value"""
        with pytest.raises(ValueError) as exc_info:
            Priority.from_string("")
        
        assert "Invalid priority:" in str(exc_info.value)

    def test_priority_enum_membership(self):
        """Test that all priorities are members of the enum"""
        all_priorities = list(Priority)
        assert Priority.LOW in all_priorities
        assert Priority.MEDIUM in all_priorities
        assert Priority.HIGH in all_priorities
        assert len(all_priorities) == 3

    def test_priority_comparison(self):
        """Test priority comparisons"""
        # Test equality
        assert Priority.LOW == Priority.LOW
        assert Priority.MEDIUM == Priority.MEDIUM
        assert Priority.HIGH == Priority.HIGH
        
        # Test inequality
        assert Priority.LOW != Priority.HIGH
        assert Priority.MEDIUM != Priority.LOW

    def test_priority_string_representation(self):
        """Test string representation of priorities"""
        assert str(Priority.LOW) == "Priority.LOW"
        assert str(Priority.MEDIUM) == "Priority.MEDIUM"
        assert str(Priority.HIGH) == "Priority.HIGH"


class TestStatus:
    """Test cases for Status enum"""

    def test_status_values(self):
        """Test that all status values are correct"""
        assert Status.PENDING.value == "Pending"
        assert Status.IN_PROGRESS.value == "In Progress"
        assert Status.COMPLETED.value == "Completed"

    def test_is_completed(self):
        """Test is_completed method"""
        assert Status.COMPLETED.is_completed() is True
        assert Status.PENDING.is_completed() is False
        assert Status.IN_PROGRESS.is_completed() is False

    def test_is_in_progress(self):
        """Test is_in_progress method"""
        assert Status.IN_PROGRESS.is_in_progress() is True
        assert Status.PENDING.is_in_progress() is False
        assert Status.COMPLETED.is_in_progress() is False

    def test_is_pending(self):
        """Test is_pending method"""
        assert Status.PENDING.is_pending() is True
        assert Status.IN_PROGRESS.is_pending() is False
        assert Status.COMPLETED.is_pending() is False

    def test_is_active(self):
        """Test is_active method"""
        assert Status.PENDING.is_active() is True
        assert Status.IN_PROGRESS.is_active() is True
        assert Status.COMPLETED.is_active() is False

    def test_is_final(self):
        """Test is_final method"""
        assert Status.COMPLETED.is_final() is True
        assert Status.PENDING.is_final() is False
        assert Status.IN_PROGRESS.is_final() is False

    def test_from_string_exact_case(self):
        """Test from_string with exact case match"""
        assert Status.from_string("Pending") == Status.PENDING
        assert Status.from_string("In Progress") == Status.IN_PROGRESS
        assert Status.from_string("Completed") == Status.COMPLETED

    def test_from_string_case_insensitive(self):
        """Test from_string with case insensitive matching"""
        assert Status.from_string("pending") == Status.PENDING
        assert Status.from_string("IN PROGRESS") == Status.IN_PROGRESS
        assert Status.from_string("completed") == Status.COMPLETED
        assert Status.from_string("PeNdInG") == Status.PENDING

    def test_from_string_invalid_value(self):
        """Test from_string with invalid value"""
        with pytest.raises(ValueError) as exc_info:
            Status.from_string("invalid")
        
        assert "Invalid status: invalid" in str(exc_info.value)

    def test_from_string_empty_value(self):
        """Test from_string with empty value"""
        with pytest.raises(ValueError) as exc_info:
            Status.from_string("")
        
        assert "Invalid status:" in str(exc_info.value)

    def test_status_enum_membership(self):
        """Test that all statuses are members of the enum"""
        all_statuses = list(Status)
        assert Status.PENDING in all_statuses
        assert Status.IN_PROGRESS in all_statuses
        assert Status.COMPLETED in all_statuses
        assert len(all_statuses) == 3

    def test_status_comparison(self):
        """Test status comparisons"""
        # Test equality
        assert Status.PENDING == Status.PENDING
        assert Status.IN_PROGRESS == Status.IN_PROGRESS
        assert Status.COMPLETED == Status.COMPLETED
        
        # Test inequality
        assert Status.PENDING != Status.COMPLETED
        assert Status.IN_PROGRESS != Status.PENDING

    def test_status_string_representation(self):
        """Test string representation of statuses"""
        assert str(Status.PENDING) == "Status.PENDING"
        assert str(Status.IN_PROGRESS) == "Status.IN_PROGRESS"
        assert str(Status.COMPLETED) == "Status.COMPLETED"