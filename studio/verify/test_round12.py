"""Regressions for contract clarifications and rendered-scene false alarms."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from verify import audio, media, scale, shots
from verify.fixture_fonts import font_path
from verify.text_pixels import final_text_checks
from verify.verify import scene_frames


FONT = font_path(bold=True)
NAVY = (18, 26, 42)


def passed(rows, name):
    return next(row[4] for row in rows if row[0] == name)


class RoundTwelveTests(unittest.TestCase):
    def test_antialiased_rim_does_not_lower_contrast_but_pale_background_does(self):
        entry = {'at': [20, 20], 'text': 'WIDE LETTERS', 'size': 85}
        image = Image.new('RGB', (850, 180), NAVY)
        draw = ImageDraw.Draw(image)
        draw.text((20, 20), entry['text'], font=ImageFont.truetype(FONT, 85),
                  fill=(246, 248, 249), stroke_width=4, stroke_fill=(130, 138, 150))
        good = final_text_checks(np.asarray(image), {'kind': 'shots', 'texts': [entry]})
        self.assertTrue(passed(good, 'text.0.contrast'), good)
        draw.rectangle((20, 20, 750, 140), fill=(205, 210, 215))
        draw.text((20, 20), entry['text'], font=ImageFont.truetype(FONT, 85), fill=(246, 248, 249))
        bad = final_text_checks(np.asarray(image), {'kind': 'shots', 'texts': [entry]})
        self.assertFalse(passed(bad, 'text.0.contrast'), bad)

    def test_accent_text_is_not_a_fossil_outside_its_lane(self):
        scene = {'kind': 'lengths', 'pxPerFt': 20, 'originX': 20,
                 'texts': [{'at': [20, 110], 'text': 'ACCENT', 'tone': 'accent'}],
                 'items': [{'id': 'f', 'fact': 'f', 'evidence': 'fossil', 'lane': [20, 70]}]}
        image = Image.new('RGB', (400, 200), NAVY)
        draw = ImageDraw.Draw(image)
        draw.rectangle((20, 25, 120, 65), fill=(224, 176, 104))
        draw.text((20, 110), 'ACCENT', font=ImageFont.truetype(FONT, 60), fill=(246, 205, 142))
        good = scale.length_checks(np.asarray(image), scene, {'f': {'value': 5}})
        self.assertTrue(passed(good, 'lane.f'), good)
        draw.rectangle((170, 80, 200, 100), fill=(224, 176, 104))
        bad = scale.length_checks(np.asarray(image), scene, {'f': {'value': 5}})
        self.assertFalse(passed(bad, 'lane.f'), bad)

    def test_small_print_is_not_inference_but_outside_item_still_fails(self):
        scene = {'kind': 'lengths', 'pxPerFt': 10, 'originX': 10, 'disclosure': 'DETAIL',
                 'items': [{'id': 'i', 'fact': 'f', 'evidence': 'inference', 'lane': [40, 80]}]}
        image = Image.new('RGB', (500, 180), NAVY)
        draw = ImageDraw.Draw(image)
        draw.rectangle((10, 45, 110, 48), fill=(110, 210, 240))
        draw.text((360, 12), 'DETAIL', font=ImageFont.truetype(FONT, 27), fill=(150, 185, 205))
        good = scale.length_checks(np.asarray(image), scene, {'f': {'value': 10}})
        self.assertTrue(passed(good, 'lane.i'), good)
        draw.rectangle((160, 15, 190, 25), fill=(110, 210, 240))
        bad = scale.length_checks(np.asarray(image), scene, {'f': {'value': 10}})
        self.assertFalse(passed(bad, 'lane.i'), bad)

    def test_nonintersecting_column_does_not_hide_inference_or_sync(self):
        scene = {'kind': 'lengths', 'pxPerFt': 10, 'originX': 10,
                 'cues': {'go': {'word': 'go'}}, 'texts': [],
                 'items': [{'id': 'outline', 'fact': 'f', 'evidence': 'inference', 'lane': [40, 80], 'cue': 'go'},
                           {'id': 'column', 'fact': 'f', 'shape': 'column', 'evidence': 'fossil', 'lane': [5, 20]}]}
        blank = np.zeros((100, 140, 3), dtype=np.uint8)
        shown = blank.copy()
        shown[45:49, 20:100] = (110, 210, 240)
        with patch('verify.verify.frames', return_value=iter([blank] * 30 + [shown] * 6)):
            result = scene_frames(Path('unused'), scene, {'f': {'value': 8}}, [{'text': 'go', 'start': 1}], 0)
        self.assertEqual(result[3]['outline'], 1.0)
        early = shown.copy()
        with patch('verify.verify.frames', return_value=iter([early] * 36)):
            result = scene_frames(Path('unused'), scene, {'f': {'value': 8}}, [{'text': 'go', 'start': 1}], 0)
        self.assertEqual(result[3]['outline'], 0.0)

    def test_short_hold_has_no_silence_requirement(self):
        voice = np.ones(24000) * .1
        decoded = np.ones((int(1.35 * audio.SAMPLE_RATE), 2)) * .1
        with patch('verify.audio.sf.read', return_value=(voice, 24000)), \
             patch('verify.audio.decode_audio', return_value=decoded), \
             patch('verify.audio.integrated_loudness', return_value=-16), \
             patch('verify.audio.true_peak', return_value=-3):
            _, short = audio.audio_checks('video', 'voice', 0, .35)
            _, long = audio.audio_checks('video', 'voice', 0, 1)
        self.assertTrue(passed(short, 'audio.hold'), short)
        self.assertFalse(passed(long, 'audio.hold'), long)

    def test_declared_zoom_focus_is_used_for_shot_match(self):
        rng = np.random.default_rng(12)
        source = rng.integers(30, 220, (180, 320, 3), dtype=np.uint8)
        shot = {'zoom': [1.5, 1.5], 'focus': [25, 65]}
        expected = shots.expected_picture(source, shot, 0, 2.0)
        frame = np.asarray(Image.fromarray(expected).resize((1920, 1080)))
        mask = shots.comparison_mask({'texts': []})
        self.assertGreaterEqual(shots.similarity(frame, expected, mask), .55)
        shaded = expected.astype(np.float32)
        shade = np.linspace(.45, .8, 180, dtype=np.float32)[:, None, None]
        shaded = np.clip(shaded * shade, 0, 255).astype(np.uint8)
        shaded_frame = np.asarray(Image.fromarray(shaded).resize((1920, 1080)))
        self.assertGreaterEqual(shots.similarity(shaded_frame, expected, mask), .55)
        wrong = np.roll(source, 80, axis=1)  # A clearly different moment of a translating clip.
        self.assertLess(shots.similarity(frame, shots.expected_picture(wrong, shot, 0, 2.0), mask), .55)

    def test_five_frame_motion_breaks_freeze_but_static_picture_fails(self):
        samples = [(i, 50, 25, .2, .5) for i in range(90)]
        still = [(i, 50, 25, 0, 0) for i in range(90)]
        self.assertTrue(passed(media.picture_checks(samples, 90, .35), 'picture.freeze'))
        self.assertFalse(passed(media.picture_checks(still, 90, .35), 'picture.freeze'))


if __name__ == '__main__':
    unittest.main()
