import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from verify import graph, media, scale
from verify.fixture_fonts import font_path
from verify.reading import read_checks
from verify.shots import shot_checks, shot_schedule
from verify.text_pixels import final_text_checks, text_measure, text_visible
from verify.verify import text_timing_checks


FONT = font_path()
BACKGROUND = (18, 26, 42)


def status(rows, name):
    return next(row[4] for row in rows if row[0] == name)


class RoundElevenTests(unittest.TestCase):
    def test_tones_sizes_and_ocr_have_seeded_defects(self):
        for tone, colour in [('plain', (246, 248, 249)), ('quiet', (190, 203, 211)),
                             ('accent', (246, 205, 142))]:
            entry = {'text': '36 FT', 'at': [110, 220], 'size': 64, 'tone': tone}
            image = Image.new('RGB', (1920, 1080), BACKGROUND)
            ImageDraw.Draw(image).text((110, 220), '36 FT', font=ImageFont.truetype(FONT, 64), fill=colour)
            frame = np.asarray(image)
            good = final_text_checks(frame, {'kind': 'shots', 'texts': [entry]})
            self.assertTrue(status(good, 'text.0.height'), good)
            self.assertTrue(status(read_checks(frame, {'texts': [entry]}), 'text.0.read'))
            bad = Image.new('RGB', (1920, 1080), BACKGROUND)
            ImageDraw.Draw(bad).text((110, 220), '39 FT', font=ImageFont.truetype(FONT, 64), fill=colour)
            self.assertFalse(status(read_checks(np.asarray(bad), {'texts': [entry]}), 'text.0.read'))

    def test_until_and_reused_place(self):
        scene = {'kind': 'shots', 'cues': {'change': {'word': 'next'}},
                 'texts': [{'text': 'OLD', 'at': [100, 100], 'until': 'change'},
                           {'text': 'NEW', 'at': [100, 100], 'cue': 'change'}]}
        words = [{'text': 'next', 'start': 1.0}]

        def frame(label):
            image = Image.new('RGB', (500, 300), BACKGROUND)
            ImageDraw.Draw(image).text((100, 100), label, font=ImageFont.truetype(FONT, 60), fill=(246, 248, 249))
            return np.asarray(image)

        old, new = frame('OLD'), frame('NEW')
        self.assertFalse(text_visible(new, scene['texts'][0]) is False)
        good = text_timing_checks(scene, words, 0, {0: 0, 1: 1},
                                  {0: text_measure(old, scene['texts'][0]),
                                   1: text_measure(new, scene['texts'][1])}, {0: new}, {0: old})
        bad = text_timing_checks(scene, words, 0, {0: 0, 1: 1},
                                 {0: text_measure(old, scene['texts'][0]),
                                  1: text_measure(new, scene['texts'][1])}, {0: old}, {0: old})
        self.assertTrue(status(good, 'text.0.until'), good)
        self.assertFalse(status(bad, 'text.0.until'), bad)

    def test_graph_geometry_seeded_defects(self):
        scene = {'kind': 'graph', 'xMax': 20, 'yMax': 40, 'dots': [[4, 8]],
                 'line': {'xFact': 'x', 'yFact': 'y', 'solidUntilX': 4},
                 'readout': {'xFact': 'x', 'yFact': 'y'},
                 'band': {'fromFact': 'low', 'toFact': 'high'}}
        facts = {'x': {'value': 10}, 'y': {'value': 20},
                 'low': {'value': 6}, 'high': {'value': 12}}
        image = Image.new('RGB', (1920, 1080), BACKGROUND)
        draw = ImageDraw.Draw(image)
        upper = graph.graph_point(scene, 0, 12)[1]
        lower = graph.graph_point(scene, 0, 6)[1]
        draw.rectangle((780, upper, 1780, lower), fill=(46, 54, 68))
        draw.line((780, 900, 1780, graph.graph_point(scene, 20, 40)[1]), fill=(110, 210, 240), width=4)
        draw.ellipse((graph.graph_point(scene, 4, 8)[0] - 11, graph.graph_point(scene, 4, 8)[1] - 11,
                      graph.graph_point(scene, 4, 8)[0] + 11, graph.graph_point(scene, 4, 8)[1] + 11),
                     fill=(235, 238, 240))
        corner = graph.graph_point(scene, 10, 20)
        draw.line((corner[0], 900, corner[0], corner[1], 780, corner[1]), fill=(224, 176, 104), width=4)
        good = graph.graph_checks(np.asarray(image), scene, facts)
        for name in ('graph.dot.0', 'graph.line.slope', 'graph.line.end', 'graph.readout', 'graph.band'):
            self.assertTrue(status(good, name), (name, good))
        for name, changed in [('graph.dot.0', {'dots': [[8, 8]]}),
                              ('graph.line.slope', {'line': {'xFact': 'x', 'yFact': 'low'}}),
                              ('graph.line.end', {'xMax': 25}),
                              ('graph.readout', {'readout': {'xFact': 'high', 'yFact': 'y'}}),
                              ('graph.band', {'band': {'fromFact': 'high', 'toFact': 'y'}})]:
            self.assertFalse(status(graph.graph_checks(np.asarray(image), dict(scene, **changed), facts), name), name)

    def test_picture_cue_exemption_keeps_blank_and_freeze_failures(self):
        samples = [(index, 50, 25, 2 if index else 0) for index in range(120)]
        samples[30] = (30, 50, 25, 50)
        self.assertFalse(status(media.picture_checks(samples, 120, 1), 'picture.jump'))
        self.assertTrue(status(media.picture_checks(samples, 120, 1, [1]), 'picture.jump'))
        blank = samples.copy()
        blank[50] = (50, 1, 0, 2)
        self.assertFalse(status(media.picture_checks(blank, 120, 1, [1]), 'picture.content'))
        frozen = [(index, 50, 25, 0) for index in range(120)]
        self.assertFalse(status(media.picture_checks(frozen, 120, 1, [1]), 'picture.freeze'))

    def test_translucent_body_keeps_dashes_and_rejects_solid_fill(self):
        scene = {'kind': 'lengths', 'items': [{'id': 'animal', 'lane': [80, 300],
                  'evidence': 'inference', 'body': 'plain'}]}
        image = Image.new('RGB', (700, 400), BACKGROUND)
        draw = ImageDraw.Draw(image)
        draw.rectangle((120, 130, 520, 250), fill=(55, 75, 85))
        for x in range(120, 520, 36):
            draw.line((x, 130, min(x + 18, 520), 130), fill=(110, 210, 240), width=4)
            draw.line((x, 250, min(x + 18, 520), 250), fill=(110, 210, 240), width=4)
        for y in range(130, 250, 30):
            draw.line((120, y, 120, y + 14), fill=(110, 210, 240), width=4)
            draw.line((520, y, 520, y + 14), fill=(110, 210, 240), width=4)
        good = scale.style_checks(np.asarray(image), scene)
        self.assertTrue(status(good, 'style.animal'), good)
        self.assertTrue(status(good, 'style.animal.dashes'), good)
        draw.rectangle((121, 134, 519, 247), fill=(110, 210, 240))
        bad = scale.style_checks(np.asarray(image), scene)
        self.assertFalse(status(bad, 'style.animal'), bad)

    def test_shot_source_rights_cue_and_print_seeded_defects(self):
        with tempfile.TemporaryDirectory(dir=Path(__file__).parent) as folder:
            root = Path(folder)
            asset = root / 'public' / 'assets'
            asset.mkdir(parents=True)
            (asset / 'still-a.png').write_bytes(b'a')
            (asset / 'still-b.png').write_bytes(b'b')
            rights = [{'file': name, 'author': 'Jane Doe', 'licence': 'CC BY 4.0'}
                      for name in ('still-a.png', 'still-b.png')]
            (asset / 'rights.json').write_text(json.dumps(rights), encoding='utf-8')
            scene = {'shots': [{'file': 'assets/still-a.png', 'credit': 'Jane Doe CC BY 4.0'},
                               {'file': 'assets/still-b.png', 'cue': 'next', 'credit': 'Jane Doe CC BY 4.0'}],
                     'cues': {'next': {'word': 'next'}}, 'texts': []}
            words = [{'text': 'next', 'start': 1}]
            info = {'format': {'duration': '2.5'}}
            schedule = shot_schedule(scene, words, 0, info)
            a = np.zeros((180, 320, 3), dtype=np.uint8)
            a[:, :160] = 180
            b = np.zeros_like(a)
            b[:90] = 220
            sources = {'still-a.png': a, 'still-b.png': b}
            frames = {}
            for frame_index, labels in schedule.items():
                shot_index, label, _ = labels[0]
                source = a if shot_index == 0 or label == 'before' else b
                frames[frame_index] = np.asarray(Image.fromarray(source).resize((1920, 1080)))
            def decode(path, seconds):
                return sources[path.name]
            with patch('verify.shots.decoded_frame', side_effect=decode), \
                 patch('verify.shots.read_checks', return_value=[]), \
                 patch('verify.shots.note_words', return_value=''):
                good = shot_checks(root, scene, (words, 0), frames, schedule, info)
                self.assertTrue(status(good, 'shot.1.match'), good)
                self.assertTrue(status(good, 'shot.1.cue'), good)
                self.assertTrue(status(good, 'shot.1.rights'), good)
                self.assertTrue(status(good, 'shot.1.attribution'), good)
                wrong = dict(frames)
                middle_index = next(key for key, labels in schedule.items() if (1, 'middle') in [(i, label) for i, label, _ in labels])
                wrong[middle_index] = np.asarray(Image.fromarray(a).resize((1920, 1080)))
                self.assertFalse(status(shot_checks(root, scene, (words, 0), wrong, schedule, info), 'shot.1.match'))
                early_index = next(key for key, labels in schedule.items() if (1, 'early') in [(i, label) for i, label, _ in labels])
                early_wrong = dict(frames)
                early_wrong[early_index] = np.asarray(Image.fromarray(a).resize((1920, 1080)))
                self.assertFalse(status(shot_checks(root, scene, (words, 0), early_wrong, schedule, info), 'shot.1.cue'))
                missing = dict(scene, shots=[scene['shots'][0], dict(scene['shots'][1], credit='unknown')])
                self.assertFalse(status(shot_checks(root, missing, (words, 0), frames, schedule, info), 'shot.1.attribution'))
                absent = dict(scene, shots=[scene['shots'][0], dict(scene['shots'][1], file='assets/missing.png')])
                self.assertFalse(status(shot_checks(root, absent, (words, 0), frames, schedule, info), 'shot.1.file'))
                self.assertFalse(status(shot_checks(root, absent, (words, 0), frames, schedule, info), 'shot.1.rights'))
                with patch('verify.shots.note_words', return_value='RECONSTRUCTION'):
                    self.assertFalse(status(shot_checks(root, scene, (words, 0), frames, schedule, info), 'shot.1.note_absent'))
                self.assertTrue(status(good, 'shot.1.note_absent'), good)

    def test_video_shot_must_move_at_end_and_have_enough_source(self):
        with tempfile.TemporaryDirectory(dir=Path(__file__).parent) as folder:
            root = Path(folder)
            asset = root / 'public' / 'assets'
            asset.mkdir(parents=True)
            (asset / 'movie.mp4').write_bytes(b'video')
            (asset / 'rights.json').write_text(json.dumps([
                {'file': 'movie.mp4', 'author': 'Jane', 'licence': 'Own work'}]), encoding='utf-8')
            scene = {'shots': [{'file': 'assets/movie.mp4', 'startAt': 2}], 'texts': []}
            info = {'format': {'duration': '2.5'}}
            schedule = shot_schedule(scene, [], 0, info)

            def picture(seconds):
                image = np.zeros((180, 320, 3), dtype=np.uint8)
                edge = round(100 + seconds * 8)
                image[:, :edge] = 180
                return image

            frames = {}
            for frame_index, labels in schedule.items():
                moment = labels[0][2]
                frames[frame_index] = np.asarray(Image.fromarray(picture(moment + 2)).resize((1920, 1080)))

            with patch('verify.shots.decoded_frame', side_effect=lambda path, seconds: picture(seconds)), \
                 patch('verify.shots.source_duration', return_value=5), \
                 patch('verify.shots.source_frame_rate', return_value=30), \
                 patch('verify.shots.read_checks', return_value=[]), \
                 patch('verify.shots.note_words', return_value=''):
                good = shot_checks(root, scene, ([], 0), frames, schedule, info)
                self.assertTrue(status(good, 'shot.0.length'), good)
                self.assertTrue(status(good, 'shot.0.moves'), good)
                frozen = dict(frames)
                late = next(key for key, labels in schedule.items() if labels[0][1] == 'late')
                end = next(key for key, labels in schedule.items() if labels[0][1] == 'end')
                frozen[end] = frozen[late]
                self.assertFalse(status(shot_checks(root, scene, ([], 0), frozen, schedule, info), 'shot.0.moves'))
            with patch('verify.shots.decoded_frame', side_effect=lambda path, seconds: picture(seconds)), \
                 patch('verify.shots.source_duration', return_value=3), \
                 patch('verify.shots.source_frame_rate', return_value=30), \
                 patch('verify.shots.read_checks', return_value=[]), \
                 patch('verify.shots.note_words', return_value=''):
                self.assertFalse(status(shot_checks(root, scene, ([], 0), frames, schedule, info), 'shot.0.length'))

    def test_credit_width_and_reconstruction_note_ocr(self):
        image = Image.new('RGB', (1920, 1080), BACKGROUND)
        draw = ImageDraw.Draw(image)
        font = ImageFont.truetype(FONT, 27)
        draw.text((70, 1010), 'Photo: Jane Doe, CC BY 4.0.', font=font, fill=(246, 248, 249))
        draw.text((1430, 40), 'RECONSTRUCTION', font=font, fill=(246, 248, 249))
        scene = {'credit': 'Photo: Jane Doe, CC BY 4.0.', 'note': 'RECONSTRUCTION'}
        good = read_checks(np.asarray(image), scene)
        self.assertTrue(status(good, 'text.credit.read'), good)
        self.assertTrue(status(good, 'text.note.read'), good)
        bad = dict(scene, credit='Photo: Jane Doe, CC BY 3.0.', note='ILLUSTRATION')
        wrong = read_checks(np.asarray(image), bad)
        self.assertFalse(status(wrong, 'text.credit.read'))
        self.assertFalse(status(wrong, 'text.note.read'))

    def test_reconstruction_shot_requires_note(self):
        with tempfile.TemporaryDirectory(dir=Path(__file__).parent) as folder:
            root = Path(folder)
            asset = root / 'public' / 'assets'
            asset.mkdir(parents=True)
            (asset / 'shot-model.png').write_bytes(b'picture')
            (asset / 'rights.json').write_text(json.dumps([
                {'file': 'shot-model.png', 'author': 'Studio', 'licence': 'Own work'}]), encoding='utf-8')
            scene = {'shots': [{'file': 'assets/shot-model.png', 'note': 'RECONSTRUCTION'}], 'texts': []}
            info = {'format': {'duration': '2'}}
            schedule = shot_schedule(scene, [], 0, info)
            image = np.zeros((1080, 1920, 3), dtype=np.uint8)
            frames = {index: image for index in schedule}
            with patch('verify.shots.decoded_frame', return_value=np.zeros((180, 320, 3), dtype=np.uint8)), \
                 patch('verify.shots.read_checks', return_value=[]):
                good = shot_checks(root, scene, ([], 0), frames, schedule, info)
                bad_scene = dict(scene, shots=[{'file': 'assets/shot-model.png'}])
                bad = shot_checks(root, bad_scene, ([], 0), frames, schedule, info)
                self.assertTrue(status(good, 'shot.0.note'), good)
                self.assertFalse(status(bad, 'shot.0.note'), bad)


if __name__ == '__main__':
    unittest.main()
