"""Regressions for the photographed length headline in the real scene video."""

import unittest

from verify.test_round17 import scene_read


class RoundEighteenTests(unittest.TestCase):
    def test_real_headline_reads(self):
        row = scene_read('5-03', 4)
        self.assertTrue(row[4], row)

    def test_wrong_digits_fail(self):
        for text in ('28 CM (9 IN)', '23 CM (8 IN)'):
            with self.subTest(text=text):
                self.assertFalse(scene_read('5-03', 4, text)[4])

    def test_missing_letter_fails(self):
        self.assertFalse(scene_read('5-03', 4, '23 CM (9 I)')[4])

    def test_covered_word_fails(self):
        self.assertFalse(scene_read('5-03', 4, cover=(660, 790, 260, 450))[4])


if __name__ == '__main__':
    unittest.main()
