import fcntl
import sys
from contextlib import contextmanager

from scene_props import STUDIO

LOCK = STUDIO / "build" / "machine.lock"


@contextmanager
def whole_machine():
    """Wait until no 3D shot, render or verification runs, then keep the others waiting."""
    with LOCK.open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            sys.stderr.write("Waiting for the 3D or video job that is running\n")
            fcntl.flock(lock, fcntl.LOCK_EX)
        yield
