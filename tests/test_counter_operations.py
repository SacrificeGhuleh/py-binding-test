import pytest
import sys
import os

# Add build directory to path to find the compiled module
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'build'))

import counter_lib


@pytest.fixture(autouse=True)
def reset_counter():
    """Reset the counter before each test to ensure clean state."""
    counter = counter_lib.get_counter()
    counter.reset()
    yield
    counter.reset()


def test_decrement_counter():
    """Test that decrementing the singleton counter works correctly."""
    counter = counter_lib.get_counter()
    
    # Start at 0 and decrement (goes negative)
    result = counter.decrement()
    assert result == -1
    assert counter.get_value() == -1
    
    # Decrement again
    result = counter.decrement()
    assert result == -2
    assert counter.get_value() == -2


def test_singleton_is_shared():
    """Test that the counter is truly a singleton - same instance everywhere."""
    counter1 = counter_lib.get_counter()
    counter2 = counter_lib.get_counter()
    
    # Both should reference the same singleton
    assert counter1.get_value() == 0
    assert counter2.get_value() == 0
    
    # Increment via counter1
    counter1.increment()
    
    # Should be visible via counter2
    assert counter1.get_value() == 1
    assert counter2.get_value() == 1
    
    # Increment via counter2
    counter2.increment()
    
    # Should be visible via counter1
    assert counter1.get_value() == 2
    assert counter2.get_value() == 2


def test_increment_and_decrement_combined():
    """Test combining increment and decrement operations."""
    counter = counter_lib.get_counter()
    
    # Increment 5 times
    for _ in range(5):
        counter.increment()
    assert counter.get_value() == 5
    
    # Decrement 3 times
    for _ in range(3):
        counter.decrement()
    assert counter.get_value() == 2
    
    # Reset and verify
    counter.reset()
    assert counter.get_value() == 0
