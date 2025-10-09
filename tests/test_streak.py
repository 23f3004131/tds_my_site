import pytest
from streak import longest_positive_streak

def test_empty_list():
    """Test that an empty list returns a streak of 0."""
    assert longest_positive_streak([]) == 0

def test_multiple_streaks():
    """Test a list with multiple streaks, ensuring the longest is returned."""
    assert longest_positive_streak([1, 2, -1, 4, 5, 6, 0, 8]) == 3

def test_with_zeros():
    """Test that zeros correctly break a streak."""
    assert longest_positive_streak([1, 0, 2, 3, 0, 4, 5, 6, 7]) == 4

def test_with_negatives():
    """Test that negative numbers correctly break a streak."""
    assert longest_positive_streak([3, 4, -5, 1, 2, -3]) == 2

def test_all_positive():
    """Test a list composed entirely of positive numbers."""
    assert longest_positive_streak([1, 2, 3, 4, 5]) == 5

def test_single_element_streaks():
    """Test streaks of single elements."""
    assert longest_positive_streak([1, -1, 2, -2, 3, -3]) == 1

def test_no_positive_numbers():
    """Test a list with no positive numbers."""
    assert longest_positive_streak([-1, -2, -3, 0]) == 0

def test_provided_example():
    """Test the example from the problem description."""
    assert longest_positive_streak([2, 3, -1, 5, 6, 7, 0, 4]) == 3

def test_all_same_positive_number():
    """Test a streak of identical positive numbers."""
    assert longest_positive_streak([1, 1, 1]) == 3