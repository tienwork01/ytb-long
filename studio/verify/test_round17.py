"""Regressions for reading episode headlines at their opaque frames."""

import json
import unittest
from contextlib import closing
from functools import lru_cache
from pathlib import Path

from verify.clips import clip_windows, covered
from verify.data import cue_seconds
from verify.media import frames
from verify.reading import read_checks


ROOT = Path(__file__).resolve().parent.parent
EPISODE = json.loads((ROOT / 'episodes' / 'og16.json').read_text(encoding='utf-8'))


@lru_cache(maxsize=2)
def scene_sample(scene_id, index):
    scene = next(item for item in EPISODE['scenes'] if item['id'] == scene_id)
    words = json.loads((ROOT / 'build' / EPISODE['id'] / 'voice' /
                        f'{scene_id}.words.json').read_text(encoding='utf-8'))
    video = ROOT / 'out' / EPISODE['id'] / f'{scene_id}.mp4'
    entry = scene['texts'][index]
    cue = cue_seconds(scene, words, EPISODE['leadInSeconds'], entry['cue'])
    windows = clip_windows(scene, words, EPISODE['leadInSeconds'])
    before = None
    with closing(frames(video)) as decoded:
        for frame_index, frame in enumerate(decoded):
            if covered(frame_index / 30, windows):
                continue
            if frame_index / 30 < cue:
                before = frame.copy()
            if frame_index / 30 >= cue + .5:
                return scene, frame.copy(), before
    raise AssertionError(f'no opaque frame for {scene_id}')


def scene_read(scene_id, index, replacement=None, cover=None):
    scene, opaque, before = scene_sample(scene_id, index)
    entry = dict(scene['texts'][index])
    if replacement is not None:
        entry['text'] = replacement
    if cover is not None:
        opaque = opaque.copy()
        top, bottom, left, right = cover
        opaque[top:bottom, left:right] = [2, 25, 43]
    single = dict(scene, texts=[entry], disclosure=None, credit=None)
    return read_checks(opaque, single, {0: before})[0]


class RoundSeventeenTests(unittest.TestCase):
    def test_real_headlines_read(self):
        for scene_id, index in (('6-05', 2), ('8-01', 0)):
            with self.subTest(scene=scene_id):
                row = scene_read(scene_id, index)
                self.assertTrue(row[4], row)

    def test_wrong_digits_and_glyphs_fail(self):
        for scene_id, index, wrong in (
            ('6-05', 2, '80 FT'),
            ('8-01', 0, 'S0, HOW BIG?'),
            ('8-01', 0, '$O, HOW BIG?'),
        ):
            with self.subTest(scene=scene_id, wrong=wrong):
                self.assertFalse(scene_read(scene_id, index, wrong)[4])

    def test_missing_letter_and_covered_word_fail(self):
        for scene_id, index, cover in (
            ('6-05', 2, (262, 353, 1304, 1361)),
            ('8-01', 0, (878, 985, 250, 450)),
        ):
            with self.subTest(scene=scene_id):
                self.assertFalse(scene_read(scene_id, index, cover=cover)[4])


if __name__ == '__main__':
    unittest.main()
