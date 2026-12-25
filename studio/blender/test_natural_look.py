import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))

from creature.swim import swim, wave_through
from look import choose_look
from shots.camera_path import CameraKey, gliding_camera, stepped_camera

KEYS = [CameraKey(0, (-13.5, -13.0, 1.8), (-1.6, 0, 0)), CameraKey(13, (-3.0, -17.5, 0.8), (-1.6, 0, 0)), CameraKey(26, (8.5, -15.0, 2.4), (-1.6, 0, 0.2))]


def speeds(camera, start, stop):
    positions = np.array([camera(KEYS, second)[0] for second in np.arange(start, stop, 1 / 30)], dtype=float)
    return np.linalg.norm(np.diff(positions, axis=0), axis=1) * 30


class NaturalLook(unittest.TestCase):
    def tearDown(self):
        choose_look("classic")

    def test_the_old_camera_stops_at_a_key(self):
        self.assertLess(speeds(stepped_camera, 12.5, 13.5).min(), 0.05)

    def test_the_new_camera_keeps_moving_through_every_key(self):
        pace = speeds(gliding_camera, 0, 26)
        self.assertGreater(pace.min(), 0.5 * np.median(pace))

    def test_the_new_camera_never_jumps(self):
        self.assertLess(np.abs(np.diff(speeds(gliding_camera, 0, 30))).max(), 0.05)

    def test_the_new_camera_settles_after_the_last_key(self):
        self.assertLess(speeds(gliding_camera, 40, 42).max(), 0.3)

    def test_the_classic_swim_is_untouched(self):
        body = np.random.default_rng(1).random((50, 3))
        np.testing.assert_array_equal(swim(body, 0.4), wave_through(body, 0.4))

    def test_the_natural_swim_keeps_the_body_length(self):
        choose_look("natural")
        spine = np.stack([np.linspace(0, 1, 200), np.zeros(200), np.zeros(200)], axis=1)
        for phase in np.linspace(0, 5, 40):
            moved = swim(spine, phase)
            self.assertAlmostEqual(moved[-1, 0] - moved[0, 0], 1.0, places=6)


if __name__ == "__main__":
    unittest.main()
