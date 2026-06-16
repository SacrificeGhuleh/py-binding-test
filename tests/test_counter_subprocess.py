import subprocess
import sys
from pathlib import Path

# Get the path to the scripts directory
SCRIPTS_DIR = Path(__file__).parent / 'scripts'


def run_in_subprocess(script_path: Path) -> subprocess.CompletedProcess:
    """Run a Python script file in a subprocess."""
    return subprocess.run(
        [sys.executable, script_path],
        capture_output=True,
        text=True
    )


def test_fresh_counter_in_subprocess():
    """Test that counter starts fresh in a new subprocess."""
    # First subprocess: increment counter to 5
    result1 = run_in_subprocess(SCRIPTS_DIR / 'increment_to_five.py')
    assert result1.returncode == 0, f"First subprocess failed: {result1.stderr}"
    
    # Second subprocess: counter should start fresh at 0 (not 5!)
    result2 = run_in_subprocess(SCRIPTS_DIR / 'verify_fresh_counter.py')
    assert result2.returncode == 0, f"Second subprocess failed: {result2.stderr}"


def test_subprocess_increment_and_verify():
    """Test counter operations in isolated subprocess."""
    result = run_in_subprocess(SCRIPTS_DIR / 'increment_and_verify.py')
    assert result.returncode == 0, f"Subprocess failed: {result.stderr}"
    assert "final value: 7" in result.stdout
