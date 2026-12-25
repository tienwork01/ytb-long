import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
import struct
import zlib
from contextlib import closing
from unittest.mock import patch
from pathlib import Path

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont

from verify import audio, data, media, reading, report, scale
from verify.depth import depth_before_checks, depth_checks
from verify.fixture_fonts import font_path
from verify.verify import radius_timing_checks, scene_frames, sync_checks, text_timing_checks, verify_episode, verify_scene
from verify.text_pixels import final_text_checks, text_measure


def write_png(path, frame):
    height, width = frame.shape[:2]
    def chunk(kind, payload):
        return struct.pack('>I', len(payload)) + kind + payload + struct.pack('>I', zlib.crc32(kind + payload))
    rows = b''.join(b'\0' + frame[row].tobytes() for row in range(height))
    path.write_bytes(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)) +
                     chunk(b'IDAT', zlib.compress(rows)) + chunk(b'IEND', b''))


class VerifierTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(dir=Path(__file__).parent)
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)

    def check_pair(self, good, bad, name):
        positive = next(row for row in good if row[0] == name)
        negative = next(row for row in bad if row[0] == name)
        self.assertTrue(positive[4], positive)
        self.assertFalse(negative[4], negative)

    def test_long_label_does_not_hide_item_or_a_cut_snout(self):
        font = ImageFont.truetype(font_path(), 42)
        label = 'GREAT WHITE BUILD'
        image = Image.new('RGB', (900, 220), (18, 26, 42))
        draw = ImageDraw.Draw(image)
        draw.text((20, 70), label, font=font, fill=(240, 240, 240))
        start = draw.textbbox((20, 70), label, font=font)[2] + 15
        frame = np.asarray(image).copy()
        frame[100:150, start:start + 200] = scale.COLOURS['inference']
        scene = {'kind': 'lengths', 'originX': start, 'pxPerFt': 10,
                 'texts': [{'text': label, 'at': [20, 70]}],
                 'items': [{'id': 'shark', 'fact': 'length', 'evidence': 'inference', 'lane': [60, 180]}]}
        facts = {'length': {'value': 20}}
        good = scale.length_checks(frame, scene, facts)
        self.assertTrue(next(row for row in good if row[0] == 'scale.shark')[4])
        self.assertTrue(next(row for row in good if row[0] == 'scale.shark.origin')[4])
        cut = frame.copy()
        cut[100:150, start:start + 43] = [18, 26, 42]
        self.check_pair(good, scale.length_checks(cut, scene, facts), 'scale.shark')
        self.check_pair(good, scale.length_checks(cut, scene, facts), 'scale.shark.origin')

    def test_disclosure_crop_excludes_fin_tip_and_reads_defect(self):
        font = ImageFont.truetype(font_path(), 27)

        def frame_with_label(label):
            image = Image.new('RGB', (1920, 1080), (18, 26, 42))
            draw = ImageDraw.Draw(image)
            draw.text((1460, 68), label, font=font, fill=(240, 240, 240))
            frame = np.asarray(image).copy()
            frame[115:120, 1500:1510] = scale.COLOURS['inference']
            return frame

        scene = {'disclosure': 'BOTH OUTLINES'}
        good_frame = frame_with_label('BOTH OUTLINES')
        bounds = reading.small_print_bounds(good_frame, 'disclosure')
        self.assertLess(bounds[1], 115)
        good = reading.read_checks(good_frame, scene)
        bad = reading.read_checks(frame_with_label('BOTH OUTLINEZ'), scene)
        self.check_pair(good, bad, 'text.disclosure.read')

    def test_depth_bar_length_and_pre_cue_absence(self):
        scene = {'originX': 100, 'pxPerFt': 10}
        item = {'id': 'shark', 'fact': 'length', 'lane': [20, 320],
                'depth': {'finenessFact': 'fineness', 'atFraction': .4, 'cue': 'go'}}
        facts = {'length': {'value': 50}, 'fineness': {'value': 5}}
        frame = np.full((350, 800, 3), [18, 26, 42], dtype=np.uint8)
        frame[120:226, 296:302] = scale.COLOURS['reference']
        frame[120:126, 276:322] = scale.COLOURS['reference']
        frame[220:226, 276:322] = scale.COLOURS['reference']
        good = depth_checks(frame, scene, item, facts)
        self.assertTrue(good[0][4], good)
        absent = np.full_like(frame, [18, 26, 42])
        self.check_pair(good, depth_checks(absent, scene, item, facts), 'depth.shark')
        shortened = frame.copy()
        shortened[200:226, 276:322] = [18, 26, 42]
        shortened[190:196, 276:322] = scale.COLOURS['reference']
        self.check_pair(good, depth_checks(shortened, scene, item, facts), 'depth.shark')
        self.assertTrue(depth_before_checks(absent, scene, item, facts)[0][4])
        self.assertFalse(depth_before_checks(frame, scene, item, facts)[0][4])

    def test_tilde_read_matches_approximately_equal_without_hiding_digit_changes(self):
        self.assertEqual(reading.normalize('A ~ B'), reading.normalize('A ≈ B'))
        self.assertNotEqual(reading.normalize('A ~ B 7'), reading.normalize('A ≈ B 6'))

    def test_encoded_text_reads_detect_digit_changes(self):
        font_file = font_path()

        def encoded_frame(label, position, size):
            image = Image.new('RGB', (1920, 1080), (18, 26, 42))
            draw = ImageDraw.Draw(image)
            draw.text(position, label, font=ImageFont.truetype(font_file, size), fill=(240, 240, 240))
            still = self.root / 'reading.png'
            video = self.root / 'reading.mp4'
            image.save(still)
            command = media.run_remotion('ffmpeg', ['-loglevel', 'error', '-loop', '1', '-framerate', '30',
                                                     '-i', str(still), '-t', '0.1', '-c:v', 'libx264',
                                                     '-pix_fmt', 'yuv420p', '-y', str(video)])
            subprocess.run(command, check=True, capture_output=True)
            with closing(media.frames(video, limit=1)) as decoded:
                return next(decoded)

        for expected, good_label, bad_label, position in [
            ('SPINE: 36 FT', 'SPINE: 36 FT', 'SPINE: 39 FT', (120, 200)),
            ('54 × 1.5 ≈ 80 FT', '54 × 1.5 ≈ 80 FT', '54 × 15 ≈ 80 FT', (120, 200)),
        ]:
            scene = {'texts': [{'text': expected, 'at': list(position)}]}
            good = reading.read_checks(encoded_frame(good_label, position, 60), scene)
            bad = reading.read_checks(encoded_frame(bad_label, position, 60), scene)
            self.check_pair(good, bad, 'text.0.read')

        scene = {'disclosure': 'DIVER: 6 FT'}
        good = reading.read_checks(encoded_frame('DIVER: 6 FT', (1460, 25), 27), scene)
        bad = reading.read_checks(encoded_frame('DIVER: 8 FT', (1460, 25), 27), scene)
        self.check_pair(good, bad, 'text.disclosure.read')

        credit = 'Photo: Example 2026, CC BY 4.0.\nBackground removed.'
        scene = {'credit': credit}
        good = reading.read_checks(encoded_frame(credit, (100, 950), 27), scene)
        bad = reading.read_checks(encoded_frame(credit.replace('2026', '2028'), (100, 950), 27), scene)
        self.check_pair(good, bad, 'text.credit.read')

    def test_missing_ocr_engine_is_inconclusive(self):
        frame = np.zeros((1080, 1920, 3), dtype=np.uint8)
        scene = {'texts': [{'text': '36 FT', 'at': [100, 100]}]}
        with patch('tesserocr.PyTessBaseAPI', side_effect=RuntimeError('missing tessdata')):
            check = reading.read_checks(frame, scene)[0]
        self.assertEqual(report.result(*check).status, 'INCONCLUSIVE')

    def test_a_column_placeholders_and_reference_exemptions(self):
        frame = np.full((180, 320, 3), 20, dtype=np.uint8)
        scene = {'kind': 'lengths', 'originX': 20, 'pxPerFt': 10,
                 'texts': [{'text': 'SCALE', 'at': [200, 15]}],
                 'marks': [{'fromFact': 'a', 'toFact': 'b', 'y': 105}],
                 'items': [{'id': 'outer', 'fact': 'b', 'evidence': 'inference', 'lane': [40, 140]},
                           {'id': 'column', 'shape': 'column', 'fact': 'a', 'evidence': 'fossil', 'lane': [75, 95]},
                           {'id': 'reference', 'fact': 'r', 'evidence': 'reference', 'lane': [145, 170]}]}
        facts = {'a': {'value': 8}, 'b': {'value': 12}, 'r': {'value': 4}}
        frame[50:53, 20:140:8] = scale.COLOURS['inference']
        frame[50:53, 21:24] = scale.COLOURS['inference']
        frame[80:90, 20:100] = scale.COLOURS['fossil']
        frame[83:86, 30:100:8] = scale.COLOURS['inference']
        frame[150:160, 20:60] = scale.COLOURS['reference']
        frame[20:45, 200:260] = scale.COLOURS['reference']
        frame[102:109, 100:140] = scale.COLOURS['reference']
        good = scale.length_checks(frame, scene, facts)
        for name in ('lane.outer', 'lane.reference'):
            self.assertTrue(next(row for row in good if row[0] == name)[4], name)
        bad = frame.copy()
        bad[140:144, 150:180] = scale.COLOURS['inference']
        self.check_pair(good, scale.length_checks(bad, scene, facts), 'lane.outer')
        bad = frame.copy()
        bad[115:125, 160:190] = scale.COLOURS['reference']
        self.check_pair(good, scale.length_checks(bad, scene, facts), 'lane.reference')

    def test_a_column_placeholders_do_not_trigger_outer_sync(self):
        scene = {'kind': 'lengths', 'originX': 20, 'pxPerFt': 10,
                 'cues': {'go': {'word': 'go'}},
                 'items': [{'id': 'outer', 'fact': 'long', 'evidence': 'inference', 'lane': [20, 80], 'cue': 'go'},
                           {'id': 'column', 'shape': 'column', 'fact': 'short', 'evidence': 'fossil', 'lane': [40, 50]}]}
        facts = {'long': {'value': 12}, 'short': {'value': 8}}
        words = [{'text': 'go', 'start': 1, 'end': 1.2}]
        base = np.full((100, 180, 3), 20, dtype=np.uint8)
        base[42:48, 20:100] = scale.COLOURS['fossil']
        base[43:46, 30:90] = scale.COLOURS['inference']
        frames = []
        for index in range(40):
            frame = base.copy()
            if index >= 30:
                frame[25:29, 20:140] = scale.COLOURS['inference']
            frames.append(frame)
        with patch('verify.verify.frames', return_value=iter(frames)):
            good = scene_frames(self.root / 'unused.mp4', scene, facts, words, 0)
        bad = [frame.copy() for frame in frames]
        for frame in bad[:30]:
            frame[25:29, 120:140] = scale.COLOURS['inference']
        with patch('verify.verify.frames', return_value=iter(bad)):
            early = scene_frames(self.root / 'unused.mp4', scene, facts, words, 0)
        self.check_pair(sync_checks(scene, words, 0, good[3]), sync_checks(scene, words, 0, early[3]), 'sync.outer')

    def test_b_curved_dash_components(self):
        frame = np.full((180, 300, 3), 20, dtype=np.uint8)
        scene = {'kind': 'lengths', 'items': [{'id': 'curve', 'evidence': 'inference', 'lane': [30, 150]}]}
        for x in range(35, 250, 24):
            y = 60 + round(16 * np.sin(x / 35))
            frame[y:y + 4, x:x + 12] = scale.COLOURS['inference']
        good = scale.style_checks(frame, scene)
        solid = frame.copy()
        solid[35:39, 35:250] = scale.COLOURS['inference']
        solid[30:150, 30:260] = 20
        solid[60:64, 35:250] = scale.COLOURS['inference']
        self.check_pair(good, scale.style_checks(solid, scene), 'style.curve.dashes')

    def test_c_faint_composite_rejects_particles(self):
        frame = np.full((130, 240, 3), [18, 26, 42], dtype=np.uint8)
        scene = {'kind': 'lengths', 'originX': 20, 'pxPerFt': 10,
                 'items': [{'id': 'f', 'fact': 'long', 'fromFact': 'short', 'evidence': 'faint', 'lane': [30, 100]}]}
        facts = {'long': {'value': 10}, 'short': {'value': 8}}
        composite = ((scale.COLOURS['inference'] + np.array([18, 26, 42])) / 2).astype(np.uint8)
        for x in range(20, 100, 12):
            frame[50:54, x:x + 7] = composite
        frame[40:42, 150:152] = [55, 110, 135]
        good = scale.length_checks(frame, scene, facts, before=True)
        bad = frame.copy()
        bad[50:54, 88:100] = [18, 26, 42]
        self.check_pair(good, scale.length_checks(bad, scene, facts, before=True), 'scale.f.before')

    def test_d_anti_alias_fragments_do_not_overlap(self):
        frame = np.full((130, 240, 3), 20, dtype=np.uint8)
        scene = {'kind': 'lengths', 'texts': [{'text': 'ABC', 'at': [20, 20]}]}
        frame[30:78, 30:100] = 240
        frame[45:47, 105:125:5] = scale.COLOURS['fossil']
        good = final_text_checks(frame, scene)
        bad = frame.copy()
        bad[82:90, 96:110] = scale.COLOURS['fossil']
        self.check_pair(good, final_text_checks(bad, scene), 'text.0.overlap')

    def test_text_box_stops_at_letter_gap_and_overlap_is_lengths_only(self):
        frame = np.full((180, 900, 3), 20, dtype=np.uint8)
        scene = {'kind': 'lengths', 'texts': [{'text': '× 2 = 23 CM (9 IN)', 'at': [80, 30]}]}
        for x in range(90, 500, 55):
            frame[45:93, x:x + 27] = 240
        frame[35:110, 620:850] = scale.COLOURS['fossil']
        good = final_text_checks(frame, scene)
        self.assertTrue(next(row for row in good if row[0] == 'text.0.contrast')[4])
        self.assertTrue(next(row for row in good if row[0] == 'text.0.overlap')[4])
        overlapped = frame.copy()
        overlapped[96:101, 470:490] = scale.COLOURS['fossil']
        self.check_pair(good, final_text_checks(overlapped, scene), 'text.0.overlap')
        pale = frame.copy()
        pale[38:101, 80:510] = 170
        for x in range(90, 500, 55):
            pale[45:93, x:x + 27] = 240
        self.check_pair(good, final_text_checks(pale, scene), 'text.0.contrast')
        radius_scene = dict(scene, kind='radius')
        self.assertNotIn('text.0.overlap', [row[0] for row in final_text_checks(overlapped, radius_scene)])

    def test_e_radius_photo_colours_are_ignored(self):
        centre = [110, 100]
        scene = {'centre': centre, 'pxPerMm': 2, 'radiusFact': 'r'}
        facts = {'r': {'value': 30}}
        before = np.full((210, 230, 3), 25, dtype=np.uint8)
        before[100, 110:191] = scale.COLOURS['fossil']
        before[20:23, 30:150] = scale.COLOURS['inference']
        final = before.copy()
        for angle in np.linspace(0, 2 * np.pi, 1440):
            if int(angle * 10) % 4 == 0:
                continue
            x = round(110 + 60 * np.cos(angle))
            y = round(100 + 60 * np.sin(angle))
            final[y, x] = scale.COLOURS['inference']
        final[98:103, 110:171] = scale.COLOURS['fossil']
        good = scale.radius_checks(final, scene, facts, before)
        bad = final.copy()
        bad[98:103, 151:171] = before[98:103, 151:171]
        self.check_pair(good, scale.radius_checks(bad, scene, facts, before), 'radius.line')

    def test_h264_large_dashed_circle_keeps_gaps(self):
        centre = [500, 500]
        scene = {'centre': centre, 'pxPerMm': 2, 'radiusFact': 'r'}
        facts = {'r': {'value': 190}}

        def encode_circle(name, dashed):
            frame = np.full((1000, 1000, 3), 20, dtype=np.uint8)
            frame[498:502, 500:881] = scale.COLOURS['fossil']
            for angle in np.linspace(0, 2 * np.pi, 12000, endpoint=False):
                if dashed and (angle * 72 / (2 * np.pi)) % 1 >= .6:
                    continue
                x = round(500 + 380 * np.cos(angle))
                y = round(500 + 380 * np.sin(angle))
                frame[y - 2:y + 3, x - 2:x + 3] = scale.COLOURS['inference']
            image = self.root / f'{name}.png'
            video = self.root / f'{name}.mp4'
            write_png(image, frame)
            command = media.run_remotion('ffmpeg', ['-loglevel', 'error', '-loop', '1', '-framerate', '30',
                                                    '-i', str(image), '-frames:v', '1', '-c:v', 'libx264',
                                                    '-pix_fmt', 'yuv420p', str(video)])
            subprocess.run(command, check=True, capture_output=True, text=True, encoding='utf-8')
            with closing(media.frames(video, 1000, 1000, limit=1)) as decoded:
                return next(decoded)

        good = scale.radius_checks(encode_circle('dashed', True), scene, facts)
        bad = scale.radius_checks(encode_circle('solid', False), scene, facts)
        self.check_pair(good, bad, 'radius.dashes')

    def test_faint_without_inference_uses_nominal_colour(self):
        scene = {'kind': 'lengths', 'items': [{'id': 'f', 'evidence': 'faint', 'lane': [30, 90]}]}

        def strokes(background):
            frame = np.full((120, 240, 3), background, dtype=np.uint8)
            colour = ((np.asarray(background) + scale.COLOURS['inference']) / 2).astype(np.uint8)
            for x in range(20, 160, 15):
                frame[50:54, x:x + 8] = colour
            return frame

        good = scale.style_checks(strokes([18, 26, 42]), scene)
        bad = scale.style_checks(strokes([90, 120, 160]), scene)
        self.check_pair(good, bad, 'style.faint_dimness')

    def test_f_radius_text_uses_change_from_cue(self):
        scene = {'kind': 'radius', 'centre': [180, 110], 'pxPerMm': 1, 'radiusFact': 'r',
                 'texts': [{'text': 'RADIUS', 'at': [10, 30], 'cue': 'radius'}],
                 'cues': {'radius': {'word': 'go'}, 'circle': {'word': 'go'}}}
        facts = {'r': {'value': 20}}
        words = [{'text': 'go', 'start': 1, 'end': 1.2}]
        background = np.full((220, 260, 3), 20, dtype=np.uint8)
        background[45:95, 20:70] = 210
        frames = []
        for index in range(43):
            frame = background.copy()
            if index >= 30:
                frame[45:95, 72:125] = 240
            frames.append(frame)
        with patch('verify.verify.frames', return_value=iter(frames)):
            good = scene_frames(self.root / 'unused.mp4', scene, facts, words, 0)
        self.assertEqual(good[8][0], 1)
        bad = frames.copy()
        bad[0] = bad[30].copy()
        bad = [bad[0].copy() for _ in bad]
        with patch('verify.verify.frames', return_value=iter(bad)):
            early = scene_frames(self.root / 'unused.mp4', scene, facts, words, 0)
        self.check_pair(text_timing_checks(scene, words, 0, good[8], good[9], good[2]),
                        text_timing_checks(scene, words, 0, early[8], early[9], early[2]), 'text.0.cue')

    def test_container_checks(self):
        video = dict(codec_type='video', width=1920, height=1080, codec_name='h264', pix_fmt='yuv420p',
                     avg_frame_rate='30/1', r_frame_rate='30/1')
        sound = dict(codec_type='audio', codec_name='aac', sample_rate='48000')
        good = media.container_checks(dict(streams=[video, sound]), 60, 60)
        for name, change in [('resolution', {'width': 1280}), ('fps', {'avg_frame_rate': '25/1'}),
                             ('video_codec', {'codec_name': 'mpeg4'})]:
            bad_video = dict(video, **change)
            self.check_pair(good, media.container_checks(dict(streams=[bad_video, sound]), 60, 60), f'container.{name}')
        self.check_pair(good, media.container_checks(dict(streams=[video, dict(sound, sample_rate='44100')]), 60, 60), 'container.audio_codec')
        self.check_pair(good, media.container_checks(dict(streams=[video, sound]), 55, 60), 'container.frame_count')

    def test_real_mp4_decode(self):
        path = self.root / 'sample.mp4'
        for index in range(30):
            frame = np.zeros((90, 160, 3), dtype=np.uint8)
            frame[20:60, 20 + index:70 + index] = [224, 176, 104]
            write_png(self.root / f'frame-{index:03}.png', frame)
        wav = self.root / 'voice.wav'
        sf.write(wav, .1 * np.sin(2 * np.pi * 400 * np.arange(24000) / 24000), 24000)
        command = media.run_remotion('ffmpeg', ['-loglevel', 'error', '-framerate', '30',
                                                '-i', str(self.root / 'frame-%03d.png'),
                                                '-i', str(wav), '-c:v', 'libx264', '-pix_fmt', 'yuv420p',
                                                '-c:a', 'aac', '-ar', '48000', str(path)])
        completed = subprocess.run(command, capture_output=True, text=True, encoding='utf-8')
        self.assertEqual(completed.returncode, 0, completed.stderr)
        info = media.probe(path)
        self.assertEqual(info['streams'][0]['codec_name'], 'h264')
        self.assertEqual(sum(1 for _ in media.frames(path, 160, 90)), 30)
        self.assertGreater(len(audio.decode_audio(path)), 0)
        broken = self.root / 'broken.mp4'
        broken.write_bytes(path.read_bytes()[:100])
        with self.assertRaises((ValueError, StopIteration)):
            list(media.frames(broken, 160, 90))

    def test_picture_checks(self):
        good = [(i, 25.0, 12.0, 2.0) for i in range(90)]
        self.check_pair(media.picture_checks(good, 90, 1), media.picture_checks(good[:20] + [(20, 0, 0, 2)] + good[21:], 90, 1), 'picture.content')
        jumping = list(good)
        jumping[40] = (40, 25, 12, 80)
        self.check_pair(media.picture_checks(good, 90, 1), media.picture_checks(jumping, 90, 1), 'picture.jump')
        frozen = list(good)
        frozen[10:89] = [(i, 25, 12, 0) for i in range(10, 89)]
        self.check_pair(media.picture_checks(good, 90, 1), media.picture_checks(frozen, 90, 1), 'picture.freeze')
        self.check_pair(media.picture_checks(good, 90, 1), media.picture_checks([], 0, 1), 'container.decode')

    def test_data_and_rights(self):
        facts = {'a': {'value': 36, 'basis': 'inference', 'source': 'S1'}}
        scene = {'narration': 'It was thirty-six feet.', 'texts': [{'text': '36 FT', 'facts': ['a']}], 'cues': {'x': {'word': 'thirty-six'}}}
        words = [{'text': word, 'start': index, 'end': index + .5} for index, word in enumerate(['It', 'was', 'thirty-six', 'feet.'])]
        good = data.text_checks(scene, facts, words)
        self.check_pair(good, data.text_checks(dict(scene, narration='It was forty feet.'), facts, words), 'data.words')
        self.check_pair(good, data.text_checks(dict(scene, texts=[{'text': '35 FT', 'facts': ['a']}]), facts, words), 'data.text.0')
        self.check_pair(good, data.text_checks(scene, {'a': dict(facts['a'], source='')}, words), 'data.fact.a')
        self.assertEqual(data.cue_seconds(scene, words, .4, 'x'), 2.4)
        assets = self.root / 'public' / 'assets'
        assets.mkdir(parents=True)
        (assets / 'a.bin').write_bytes(b'asset')
        entry = {'file': 'a.bin', 'sha256': hashlib.sha256(b'asset').hexdigest(), 'licence': 'CC0',
                 'author': 'A', 'source': 'local', 'changes': 'none'}
        (assets / 'rights.json').write_text(json.dumps([entry]), encoding='utf-8')
        good = data.rights_checks(self.root)
        (assets / 'rights.json').write_text(json.dumps([dict(entry, sha256='bad')]), encoding='utf-8')
        self.check_pair(good, data.rights_checks(self.root), 'rights.a.bin')

    def test_scale_lane_and_style(self):
        frame = np.zeros((180, 320, 3), dtype=np.uint8)
        scene = {'kind': 'lengths', 'originX': 30, 'pxPerFt': 10,
                 'items': [{'id': 'a', 'fact': 'a', 'fromFact': 'b', 'evidence': 'fossil', 'lane': [50, 90]}]}
        facts = {'a': {'value': 10}, 'b': {'value': 5}}
        frame[55:75, 30:130] = scale.COLOURS['fossil']
        good = scale.length_checks(frame, scene, facts)
        short = frame.copy()
        short[:, 110:130] = 0
        self.check_pair(good, scale.length_checks(short, scene, facts), 'scale.a')
        shifted = np.roll(frame, 10, axis=1)
        self.check_pair(good, scale.length_checks(shifted, scene, facts), 'scale.a.origin')
        outside = frame.copy()
        outside[95:98, 40:60] = scale.COLOURS['fossil']
        self.check_pair(good, scale.length_checks(outside, scene, facts), 'lane.a')
        before = frame.copy()
        before[:, 80:130] = 0
        self.check_pair(scale.length_checks(before, scene, facts, before=True), scale.length_checks(frame, scene, facts, before=True), 'scale.a.before')
        filled_style = scale.style_checks(frame, scene)
        hollow = frame.copy()
        hollow[59:71, 34:126] = 0
        self.check_pair(filled_style, scale.style_checks(hollow, scene), 'style.a')
        outline_scene = dict(scene, items=[dict(scene['items'][0], evidence='inference')])
        dashed = np.zeros_like(frame)
        for x in range(30, 130, 12):
            dashed[55:58, x:x + 6] = scale.COLOURS['inference']
            dashed[72:75, x:x + 6] = scale.COLOURS['inference']
        for y in range(55, 75, 8):
            dashed[y:y + 4, 30:33] = scale.COLOURS['inference']
            dashed[y:y + 4, 127:130] = scale.COLOURS['inference']
        solid = dashed.copy()
        solid[55:58, 30:130] = scale.COLOURS['inference']
        self.check_pair(scale.style_checks(dashed, outline_scene), scale.style_checks(solid, outline_scene), 'style.a.dashes')
        faint_scene = dict(scene, items=[dict(outline_scene['items'][0], id='i'), dict(outline_scene['items'][0], id='f', evidence='faint', lane=[95, 125])])
        faint = dashed.copy()
        for x in range(30, 130, 12):
            faint[95:99, x:x + 6] = (scale.COLOURS['inference'] * .5).astype(np.uint8)
        bright = dashed.copy()
        for x in range(30, 130, 12):
            bright[95:99, x:x + 6] = (scale.COLOURS['inference'] * .8).astype(np.uint8)
        self.check_pair(scale.style_checks(faint, faint_scene), scale.style_checks(bright, faint_scene), 'style.faint_dimness')
        margin = frame.copy()
        margin[1:4, 1:4] = 255
        self.check_pair([scale.safe_margin_check(frame)], [scale.safe_margin_check(margin)], 'safe_margin')

    def test_radius_and_sync(self):
        centre = np.array([100, 90])
        scene = {'centre': centre.tolist(), 'pxPerMm': 2, 'radiusFact': 'r'}
        facts = {'r': {'value': 30}}
        def circle(radius, dashed=True):
            frame = np.zeros((180, 220, 3), dtype=np.uint8)
            for angle in np.linspace(0, 2 * np.pi, 720):
                if dashed and int(angle * 10) % 4 == 0:
                    continue
                x, y = np.rint(centre + radius * np.array([np.cos(angle), np.sin(angle)])).astype(int)
                frame[y, x] = scale.COLOURS['inference']
            return frame
        good = scale.radius_checks(circle(60), scene, facts)
        self.check_pair(good, scale.radius_checks(circle(50), scene, facts), 'radius')
        lined = circle(60)
        lined[90, 100:161] = scale.COLOURS['fossil']
        short_line = circle(60)
        short_line[90, 100:151] = scale.COLOURS['fossil']
        self.check_pair(scale.radius_checks(lined, scene, facts), scale.radius_checks(short_line, scene, facts), 'radius.line')
        shifted_scene = dict(scene, centre=[103, 90])
        self.check_pair(good, scale.radius_checks(circle(60), shifted_scene, facts), 'radius.centre')
        words = [{'text': 'now', 'start': 1, 'end': 1.3}]
        cue_scene = {'cues': {'go': {'word': 'now'}}, 'items': [{'id': 'a', 'cue': 'go'}]}
        self.check_pair(sync_checks(cue_scene, words, .4, {'a': 1.5}), sync_checks(cue_scene, words, .4, {'a': 1.0}), 'sync.a')
        timed_scene = {'cues': {'radius': {'word': 'now'}, 'circle': {'word': 'now'}}}
        timing = radius_timing_checks(timed_scene, words, .4, {'radius': 1.5, 'circle': 1.5}, 3.0)
        early = radius_timing_checks(timed_scene, words, .4, {'radius': 1.0, 'circle': 1.5}, 3.0)
        late = radius_timing_checks(timed_scene, words, .4, {'radius': 1.5, 'circle': 1.8}, 3.5)
        self.check_pair(timing, early, 'sync.radius')
        self.check_pair(timing, late, 'sync.circle')
        self.check_pair(timing, late, 'radius.complete')

    def test_audio_and_report(self):
        time = np.arange(48000) / 48000
        tone = np.column_stack([.1 * np.sin(2 * np.pi * 400 * time)] * 2)
        self.assertIsNotNone(audio.integrated_loudness(tone))
        self.assertLess(audio.true_peak(tone), -1)
        self.assertGreater(audio.true_peak(tone * 12), -1)
        self.assertLess(audio.rms_db(tone * .001), -45)
        self.assertGreater(audio.rms_db(tone), -45)
        self.assertIsNone(audio.integrated_loudness(np.zeros_like(tone)))
        self.assertEqual(report.exit_code([report.result('x', 1, 1, 0, True)]), 0)
        self.assertEqual(report.exit_code([report.result('x', 1, 0, 0, False)]), 1)
        self.assertEqual(report.exit_code([report.result('x', None, 0, 0, False)]), 2)

    def test_audio_checks_seeded_defects(self):
        wav = self.root / 'voice.wav'
        sf.write(wav, np.zeros(24000), 24000)
        narration = .15 * np.sin(2 * np.pi * 400 * np.arange(48000) / 48000)
        signal = np.zeros((120000, 2))
        signal[24000:72000] = narration[:, None]
        with patch('verify.audio.decode_audio', return_value=signal):
            rows = audio.audio_checks(self.root / 'unused.mp4', wav, .5, 1)[1]
        self.assertTrue(next(row for row in rows if row[0] == 'audio.narration')[4])
        self.assertTrue(next(row for row in rows if row[0] == 'audio.hold')[4])
        self.assertTrue(next(row for row in rows if row[0] == 'audio.true_peak')[4])
        self.assertTrue(next(row for row in rows if row[0] == 'audio.loudness')[4])
        quiet = signal.copy()
        quiet[24000:72000] = 0
        loud = signal.copy()
        loud[24000:72000] *= 12
        noisy = signal.copy()
        noisy[96000:] = .02
        for name, defect in [('audio.narration', quiet), ('audio.true_peak', loud), ('audio.hold', noisy),
                             ('audio.loudness', quiet)]:
            with patch('verify.audio.decode_audio', return_value=defect):
                bad = audio.audio_checks(self.root / 'unused.mp4', wav, .5, 1)[1]
            self.assertFalse(next(row for row in bad if row[0] == name)[4])
            if name == 'audio.narration':
                self.assertEqual(report.result(*next(row for row in bad if row[0] == name)).measured, 'absent')
        sf.write(wav, np.zeros(48000), 48000)
        with patch('verify.audio.decode_audio', return_value=signal):
            wrong_rate = audio.audio_checks(self.root / 'unused.mp4', wav, .5, 1)[1]
        self.check_pair(rows, wrong_rate, 'audio.wav')

    def test_decoded_absence_is_fail(self):
        scene = {'kind': 'lengths', 'originX': 20, 'pxPerFt': 10,
                 'items': [{'id': 'item', 'fact': 'length', 'evidence': 'inference', 'lane': [30, 90], 'cue': 'go'}],
                 'cues': {'go': {'word': 'go'}}, 'texts': [{'text': 'LABEL', 'at': [120, 20]}]}
        facts = {'length': {'value': 10}}
        words = [{'text': 'go', 'start': 1, 'end': 1.2}]
        frame = np.full((130, 320, 3), 20, dtype=np.uint8)
        for x in range(20, 120, 12):
            frame[45:49, x:x + 7] = scale.COLOURS['inference']
        frame[35:83, 130:190] = 240
        good = scale.length_checks(frame, scene, facts) + scale.style_checks(frame, scene)
        missing = frame.copy()
        missing[30:90, 20:120] = scale.COLOURS['reference']
        bad = scale.length_checks(missing, scene, facts) + scale.style_checks(missing, scene)
        for name in ('scale.item', 'style.item', 'style.item.dashes'):
            self.check_pair(good, bad, name)
            self.assertEqual(report.result(*next(row for row in bad if row[0] == name)).status, 'FAIL')
        good_sync = sync_checks(scene, words, 0, {'item': 1})
        absent_sync = sync_checks(scene, words, 0, {'item': None})
        self.check_pair(good_sync, absent_sync, 'sync.item')
        self.assertEqual(report.result(*absent_sync[0]).measured, 'absent')
        good_text = final_text_checks(frame, scene)
        missing[35:83, 130:190] = 20
        bad_text = final_text_checks(missing, scene)
        for name in ('text.0.height', 'text.0.contrast'):
            self.check_pair(good_text, bad_text, name)
            self.assertEqual(report.result(*next(row for row in bad_text if row[0] == name)).status, 'FAIL')

    def test_radius_line_ignores_disconnected_changed_fossil(self):
        centre = [450, 450]
        scene = {'centre': centre, 'pxPerMm': 1, 'radiusFact': 'r'}
        facts = {'r': {'value': 379.5}}
        before = np.full((900, 900, 3), 20, dtype=np.uint8)
        good = before.copy()
        good[448:453, 450:830] = scale.COLOURS['fossil']
        for angle in np.linspace(0, 2 * np.pi, 7200):
            if int(angle * 10) % 4:
                x = round(450 + 379.5 * np.cos(angle))
                y = round(450 + 379.5 * np.sin(angle))
                good[y, x] = scale.COLOURS['inference']
        bad = good.copy()
        bad[448:453, 780:830] = 20
        for image in (good, bad):
            image[300:306, 850:855] = scale.COLOURS['fossil']
        measured = scale.radius_checks(good, scene, facts, before)
        failed = scale.radius_checks(bad, scene, facts, before)
        self.check_pair(measured, failed, 'radius.line')
        self.assertLess(next(row[1] for row in measured if row[0] == 'radius.line'), 381)

    def test_props_freshness(self):
        episode = {'id': 'e', 'facts': {'a': {'value': 1}}}
        scene = {'id': 's', 'kind': 'lengths'}
        words = [{'text': 'go', 'start': 0, 'end': 1}]
        props = self.root / 'build' / 'e' / 'props' / 's.json'
        video = self.root / 'out' / 'e' / 's.mp4'
        props.parent.mkdir(parents=True)
        video.parent.mkdir(parents=True)
        video.write_bytes(b'video')
        self.assertEqual(report.result(*data.fresh_checks(self.root, episode, scene, words)[0]).status, 'INCONCLUSIVE')
        values = {'scene': scene, 'facts': episode['facts'], 'words': words}
        props.write_text(json.dumps(values), encoding='utf-8')
        os.utime(props, ns=(1_000_000_000, 1_000_000_000))
        os.utime(video, ns=(2_000_000_000, 2_000_000_000))
        good = data.fresh_checks(self.root, episode, scene, words)
        self.assertEqual(report.result(*good[0]).status, 'PASS')
        for key, value in [('scene', {'id': 'wrong'}), ('facts', {}), ('words', [])]:
            props.write_text(json.dumps(dict(values, **{key: value})), encoding='utf-8')
            self.assertEqual(report.result(*data.fresh_checks(self.root, episode, scene, words)[0]).status, 'FAIL')
        props.write_text(json.dumps(values), encoding='utf-8')
        os.utime(props, ns=(3_000_000_000, 3_000_000_000))
        self.assertEqual(report.result(*data.fresh_checks(self.root, episode, scene, words)[0]).status, 'FAIL')

    def test_real_mp4_without_audio_fails_narration(self):
        scene = {'id': 's', 'kind': 'film', 'narration': 'Go.', 'holdSeconds': 0, 'bodies': []}
        episode = {'id': 'e', 'leadInSeconds': 0, 'facts': {}, 'scenes': [scene]}
        output = self.root / 'out' / 'e'
        voice = self.root / 'build' / 'e' / 'voice'
        output.mkdir(parents=True)
        voice.mkdir(parents=True)
        sf.write(voice / 's.wav', .24 * np.sin(2 * np.pi * 400 * np.arange(12000) / 24000), 24000)
        (voice / 's.words.json').write_text(json.dumps([{'text': 'Go.', 'start': 0, 'end': .5}]), encoding='utf-8')
        image = self.root / 'still.png'
        frame = np.full((180, 320, 3), 20, dtype=np.uint8)
        frame[40:120, 60:200] = 180
        write_png(image, frame)

        def encode(with_audio):
            video = output / 's.mp4'
            video.unlink(missing_ok=True)
            command = ['-loglevel', 'error', '-loop', '1', '-framerate', '30', '-i', str(image)]
            if with_audio:
                command += ['-i', str(voice / 's.wav')]
            command += ['-t', '0.5', '-c:v', 'libx264', '-pix_fmt', 'yuv420p']
            if with_audio:
                command += ['-c:a', 'aac', '-ar', '48000']
            command += [str(video)]
            encoded = subprocess.run(media.run_remotion('ffmpeg', command), capture_output=True, text=True, encoding='utf-8')
            self.assertEqual(encoded.returncode, 0, encoded.stderr)
            return next(item for item in verify_scene(self.root, episode, scene) if item.check == 'audio.narration')

        self.assertEqual(encode(True).status, 'PASS')
        missing = encode(False)
        self.assertEqual(missing.status, 'FAIL')
        self.assertEqual(missing.measured, 'absent')

    def test_film_fineness_and_equal_length(self):
        body_dir = self.root / 'build' / 'bodies'
        body_dir.mkdir(parents=True)
        scene = {'bodies': [{'id': 'a', 'finenessFact': 'f'}, {'id': 'b', 'finenessFact': 'f'}]}
        facts = {'f': {'value': 5}}
        for name in ('a', 'b'):
            image = np.zeros((40, 100, 3), dtype=np.uint8)
            image[10:30, 0:100] = 255
            write_png(body_dir / f'{name}.png', image)
        good = data.film_checks(self.root, scene, facts)
        image = np.zeros((40, 100, 3), dtype=np.uint8)
        image[10:35, :] = 255
        write_png(body_dir / 'a.png', image)
        self.check_pair(good, data.film_checks(self.root, scene, facts), 'film.a')
        image = np.zeros((40, 110, 3), dtype=np.uint8)
        image[10:30, :] = 255
        write_png(body_dir / 'a.png', image)
        self.check_pair(good, data.film_checks(self.root, scene, facts), 'film.equal_length')
        write_png(body_dir / 'a.png', np.zeros((40, 100, 3), dtype=np.uint8))
        missing = data.film_checks(self.root, scene, facts)
        self.assertEqual(report.result(*next(row for row in missing if row[0] == 'film.a')).status, 'FAIL')
        self.assertEqual(next(row[1] for row in missing if row[0] == 'film.a'), 'absent')

    def test_missing_files_are_inconclusive(self):
        episodes = self.root / 'episodes'
        episodes.mkdir()
        path = episodes / 'e.json'
        path.write_text(json.dumps({'id': 'e', 'leadInSeconds': .4,
                                    'facts': {'a': {'value': 1, 'basis': 'inference', 'source': 'S1'}},
                                    'scenes': [{'id': 's', 'kind': 'lengths', 'narration': 'One.',
                                                'holdSeconds': 1, 'items': []}]}), encoding='utf-8')
        results = verify_episode(path)
        self.assertEqual(report.exit_code(results), 2)
        self.assertIn('data.fact.a', [item.check for item in results])
        self.assertTrue(all(item.status in ('PASS', 'INCONCLUSIVE') for item in results))

    def test_text_pixels_and_timing(self):
        scene = {'kind': 'lengths', 'texts': [{'text': 'TEST', 'at': [30, 30], 'cue': 'go'}],
                 'cues': {'go': {'word': 'go'}}}
        words = [{'text': 'go', 'start': 1, 'end': 1.2}]
        frame = np.full((160, 320, 3), 20, dtype=np.uint8)
        frame[40:88, 40:100] = 240
        good = final_text_checks(frame, scene)
        short = frame.copy()
        short[40:88, 40:100] = 20
        short[40:68, 40:100] = 240
        self.check_pair(good, final_text_checks(short, scene), 'text.0.height')
        pale = frame.copy()
        pale[30:110, 30:190] = 170
        pale[40:88, 40:100] = 240
        self.check_pair(good, final_text_checks(pale, scene), 'text.0.contrast')
        overlap = frame.copy()
        overlap[90:95, 40:100] = scale.COLOURS['fossil']
        self.check_pair(good, final_text_checks(overlap, scene), 'text.0.overlap')
        half = {0: text_measure(frame, scene['texts'][0])}
        good_timing = text_timing_checks(scene, words, 0, {0: 1}, half, frame)
        self.check_pair(good_timing, text_timing_checks(scene, words, 0, {0: .5}, half, frame), 'text.0.cue')
        dim = frame.copy()
        dim[40:88, 40:100] = 190
        self.check_pair(good_timing, text_timing_checks(scene, words, 0, {0: 1}, {0: text_measure(dim, scene['texts'][0])}, frame), 'text.0.opaque')

    def test_from_fact_sync_uses_growth(self):
        scene = {'kind': 'lengths', 'originX': 30, 'pxPerFt': 10,
                 'cues': {'grow': {'word': 'go'}},
                 'items': [{'id': 'a', 'fact': 'final', 'fromFact': 'initial',
                            'evidence': 'fossil', 'lane': [30, 60], 'cue': 'grow'}]}
        facts = {'initial': {'value': 2}, 'final': {'value': 3}}
        words = [{'text': 'go', 'start': 1, 'end': 1.1}]
        frames = []
        for index in range(45):
            frame = np.full((100, 120, 3), 20, dtype=np.uint8)
            frame[35:45, 30:60 if index >= 30 else 50] = scale.COLOURS['fossil']
            frames.append(frame)
        with patch('verify.verify.frames', return_value=iter(frames)):
            output = scene_frames(self.root / 'unused.mp4', scene, facts, words, 0)
        self.assertEqual(output[3]['a'], 1)
        self.check_pair(sync_checks(scene, words, 0, output[3]),
                        sync_checks(scene, words, 0, {'a': 0}), 'sync.a')

    def test_cli_real_three_scene_episode(self):
        (self.root / 'episodes').mkdir()
        (self.root / 'out' / 'e').mkdir(parents=True)
        voice_dir = self.root / 'build' / 'e' / 'voice'
        voice_dir.mkdir(parents=True)
        body_dir = self.root / 'build' / 'bodies'
        body_dir.mkdir(parents=True)
        assets = self.root / 'public' / 'assets'
        assets.mkdir(parents=True)
        (assets / 'rights.json').write_text('[]', encoding='utf-8')
        body = np.zeros((40, 100, 3), dtype=np.uint8)
        body[10:30] = 255
        write_png(body_dir / 'a.png', body)
        facts = {name: {'value': value, 'basis': 'measured', 'source': 'test'}
                 for name, value in [('length', 10), ('radius', 30), ('fineness', 5)]}
        scenes = [
            {'id': 'lengths', 'kind': 'lengths', 'narration': 'Go.', 'holdSeconds': 1,
             'originX': 200, 'pxPerFt': 10,
             'items': [{'id': 'a', 'fact': 'length', 'evidence': 'fossil', 'lane': [300, 400]}]},
            {'id': 'radius', 'kind': 'radius', 'narration': 'Go.', 'holdSeconds': 1,
             'centre': [960, 540], 'pxPerMm': 2, 'radiusFact': 'radius',
             'cues': {'radius': {'word': 'Go'}, 'circle': {'word': 'Go'}}},
            {'id': 'film', 'kind': 'film', 'narration': 'Go.', 'holdSeconds': 1,
             'bodies': [{'id': 'a', 'finenessFact': 'fineness'}]},
        ]
        episode = self.root / 'episodes' / 'e.json'
        episode.write_text(json.dumps({'id': 'e', 'leadInSeconds': 0, 'facts': facts, 'scenes': scenes}), encoding='utf-8')
        tone = .24 * np.sin(2 * np.pi * 400 * np.arange(24000) / 24000)
        for scene in scenes:
            scene_id = scene['id']
            wav = voice_dir / f'{scene_id}.wav'
            sf.write(wav, tone, 24000)
            (voice_dir / f'{scene_id}.words.json').write_text(
                json.dumps([{'text': 'Go.', 'start': 0, 'end': 1}]), encoding='utf-8')
            props = self.root / 'build' / 'e' / 'props' / f'{scene_id}.json'
            props.parent.mkdir(parents=True, exist_ok=True)
            props.write_text(json.dumps({'scene': scene, 'facts': facts,
                                         'words': [{'text': 'Go.', 'start': 0, 'end': 1}]}), encoding='utf-8')
            frame = np.full((1080, 1920, 3), 20, dtype=np.uint8)
            frame[600:700, 700:1100] = [25, 35, 65]
            if scene_id == 'lengths':
                frame[320:370, 200:300] = scale.COLOURS['fossil']
            if scene_id == 'radius':
                for angle in np.linspace(0, 2 * np.pi, 720):
                    if int(angle * 10) % 4 == 0:
                        continue
                    x = round(960 + 60 * np.cos(angle))
                    y = round(540 + 60 * np.sin(angle))
                    frame[y, x] = scale.COLOURS['inference']
                frame[538:543, 960:1021] = scale.COLOURS['fossil']
            image_path = self.root / f'{scene_id}.png'
            write_png(image_path, frame)
            output = self.root / 'out' / 'e' / f'{scene_id}.mp4'
            command = media.run_remotion('ffmpeg', ['-loglevel', 'error', '-loop', '1', '-framerate', '30',
                '-i', str(image_path), '-i', str(wav), '-af', 'apad=pad_dur=1', '-t', '2',
                '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-ar', '48000', str(output)])
            encoded = subprocess.run(command, capture_output=True, text=True, encoding='utf-8')
            self.assertEqual(encoded.returncode, 0, encoded.stderr)
        project = Path(__file__).resolve().parent.parent
        for invocation in (['-m', 'verify.verify'], ['verify/verify.py']):
            command = [sys.executable, *invocation, '--episode', str(episode)]
            completed = subprocess.run(command, cwd=project, capture_output=True, text=True, encoding='utf-8')
            self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)
        broken = json.loads(episode.read_text(encoding='utf-8'))
        broken['scenes'][0]['items'][0]['fact'] = 'radius'
        episode.write_text(json.dumps(broken), encoding='utf-8')
        completed = subprocess.run([sys.executable, '-m', 'verify.verify', '--episode', str(episode)],
                                   cwd=project, capture_output=True, text=True, encoding='utf-8')
        self.assertEqual(completed.returncode, 1, completed.stdout + completed.stderr)


if __name__ == '__main__':
    unittest.main()
