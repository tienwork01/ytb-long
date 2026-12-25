"""Regressions for per-shot notes on living footage and real stills."""

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np

from verify import shots


def passed(rows, name):
    return next(row[4] for row in rows if row[0] == name)


def checked_shot(filename, note=None):
    with tempfile.TemporaryDirectory(dir=Path(__file__).parent) as folder:
        root = Path(folder)
        assets = root / 'public' / 'assets'
        assets.mkdir(parents=True)
        (assets / filename).write_bytes(b'source')
        (assets / 'rights.json').write_text(json.dumps([
            {'file': filename, 'author': 'Studio', 'licence': 'Own work'}]), encoding='utf-8')
        shot = {'file': f'assets/{filename}'}
        if note is not None:
            shot['note'] = note
        scene = {'shots': [shot], 'texts': []}
        info = {'format': {'duration': '2'}}
        schedule = shots.shot_schedule(scene, [], 0, info)
        frame = np.zeros((1080, 1920, 3), dtype=np.uint8)
        frames = {index: frame for index in schedule}
        read_rows = [('text.note.read', note, note, 0, True)] if note else []
        with patch('verify.shots.decoded_frame', return_value=np.zeros((360, 640, 3), dtype=np.uint8)), \
             patch('verify.shots.best_source_match', return_value=1.0), \
             patch('verify.shots.source_frame_rate', return_value=24.0), \
             patch('verify.shots.source_duration', return_value=2.0), \
             patch('verify.shots.read_checks', return_value=read_rows), \
             patch('verify.shots.note_words', return_value=note or ''):
            return shots.shot_checks(root, scene, ([], 0), frames, schedule, info)


class RoundFifteenTests(unittest.TestCase):
    def test_living_shark_missing_note_fails(self):
        rows = checked_shot('white-aerial.mp4')
        self.assertFalse(passed(rows, 'shot.0.note'), rows)
        self.assertTrue(passed(rows, 'shot.0.note_absent'), rows)

    def test_living_shark_wrong_species_fails(self):
        cases = (
            ('white-aerial.mp4', 'LIVING LEMON SHARK'),
            ('great-white-side.mp4', 'LIVING LEMON SHARK'),
            ('lemon-close.mp4', 'LIVING GREAT WHITE SHARK'),
        )
        for filename, note in cases:
            with self.subTest(filename=filename):
                self.assertFalse(passed(checked_shot(filename, note), 'shot.0.note'))

    def test_real_still_reconstruction_note_fails(self):
        rows = checked_shot('still-drone.jpg', 'RECONSTRUCTION')
        self.assertFalse(passed(rows, 'shot.0.note'), rows)
        self.assertFalse(passed(rows, 'shot.0.note_absent'), rows)

    def test_valid_notes_and_optional_still_note_pass(self):
        for filename, note in (
            ('white-aerial.mp4', 'LIVING GREAT WHITE SHARK'),
            ('great-white-side.mp4', 'LIVING GREAT WHITE SHARK'),
            ('lemon-close.mp4', 'LIVING LEMON SHARK'),
            ('still-drone.jpg', 'ARCHIVAL PHOTO'),
            ('still-drone.jpg', None),
            ('shot-whale-pass.mp4', 'RECONSTRUCTION'),
        ):
            with self.subTest(filename=filename, note=note):
                rows = checked_shot(filename, note)
                self.assertTrue(passed(rows, 'shot.0.note'), rows)
                if note and not filename.startswith('shot-'):
                    self.assertTrue(passed(rows, 'shot.0.note.read'), rows)
                if filename.startswith('still-') and note is None:
                    self.assertTrue(passed(rows, 'shot.0.note_absent'), rows)


if __name__ == '__main__':
    unittest.main()
