"""Regressions for decoded Barlow Condensed headlines and notes."""

import subprocess
import unittest
from functools import lru_cache
from io import BytesIO
from pathlib import Path

import numpy as np
from PIL import Image

from verify.media import run_remotion
from verify.reading import read_checks


VIDEO_ROOT = Path(__file__).resolve().parent.parent / 'out' / 'og16'


@lru_cache(maxsize=6)
def decoded_frame(scene, at=None):
    position = ['-ss', str(at)] if at is not None else ['-sseof', '-0.15']
    command = run_remotion('ffmpeg', ['-loglevel', 'error', *position,
                                      '-i', str(VIDEO_ROOT / f'{scene}.mp4'),
                                      '-frames:v', '1', '-f', 'image2pipe', '-c:v', 'png', '-'])
    result = subprocess.run(command, capture_output=True, check=True)
    return np.asarray(Image.open(BytesIO(result.stdout)).convert('RGB'))


def read(frame, entry):
    return read_checks(frame, {'texts': [entry]})[0]


class RoundSixteenTests(unittest.TestCase):
    def test_short_measurements_and_large_headlines_read(self):
        cases = (
            ('6-01', None, {'text': '6 IN', 'at': [320, 870]}),
            ('6-01', None, {'text': '9 IN', 'at': [1210, 870]}),
            ('6-05', None, {'text': '60 FT', 'at': [1130, 260]}),
            ('8-01', 2, {'text': 'SO, HOW BIG?', 'at': [100, 850], 'size': 100}),
            ('8-01', None, {'text': '141 VERTEBRAE', 'at': [100, 800],
                             'size': 112, 'tone': 'accent'}),
        )
        for scene, at, entry in cases:
            with self.subTest(scene=scene, text=entry['text']):
                row = read(decoded_frame(scene, at), entry)
                self.assertTrue(row[4], row)

    def test_notes_preserve_the_letter_o(self):
        cases = (
            ('8-01', 1, 'RECONSTRUCTION. BLUE PARTS ARE INFERRED. VERTEBRAE NOT TO SCALE.'),
            ('8-08', None, 'ILLUSTRATION, NOT TO SCALE'),
        )
        for scene, at, note in cases:
            with self.subTest(scene=scene):
                rows = read_checks(decoded_frame(scene, at), {'note': note})
                self.assertTrue(rows[0][4], rows)

    def test_wrong_digits_fail_exact_headline_comparison(self):
        cases = (
            ('6-01', {'text': '6 IN', 'at': [320, 870]}, '8 IN'),
            ('6-01', {'text': '9 IN', 'at': [1210, 870]}, '0 IN'),
            ('6-05', {'text': '60 FT', 'at': [1130, 260]}, '80 FT'),
            ('8-01', {'text': '141 VERTEBRAE', 'at': [100, 800],
                      'size': 112, 'tone': 'accent'}, '144 VERTEBRAE'),
        )
        for scene, entry, wrong in cases:
            with self.subTest(scene=scene, wrong=wrong):
                self.assertFalse(read(decoded_frame(scene), dict(entry, text=wrong))[4])

    def test_missing_letter_fails(self):
        frame = decoded_frame('6-05').copy()
        frame[262:353, 1304:1361] = [2, 25, 43]
        entry = {'text': '60 FT', 'at': [1130, 260]}
        self.assertFalse(read(frame, entry)[4])

    def test_covered_word_fails(self):
        frame = decoded_frame('8-01', 2).copy()
        frame[878:985, 250:450] = [2, 25, 43]
        entry = {'text': 'SO, HOW BIG?', 'at': [100, 850], 'size': 100}
        self.assertFalse(read(frame, entry)[4])


if __name__ == '__main__':
    unittest.main()
