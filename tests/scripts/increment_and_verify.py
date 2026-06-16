"""Test script: Increment and decrement operations."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent / 'build'))
import counter_lib

counter = counter_lib.get_counter()

# Verify fresh start
assert counter.get_value() == 0

# Increment 10 times
for i in range(10):
    val = counter.increment()
    assert val == i + 1

# Decrement 3 times
for i in range(3):
    counter.decrement()

assert counter.get_value() == 7

print("All operations passed, final value:", counter.get_value())
