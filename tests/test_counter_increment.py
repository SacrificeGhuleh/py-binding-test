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
    # Optionally reset after test too
    counter.reset()


def test_increment_counter():
    """Test that incrementing the singleton counter works correctly."""
    counter = counter_lib.get_counter()
    
    # Initial value should be 0 after reset
    assert counter.get_value() == 0
    
    # Increment and check
    result = counter.increment()
    assert result == 1
    assert counter.get_value() == 1
    
    # Increment again
    result = counter.increment()
    assert result == 2
    assert counter.get_value() == 2
    
    # Increment multiple times
    for i in range(3, 6):
        result = counter.increment()
        assert result == i
    
    assert counter.get_value() == 5
