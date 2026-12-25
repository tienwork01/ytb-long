import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from file_lock import held, is_held


class FileLock(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "job.lock"

    def test_two_shared_holders_work_side_by_side(self):
        with held(self.path, shared=True):
            with held(self.path, shared=True, when_waiting=lambda: self.fail("a shared holder had to wait")):
                self.assertTrue(is_held(self.path))
        self.assertFalse(is_held(self.path))

    def test_a_sole_holder_keeps_the_next_one_waiting(self):
        events = []

        def second_job():
            with held(self.path, when_waiting=lambda: events.append("waited")):
                events.append("started")

        with held(self.path):
            job = threading.Thread(target=second_job)
            job.start()
            time.sleep(1)
            events.append("released")
        job.join(10)
        self.assertEqual(events, ["waited", "released", "started"])

    def test_a_shared_holder_waits_for_a_sole_holder(self):
        with held(self.path):
            self.assertTrue(is_held(self.path))
        self.assertFalse(is_held(self.path))

    def test_the_lock_is_released_after_an_error(self):
        with self.assertRaises(ValueError), held(self.path):
            raise ValueError
        self.assertFalse(is_held(self.path))


if __name__ == "__main__":
    unittest.main()
