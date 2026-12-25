"""Regressions for picture aspect ratio and small-print reading."""

import unittest
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from verify import reading, shots
from verify.fixture_fonts import font_path


ROOT = Path(__file__).resolve().parents[1]
FONT = font_path()
COLOUR = (188, 190, 190)


def passed(rows, name):
    return next(row[4] for row in rows if row[0] == name)


class RoundFourteenTests(unittest.TestCase):
    def test_non_wide_stills_keep_aspect_and_reject_wrong_picture_or_zoom(self):
        assets = ROOT / 'public' / 'assets'
        filenames = ('still-brussels.jpg', 'still-cretoxyrhina.jpg')
        for filename in filenames:
            if not (assets / filename).exists():
                self.skipTest(f'missing picture in public/assets: {filename}')
        mask = shots.comparison_mask({'texts': []})
        for filename, other_filename in (filenames, filenames[::-1]):
            source = shots.decoded_frame(assets / filename, 0)
            self.assertGreaterEqual(source.shape[1], 640)
            self.assertGreaterEqual(source.shape[0], 360)
            with Image.open(assets / filename) as original:
                self.assertAlmostEqual(source.shape[1] / source.shape[0],
                                       original.width / original.height, delta=.005)
            shot = {'zoom': [1.07, 1.07], 'focus': [42, 50]}
            picture = shots.expected_picture(source, shot, 1, 2)
            frame = np.asarray(Image.fromarray(picture).resize((1920, 1080)))
            self.assertGreaterEqual(shots.similarity(frame, picture, mask), .55)
            wrong_zoom = shots.expected_picture(source, {'zoom': [1.8, 1.8], 'focus': [42, 50]}, 1, 2)
            self.assertLess(shots.similarity(frame, wrong_zoom, mask), .55)
            other = shots.decoded_frame(assets / other_filename, 0)
            self.assertLess(shots.similarity(frame, shots.expected_picture(other, shot, 1, 2), mask), .55)

    def test_note_reads_its_line_and_rejects_changed_missing_or_dark_text(self):
        note = 'ILLUSTRATION, NOT TO SCALE'
        image = Image.new('RGB', (1920, 1080), (24, 32, 44))
        draw = ImageDraw.Draw(image)
        font = ImageFont.truetype(FONT, 27)
        draw.text((1370, 60), note, font=font, fill=COLOUR)
        draw.text((680, 35), 'PICTURE DETAIL', font=ImageFont.truetype(FONT, 55), fill=(225, 130, 85))
        frame = np.asarray(image)
        self.assertTrue(passed(reading.read_checks(frame, {'note': note}), 'text.note.read'))
        self.assertFalse(passed(reading.read_checks(frame, {'note': note.replace('SCALE', 'SIZE')}),
                                'text.note.read'))
        missing = Image.new('RGB', (1920, 1080), (24, 32, 44))
        self.assertFalse(passed(reading.read_checks(np.asarray(missing), {'note': note}), 'text.note.read'))
        dark = Image.new('RGB', (1920, 1080), (24, 32, 44))
        ImageDraw.Draw(dark).text((1370, 60), note, font=font, fill=(70, 72, 72))
        self.assertFalse(passed(reading.read_checks(np.asarray(dark), {'note': note}), 'text.note.read'))

    def test_credit_accent_cc0_and_licence_digit(self):
        credit = 'Photo: Benoît Prieur, CC0.'
        image = Image.new('RGB', (1920, 1080), (24, 32, 44))
        draw = ImageDraw.Draw(image)
        draw.text((110, 1000), 'Photo: Benoit Prieur, CCO.',
                  font=ImageFont.truetype(FONT, 27), fill=COLOUR)
        frame = np.asarray(image)
        self.assertTrue(passed(reading.read_checks(frame, {'credit': credit}), 'text.credit.read'))
        licence = 'Footage: Michael Pritchett, CC BY 3.0. Trimmed, color adjusted.'
        wrapped = Image.new('RGB', (1920, 1080), (24, 32, 44))
        draw = ImageDraw.Draw(wrapped)
        font = ImageFont.truetype(FONT, 27)
        draw.text((110, 965), 'Footage: Michael Pritchett, CC BY 3.0.', font=font, fill=COLOUR)
        draw.text((110, 1000), 'Trimmed, color adjusted.', font=font, fill=COLOUR)
        rows = reading.read_checks(np.asarray(wrapped), {'credit': licence})
        self.assertTrue(passed(rows, 'text.credit.read'), rows)
        wrong = reading.read_checks(np.asarray(wrapped), {'credit': licence.replace('3.0', '4.0')})
        self.assertFalse(passed(wrong, 'text.credit.read'))


if __name__ == '__main__':
    unittest.main()
