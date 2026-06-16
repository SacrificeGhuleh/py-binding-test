"""Test script: Verify counter starts fresh at 0."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent / 'build'))
import counter_lib

counter = counter_lib.get_counter()

# This proves the library was completely reloaded - singleton starts at 0
assert counter.get_value() == 0, f"Expected fresh counter at 0, got {counter.get_value()}"
print("Second subprocess: counter is", counter.get_value())
