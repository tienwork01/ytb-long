"""A lone capital I reads as "|"; accepting it must not accept anything else."""

import unittest
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from . import reading


# Crop of the label from a rendered og18 frame (scene 1-02), put back where it was.
CROP = Path(__file__).resolve().with_name('fixtures') / 'standalone_i_1_02.png'
ORIGIN = (60, 760)
LABEL = '"AS WELL AS I COULD JUDGE"'


def label_frame(erase=None):
    image = Image.new('RGB', (1920, 1080), (10, 12, 18))
    image.paste(Image.open(CROP), ORIGIN)
    if erase:
        ImageDraw.Draw(image).rectangle(erase, fill=(10, 12, 18))
    return np.asarray(image)


def read_row(frame, text):
    entry = {'text': text, 'at': [110, 805], 'tone': 'accent'}
    return reading.read_checks(frame, {'texts': [entry]})[0]


class StandaloneITests(unittest.TestCase):
    def test_rendered_label_passes(self):
        row = read_row(label_frame(), LABEL)
        self.assertTrue(row[4], row)

    def test_wrong_or_missing_word_fails(self):
        frame = label_frame()
        for wrong in ('"AS WELL AS COULD JUDGE"', '"AS WELL AS I COULD"', '"AS WELL AS A COULD JUDGE"',
                      '"AS WELL AS I WOULD JUDGE"', '"AS WELL I AS COULD JUDGE"',
                      '"AS WELL AS I COULD I JUDGE"'):
            with self.subTest(wrong=wrong):
                row = read_row(frame, wrong)
                self.assertFalse(row[4], row)

    def test_label_without_the_letter_fails(self):
        row = read_row(label_frame(erase=(452, 805, 478, 870)), LABEL)
        self.assertFalse(row[4], row)

    def test_bar_is_i_only_as_the_whole_word_where_i_is_expected(self):
        matches = reading.headline_matches
        self.assertTrue(matches('"AS WELL AS | COULD JUDGE"', LABEL))
        self.assertTrue(matches('"| SAW IT," HE SAID', '"I SAW IT," HE SAID'))
        for read, expected in (
                ('| "AS WELL AS | COULD JUDGE"', LABEL),
                ('"AS WELL AS | COULD JUDGE" |', LABEL),
                ('"AS WELL AS COULD | JUDGE"', LABEL),
                ('"AS WELL AS | COULD JUDGE"', '"AS WELL AS A COULD JUDGE"'),
                ('"AS WELL AS || COULD JUDGE"', LABEL),
                ('F|N WHALE', 'FIN WHALE'),
                ('|N 1821', 'IN 1821'),
                ('| 821', '1 821')):
            with self.subTest(read=read, expected=expected):
                self.assertFalse(matches(read, expected))


if __name__ == '__main__':
    unittest.main()
