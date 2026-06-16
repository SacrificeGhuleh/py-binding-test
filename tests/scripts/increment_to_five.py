"""Test script: Increment counter to 5 and verify."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent / 'build'))
import counter_lib

counter = counter_lib.get_counter()
assert counter.get_value() == 0, f"Expected 0, got {counter.get_value()}"

for _ in range(5):
    counter.increment()

assert counter.get_value() == 5, f"Expected 5, got {counter.get_value()}"
print("First subprocess: counter is", counter.get_value())
