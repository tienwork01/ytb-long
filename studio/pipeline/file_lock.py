import os
import time
from contextlib import contextmanager

POLL_SECONDS = 0.5

if os.name == "nt":
    import ctypes
    import msvcrt
    from ctypes import wintypes

    FAIL_IMMEDIATELY, EXCLUSIVE = 1, 2
    HELD_BY_ANOTHER = 33
    LOCKED_BYTE = 1 << 30

    class Overlapped(ctypes.Structure):
        _fields_ = [
            ("Internal", ctypes.c_void_p),
            ("InternalHigh", ctypes.c_void_p),
            ("Offset", wintypes.DWORD),
            ("OffsetHigh", wintypes.DWORD),
            ("hEvent", wintypes.HANDLE),
        ]

    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel32.LockFileEx.argtypes = [wintypes.HANDLE, wintypes.DWORD, wintypes.DWORD, wintypes.DWORD, wintypes.DWORD, ctypes.POINTER(Overlapped)]
    kernel32.UnlockFileEx.argtypes = [wintypes.HANDLE, wintypes.DWORD, wintypes.DWORD, wintypes.DWORD, ctypes.POINTER(Overlapped)]

    def try_lock(file, shared):
        flags = FAIL_IMMEDIATELY if shared else FAIL_IMMEDIATELY | EXCLUSIVE
        place = Overlapped(Offset=LOCKED_BYTE)
        if kernel32.LockFileEx(msvcrt.get_osfhandle(file.fileno()), flags, 0, 1, 0, ctypes.byref(place)):
            return True
        code = ctypes.get_last_error()
        if code != HELD_BY_ANOTHER:
            raise ctypes.WinError(code)
        return False

    def unlock(file):
        place = Overlapped(Offset=LOCKED_BYTE)
        if not kernel32.UnlockFileEx(msvcrt.get_osfhandle(file.fileno()), 0, 1, 0, ctypes.byref(place)):
            raise ctypes.WinError(ctypes.get_last_error())

else:
    import fcntl

    def try_lock(file, shared):
        try:
            fcntl.flock(file, (fcntl.LOCK_SH if shared else fcntl.LOCK_EX) | fcntl.LOCK_NB)
        except BlockingIOError:
            return False
        return True

    def unlock(file):
        fcntl.flock(file, fcntl.LOCK_UN)


@contextmanager
def held(path, shared=False, when_waiting=None):
    with path.open("a", encoding="utf-8") as file:
        if not try_lock(file, shared):
            if when_waiting:
                when_waiting()
            while not try_lock(file, shared):
                time.sleep(POLL_SECONDS)
        try:
            yield
        finally:
            unlock(file)


def is_held(path):
    with path.open("a", encoding="utf-8") as file:
        if not try_lock(file, shared=False):
            return True
        unlock(file)
        return False
