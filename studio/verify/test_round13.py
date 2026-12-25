"""Regressions for rendered-scene false alarms with seeded defects."""

import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from verify import reading, scale, shots
from verify.fixture_fonts import font_path
from verify.text_pixels import final_text_checks


FONT = font_path()
BACKGROUND = (18, 26, 42)
SMALL_PRINT = (190, 203, 211)


def passed(rows, name):
    return next(row[4] for row in rows if row[0] == name)


class RoundThirteenTests(unittest.TestCase):
    def test_credit_ignores_picture_detail_but_rejects_wrong_digits(self):
        credit = 'Photo: Jane Doe, CC BY 4.0.'
        image = Image.new('RGB', (1920, 1080), BACKGROUND)
        draw = ImageDraw.Draw(image)
        draw.text((70, 1000), credit, font=ImageFont.truetype(FONT, 27), fill=SMALL_PRINT)
        draw.text((70, 930), 'PICTURE DETAIL 999', font=ImageFont.truetype(FONT, 50), fill=(240, 120, 80))
        frame = np.asarray(image)
        self.assertTrue(passed(reading.read_checks(frame, {'credit': credit}), 'text.credit.read'))
        self.assertFalse(passed(reading.read_checks(frame, {'credit': credit.replace('4.0', '3.0')}),
                                'text.credit.read'))

    def test_wrapped_credit_reads_two_lines_and_rejects_wrong_author(self):
        credit = 'Photo: Jane Doe, CC BY 4.0. Background removed.'
        image = Image.new('RGB', (1920, 1080), BACKGROUND)
        draw = ImageDraw.Draw(image)
        font = ImageFont.truetype(FONT, 27)
        draw.text((70, 965), 'Photo: Jane Doe, CC BY 4.0.', font=font, fill=SMALL_PRINT)
        draw.text((70, 1000), 'Background removed.', font=font, fill=SMALL_PRINT)
        frame = np.asarray(image)
        self.assertTrue(passed(reading.read_checks(frame, {'credit': credit}), 'text.credit.read'))
        self.assertFalse(passed(reading.read_checks(frame, {'credit': credit.replace('Jane', 'John')}),
                                'text.credit.read'))

    def test_shot_matches_nearby_source_frame_but_not_wrong_time_or_clip(self):
        rng = np.random.default_rng(13)
        pictures = {index: rng.integers(0, 256, (180, 320, 3), dtype=np.uint8)
                    for index in range(100)}
        expected_time = 1.5
        actual = pictures[round(expected_time * 24) + 2]
        frame = np.asarray(Image.fromarray(actual).resize((1920, 1080)))
        mask = shots.comparison_mask({'texts': []})
        reference = {'shot': {}, 'source_time': expected_time, 'elapsed': 0,
                     'travel': 2, 'mask': mask, 'fps': 24}
        with patch('verify.shots.decoded_frame', side_effect=lambda path, seconds: pictures[round(seconds * 24)]):
            good = shots.best_source_match(frame, Path('clip.mp4'), reference)
            wrong_time = shots.best_source_match(frame, Path('clip.mp4'), dict(reference, source_time=expected_time + 1))
            other = np.asarray(Image.fromarray(pictures[80]).resize((1920, 1080)))
            wrong_clip = shots.best_source_match(other, Path('clip.mp4'), reference)
        self.assertGreaterEqual(good, .55)
        self.assertLess(wrong_time, .55)
        self.assertLess(wrong_clip, .55)

    def test_faint_lane_excludes_other_inference_lane_but_rejects_stray(self):
        scene = {'kind': 'lengths', 'pxPerFt': 10, 'originX': 20,
                 'items': [{'id': 'danish', 'fact': 'f', 'evidence': 'faint', 'lane': [30, 70]},
                           {'id': 'other', 'fact': 'f', 'evidence': 'inference', 'lane': [90, 140]}]}
        frame = np.full((180, 250, 3), BACKGROUND, dtype=np.uint8)
        frame[40:44, 20:120] = (64, 118, 141)
        frame[100:104, 20:120] = (110, 210, 240)
        frame[108:114, 30:70] = (64, 118, 141)
        good = scale.length_checks(frame, scene, {'f': {'value': 10}})
        self.assertTrue(passed(good, 'lane.danish'), good)
        isolated = dict(scene, items=[scene['items'][0]], laneItems=scene['items'])
        self.assertTrue(passed(scale.length_checks(frame, isolated, {'f': {'value': 10}}), 'lane.danish'))
        bad = frame.copy()
        bad[155:161, 30:70] = (64, 118, 141)
        self.assertFalse(passed(scale.length_checks(bad, scene, {'f': {'value': 10}}), 'lane.danish'))

    def test_replacement_letters_are_not_background_but_pale_field_fails(self):
        entry = {'text': 'NEW TEXT', 'at': [30, 30], 'size': 75}
        font = ImageFont.truetype(FONT, 75)
        current = Image.new('RGB', (700, 180), BACKGROUND)
        ImageDraw.Draw(current).text((30, 30), entry['text'], font=font, fill=(246, 248, 249))
        previous = np.asarray(current).copy()
        previous[30:120, 200:320] = BACKGROUND
        with patch('verify.text_pixels.text_region_bounds', return_value=(0, 180, 0, 700)):
            good = final_text_checks(np.asarray(current), {'texts': [entry]}, before={0: previous})
        self.assertTrue(passed(good, 'text.0.contrast'), good)
        pale = Image.new('RGB', (700, 180), (205, 210, 215))
        ImageDraw.Draw(pale).text((30, 30), entry['text'], font=font, fill=(246, 248, 249))
        with patch('verify.text_pixels.text_region_bounds', return_value=(0, 180, 0, 700)):
            bad = final_text_checks(np.asarray(pale), {'texts': [entry]}, before={0: previous})
        self.assertFalse(passed(bad, 'text.0.contrast'))

    def test_accent_rim_is_not_overlap_but_real_fossil_is(self):
        entry = {'text': 'ACCENT', 'at': [20, 30], 'size': 80, 'tone': 'accent'}
        scene = {'kind': 'lengths', 'texts': [entry]}
        image = Image.new('RGB', (750, 180), BACKGROUND)
        draw = ImageDraw.Draw(image)
        draw.text((20, 30), entry['text'], font=ImageFont.truetype(FONT, 80),
                  fill=(246, 205, 142), stroke_width=2, stroke_fill=(224, 176, 104))
        self.assertTrue(passed(final_text_checks(np.asarray(image), scene), 'text.0.overlap'))
        draw.rectangle((110, 65, 180, 95), fill=(224, 176, 104))
        self.assertFalse(passed(final_text_checks(np.asarray(image), scene), 'text.0.overlap'))

    def test_ocr_x_matches_multiplication_sign_but_wrong_number_fails(self):
        image = Image.new('RGB', (700, 180), BACKGROUND)
        ImageDraw.Draw(image).text((30, 30), '54 x 1.5', font=ImageFont.truetype(FONT, 65),
                                   fill=(246, 248, 249))
        frame = np.asarray(image)
        entry = {'at': [30, 30], 'text': '54 × 1.5', 'size': 65}
        self.assertTrue(passed(reading.read_checks(frame, {'texts': [entry]}), 'text.0.read'))
        wrong = dict(entry, text='54 × 1.6')
        self.assertFalse(passed(reading.read_checks(frame, {'texts': [wrong]}), 'text.0.read'))


if __name__ == '__main__':
    unittest.main()
