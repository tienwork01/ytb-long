import os
import sys
import tempfile
from pathlib import Path

from file_lock import held

# One lock for the whole machine, so worktrees side by side do not render at the same time.
LOCK = Path(os.environ.get("OCEAN_GIANTS_MACHINE_LOCK") or Path(tempfile.gettempdir()) / "ocean-giants-machine.lock")


def say_waiting():
    sys.stderr.write("Waiting for the 3D or video job that is running\n")


def whole_machine():
    """Wait until no 3D shot, render or verification runs, then keep the others waiting."""
    return held(LOCK, when_waiting=say_waiting)


def beside_other_shots():
    """Run next to other 3D shots, but never next to a render or verification."""
    return held(LOCK, shared=True, when_waiting=say_waiting)
