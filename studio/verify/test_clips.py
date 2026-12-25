"""Encoded clip checks and seeded defects."""

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from verify.clips import clip_checks
from verify.fixture_fonts import font_path
from verify.media import run_remotion


class ClipTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(dir=Path(__file__).parent)
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        assets = self.root / 'public' / 'assets'
        assets.mkdir(parents=True)
        self.source = assets / 'source.mp4'
        self.video = self.root / 'scene.mp4'
        font = font_path(bold=True)
        credit = 'Footage: Example Author, CC BY 3.0.'
        (assets / 'rights.json').write_text(json.dumps([{
            'file': 'source.mp4', 'author': 'Example Author', 'licence': 'CC BY 3.0'}]), encoding='utf-8')
        self.scene = {'cues': {'start': {'word': 'start'}, 'stop': {'word': 'stop'},
                               'early': {'word': 'early'}, 'late': {'word': 'late'}},
                      'clips': [{'file': 'assets/source.mp4', 'cue': 'start', 'until': 'stop',
                                 'caption': 'SHARK', 'at': [110, 850], 'credit': credit}]}
        self.words = [{'text': 'early', 'start': 0}, {'text': 'start', 'start': .2},
                      {'text': 'late', 'start': .7}, {'text': 'stop', 'start': 1.2}]
        self.make_videos(font, credit)

    def make_videos(self, font, credit):
        x = np.arange(320)[None, :]
        y = np.arange(180)[:, None]
        frames = []
        for index in range(45):
            pixels = np.empty((180, 320, 3), dtype=np.uint8)
            pixels[:, :, 0] = (x + index * 4) % 190 + 25
            pixels[:, :, 1] = (y + index * 3) % 170 + 20
            pixels[:, :, 2] = ((x // 12 + y // 12 + index) % 2) * 110 + 35
            frames.append(Image.fromarray(pixels))
            frames[-1].save(self.root / f'source_{index:03}.png')
        self.encode(['-framerate', '30', '-i', str(self.root / 'source_%03d.png'),
                     '-c:v', 'libx264', '-pix_fmt', 'yuv420p', str(self.source)])
        title_font = ImageFont.truetype(font, 60)
        credit_font = ImageFont.truetype(font, 27)
        for index in range(51):
            inside = 6 <= index < 36
            image = frames[index - 6].resize((1920, 1080)) if inside else Image.new('RGB', (1920, 1080), (24, 36, 56))
            if inside:
                draw = ImageDraw.Draw(image)
                draw.rectangle((0, 800, 1920, 1080), fill=(12, 18, 28))
                draw.text((110, 850), 'SHARK', font=title_font, fill='white')
                draw.text((80, 985), credit, font=credit_font, fill='white')
            image.save(self.root / f'output_{index:03}.png')
        self.encode(['-framerate', '30', '-i', str(self.root / 'output_%03d.png'),
                     '-c:v', 'libx264', '-pix_fmt', 'yuv420p', str(self.video)])

    def encode(self, args):
        command = run_remotion('ffmpeg', ['-loglevel', 'error', '-y', *args])
        result = subprocess.run(command, capture_output=True, text=True, encoding='utf-8')
        self.assertEqual(result.returncode, 0, result.stderr)

    def rows(self, scene=None, video=None):
        return {row[0]: row for row in clip_checks(
            self.root, video or self.video, scene or self.scene, (self.words, 0))}

    def test_encoded_good_and_seeded_defects(self):
        good = self.rows()
        expected = ('cue', 'end', 'match', 'moves', 'caption.read', 'caption.height',
                    'caption.contrast', 'credit.read', 'attribution')
        for suffix in expected:
            self.assertTrue(good[f'clip.0.{suffix}'][4], good[f'clip.0.{suffix}'])

        changes = {
            'cue': {'cue': 'early'},
            'end': {'until': 'late'},
            'match': {'file': 'assets/other.mp4'},
            'caption.read': {'caption': 'WHALE'},
            'caption.height': {'at': [110, 300]},
            'caption.contrast': {'at': [110, 300]},
            'credit.read': {'credit': 'Footage: Wrong Author, CC BY 3.0.'},
            'attribution': {'credit': 'Footage: Wrong Author, CC BY 3.0.'},
        }
        other = self.root / 'public' / 'assets' / 'other.mp4'
        for index in range(45):
            with Image.open(self.root / f'source_{index:03}.png') as source:
                Image.fromarray(255 - np.asarray(source)).save(self.root / f'other_{index:03}.png')
        self.encode(['-framerate', '30', '-i', str(self.root / 'other_%03d.png'),
                     '-c:v', 'libx264', '-pix_fmt', 'yuv420p', str(other)])
        for suffix, change in changes.items():
            scene = dict(self.scene, clips=[dict(self.scene['clips'][0], **change)])
            bad = self.rows(scene)
            self.assertFalse(bad[f'clip.0.{suffix}'][4], (suffix, bad[f'clip.0.{suffix}']))

        still = self.root / 'still.mp4'
        self.encode(['-loop', '1', '-framerate', '30', '-i', str(self.root / 'output_021.png'),
                     '-t', '1.7', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', str(still)])
        self.assertFalse(self.rows(video=still)['clip.0.moves'][4])


if __name__ == '__main__':
    unittest.main()
