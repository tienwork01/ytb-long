import unittest

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from verify.bars import bar_text_checks
from verify.drawing import SMALL_PRINT
from verify.fixture_fonts import font_path
from verify.length_drawings import outline_checks
from verify.overlays import prepare_drawing
from verify.report import result
from verify.scale import COLOURS
from verify.shots import blue_whale_before, blue_whale_note_checks, note_words
from verify.verify import drawing_data_checks


BACKGROUND = (9, 24, 40)
REFERENCE = tuple(COLOURS['reference'])
FOSSIL = tuple(COLOURS['fossil'])
INFERENCE = tuple(COLOURS['inference'])
CUES = {word: {'word': word} for word in ('go', 'later', 'last')}
WORDS = [{'text': word, 'start': time} for word, time in zip(CUES, (1, 3, 5))]
FACTS = {str(value): {'value': value} for value in (3, 5, 6, 7, 10, 16, 20, 30, 40, 50, 60, 70, 100)}


def blank(size=(420, 250)):
    return Image.new('RGB', size, BACKGROUND)


def checks(scene, samples, words=WORDS):
    drawing = prepare_drawing(scene, FACTS, (words, 0))
    for time, image in samples:
        drawing.observe(np.asarray(image), time)
    return {row[0]: result(*row) for row in drawing.checks()}


def body_frame(width=160, style='measured', size=(420, 250)):
    image = blank(size)
    draw = ImageDraw.Draw(image)
    draw.rectangle((50, 75, 49 + width, 134), fill=(132, 133, 135))
    draw.ellipse((80, 86, 108, 114), fill=(225, 225, 225))
    if style == 'measured':
        draw.rectangle((50, 75, 49 + width, 134), outline=REFERENCE, width=6)
    elif style == 'filled':
        draw.rectangle((50, 75, 49 + width, 134), fill=REFERENCE)
    else:
        tone = REFERENCE if style == 'dashed-reference' else INFERENCE
        dash_box(draw, (50, 75, 49 + width, 134), tone)
    return image


def dash_box(draw, bounds, tone):
    left, top, right, bottom = bounds
    for x in range(left, right + 1, 14):
        end = min(x + 8, right)
        draw.rectangle((x, top, end, top + 5), fill=tone)
        draw.rectangle((x, bottom - 5, end, bottom), fill=tone)
    for y in range(top, bottom + 1, 14):
        end = min(y + 8, bottom)
        draw.rectangle((left, y, left + 5, end), fill=tone)
        draw.rectangle((right - 5, y, right, end), fill=tone)


def length_scene(**item_options):
    item = dict({'id': 'animal', 'shape': 'whale-side', 'fact': '16',
                 'evidence': 'measured', 'lane': [65, 145]}, **item_options)
    return {'kind': 'lengths', 'originX': 50, 'pxPerFt': 10, 'items': [item], 'cues': CUES}


def bone_frame(slots=(0, 1, 2), solid=FOSSIL):
    image = blank()
    draw = ImageDraw.Draw(image)
    for index in slots:
        left = 50 + index * 60
        box = (left, 80, left + 59, 119)
        if index == 0:
            draw.ellipse(box, fill=solid)
        else:
            for angle in range(0, 360, 60):
                draw.arc(box, angle - 24, angle + 24, fill=INFERENCE, width=4)
    return image


class LengthDrawingTests(unittest.TestCase):
    def test_outline_touching_all_crop_edges_measures_only_its_interior(self):
        image = Image.new('L', (100, 100))
        corners = [(49, 0), (50, 0), (99, 49), (99, 50),
                   (50, 99), (49, 99), (0, 50), (0, 49)]
        ImageDraw.Draw(image).polygon(corners, fill=1, outline=2, width=6)
        pixels = np.asarray(image)
        outline = pixels == 2
        body = pixels == 1
        for fill, expected in ((100, 1.0), (50, .5)):
            with self.subTest(fill=fill):
                grey = body.copy()
                grey[:, fill:] = False
                closed, _, coverage = outline_checks('whale', outline, grey)
                self.assertTrue(closed[4], closed)
                self.assertEqual(coverage[4], fill == 100, coverage)
                self.assertEqual(coverage[1], expected, coverage)

    def test_measured_length_body_and_continuous_outline(self):
        scene = length_scene()
        good = checks(scene, [(0, body_frame())])
        self.assertTrue(all(row.status == 'PASS' for row in good.values()), good)
        for image, check in ((body_frame(150), 'scale.animal.final'),
                             (body_frame(style='dashed-reference'), 'style.animal.final'),
                             (body_frame(style='filled'), 'style.animal.body.final')):
            with self.subTest(check=check):
                self.assertEqual(checks(scene, [(0, image)])[check].status, 'FAIL')
        spill = body_frame()
        ImageDraw.Draw(spill).rectangle((209, 94, 222, 112), fill=(132, 133, 135))
        self.assertEqual(checks(scene, [(0, spill)])['style.animal.body_bounds.final'].status, 'FAIL')

    def test_new_shapes_can_carry_grey_under_dashed_outline(self):
        for shape in ('whale-side', 'whale-top', 'ichthyotitan', 'perucetus'):
            with self.subTest(shape=shape):
                scene = length_scene(shape=shape, evidence='inference')
                image = body_frame(style='inference')
                good = checks(scene, [(0, image)])
                self.assertTrue(all(row.status == 'PASS' for row in good.values()), good)
                pixels = np.asarray(image).copy()
                pixels[pixels[:, :, 0] == 132] = BACKGROUND
                pixels[pixels[:, :, 0] == 225] = BACKGROUND
                bad = checks(scene, [(0, Image.fromarray(pixels))])
                self.assertEqual(bad['style.animal.body.final'].status, 'FAIL')

    def test_growth_holds_previous_length_and_reaches_each_fact(self):
        scene = length_scene(fact='16', fromFact='10', cue='go',
                             growth=[{'fact': '20', 'cue': 'later'}, {'fact': '30', 'cue': 'last'}])
        samples = [(0, body_frame(100)), (1, body_frame(110)), (2.2, body_frame(160)),
                   (2.9, body_frame(160)), (3, body_frame(165)), (4.2, body_frame(200)),
                   (4.9, body_frame(200)), (5, body_frame(210)), (6.2, body_frame(300))]
        good = checks(scene, samples)
        self.assertTrue(all(row.status == 'PASS' for row in good.values()), good)
        for index, width, name in ((0, 110, 'scale.animal.initial.hold'),
                                   (3, 170, 'scale.animal.hold'),
                                   (5, 180, 'scale.animal.growth.1.settled')):
            with self.subTest(check=name):
                bad = samples.copy()
                bad[index] = (samples[index][0], body_frame(width))
                self.assertEqual(checks(scene, bad)[name].status, 'FAIL')

    def test_growth_reaches_previous_fact_before_a_close_next_cue(self):
        scene = length_scene(fact='16', cue='go', growth=[{'fact': '20', 'cue': 'later'}])
        words = [dict(WORDS[0]), dict(WORDS[1], start=1.8)]
        samples = [(0, blank()), (1, body_frame(100)), (1.77, body_frame()),
                   (1.8, body_frame(170)), (3, body_frame(200))]
        good = checks(scene, samples, words)
        self.assertTrue(all(row.status == 'PASS' for row in good.values()), good)
        samples[2] = (1.77, body_frame(140))
        bad = checks(scene, samples, words)
        self.assertEqual(bad['scale.animal.settled'].status, 'FAIL')

    def test_draw_seconds_and_cue_timing(self):
        scene = length_scene(cue='go', drawSeconds=.5)
        good = [(0, blank()), (1, body_frame(100)), (1.5, body_frame()), (2.3, body_frame())]
        self.assertTrue(all(row.status == 'PASS' for row in checks(scene, good).values()))
        grey = blank()
        ImageDraw.Draw(grey).ellipse((50, 80, 100, 110), fill=(125, 125, 125))
        for index, sample, name in ((0, (.9, body_frame()), 'scale.animal.before'),
                                    (0, (.9, grey), 'scale.animal.before'),
                                    (1, (1.4, body_frame(100)), 'scale.animal.cue'),
                                    (2, (1.5, body_frame(120)), 'scale.animal.settled')):
            with self.subTest(check=name):
                bad = good.copy()
                bad[index] = sample
                self.assertEqual(checks(scene, bad)[name].status, 'FAIL')

    def test_bone_row_measures_total_width_slots_fill_and_order(self):
        scene = length_scene(shape='bone-row', evidence='fossil', fact='6', count=3, cue='go')
        scene['pxPerFt'] = 30
        samples = [(0, blank()), (1, bone_frame((0,))), (1.5, bone_frame((0, 1))), (2.2, bone_frame())]
        good = checks(scene, samples)
        self.assertTrue(all(row.status == 'PASS' for row in good.values()), good)
        for image, name in ((bone_frame((0, 2)), 'style.animal.slots.final'),
                            (bone_frame((0, 1)), 'scale.animal.final'),
                            (bone_frame(solid=INFERENCE), 'style.animal.slots.final')):
            with self.subTest(check=name):
                bad = samples[:-1] + [(2.2, image)]
                self.assertEqual(checks(scene, bad)[name].status, 'FAIL')
        wrong_order = samples[:1] + [(1, bone_frame((1,)))] + samples[2:]
        self.assertEqual(checks(scene, wrong_order)['scale.animal.slot_order'].status, 'FAIL')

    def test_hidden_ruler_detects_a_line_even_if_later_removed(self):
        scene = dict(length_scene(), hideRuler=True, rulerY=205)
        good = body_frame()
        ruler = good.copy()
        draw = ImageDraw.Draw(ruler)
        draw.line((50, 205, 355, 205), fill=SMALL_PRINT, width=2)
        ticks = good.copy()
        for x in range(50, 356, 25):
            draw.line((x, 198, x, 205), fill=SMALL_PRINT, width=2)
            ImageDraw.Draw(ticks).line((x, 198, x, 205), fill=SMALL_PRINT, width=2)
        self.assertEqual(checks(scene, [(0, good)])['lengths.ruler'].status, 'PASS')
        self.assertEqual(checks(scene, [(0, ruler), (.5, good)])['lengths.ruler'].status, 'FAIL')
        self.assertEqual(checks(scene, [(0, ticks)])['lengths.ruler'].status, 'FAIL')


def bars_scene(**options):
    scene = {'kind': 'bars', 'plot': [30, 330], 'max': 100, 'cues': CUES,
             'bars': [{'id': 'solid', 'fact': '40', 'fromFact': '20', 'cue': 'go',
                       'evidence': 'reference', 'lane': [60, 92]},
                      {'id': 'range', 'fact': '30', 'toFact': '70', 'cue': 'go',
                       'evidence': 'inference', 'lane': [120, 162]}],
             'benchmark': {'fact': '30', 'cue': 'go'}}
    return dict(scene, **options)


def bar_frame(width, overlays=(), benchmark=None):
    image = blank()
    draw = ImageDraw.Draw(image)
    draw.line((29, 60, 29, 161), fill=SMALL_PRINT)
    draw.rectangle((30, 60, 29 + width, 91), fill=REFERENCE)
    if 'range' in overlays:
        draw.line((30, 139, 120, 139), fill=SMALL_PRINT)
        dash_box(draw, (120, 120, 239, 161), INFERENCE)
    if benchmark is not None:
        draw.rectangle((benchmark - 2, 30, benchmark + 2, 191), fill=REFERENCE)
    return image


def bars_samples(final):
    return [(0, bar_frame(60)), (1, bar_frame(72, ['range'], 120)), (1.7, bar_frame(100, ['range'], 120)),
            (2.2, final)]


def single_bar_frame(tone, dashed):
    image = blank()
    draw = ImageDraw.Draw(image)
    draw.line((29, 60, 29, 101), fill=SMALL_PRINT)
    if dashed:
        dash_box(draw, (30, 60, 149, 101), tone)
    else:
        draw.rectangle((30, 60, 149, 101), fill=tone)
    return image


class BarDrawingTests(unittest.TestCase):
    def test_solid_range_and_crossing_benchmark(self):
        scene = bars_scene()
        good = bar_frame(120, ['range'], 120)
        rows = checks(scene, bars_samples(good))
        self.assertTrue(all(row.status == 'PASS' for row in rows.values()), rows)
        wrong_length = bar_frame(110, ['range'], 120)
        self.assertEqual(checks(scene, bars_samples(wrong_length))['bars.solid.final'].status, 'FAIL')
        wrong_range = good.copy()
        ImageDraw.Draw(wrong_range).rectangle((185, 121, 230, 160), fill=INFERENCE)
        self.assertEqual(checks(scene, bars_samples(wrong_range))['bars.range.style.final'].status, 'FAIL')
        missing_benchmark = bar_frame(120, ['range'])
        self.assertEqual(checks(scene, bars_samples(missing_benchmark))['bars.benchmark.final'].status, 'FAIL')

    def test_bar_absence_guide_lane_and_benchmark_deadline(self):
        scene = bars_scene()
        final = bar_frame(120, ['range'], 120)
        for index, sample, name in (
            (0, (0, bar_frame(60, ['range'], 120)), 'bars.range.before'),
            (0, (0, bar_frame(90)), 'bars.solid.initial.hold'),
            (2, (1.7, bar_frame(100, ['range'])), 'bars.benchmark.settled'),
            (2, (1.7, bar_frame(100, ['range'], 134)), 'bars.benchmark.settled'),
        ):
            with self.subTest(check=name):
                samples = bars_samples(final)
                samples[index] = sample
                self.assertEqual(checks(scene, samples)[name].status, 'FAIL')
        for area, paint, name in (
            ((31, 137, 117, 141), BACKGROUND, 'bars.range.guide.final'),
            ((55, 125, 80, 135), FOSSIL, 'bars.range.guide.final'),
            ((28, 61, 29, 161), BACKGROUND, 'bars.axis'),
            ((118, 30, 122, 42), BACKGROUND, 'bars.benchmark.final'),
            ((133, 92, 146, 99), REFERENCE, 'bars.solid.lane.final'),
            ((30, 80, 115, 91), BACKGROUND, 'bars.solid.style.final'),
        ):
            with self.subTest(check=name):
                defect = final.copy()
                ImageDraw.Draw(defect).rectangle(area, fill=paint)
                self.assertEqual(checks(scene, bars_samples(defect))[name].status, 'FAIL')

    def test_dark_blue_background_or_shots_are_allowed(self):
        images = []
        for time, image in bars_samples(bar_frame(120, ['range'], 120)):
            frame = np.asarray(image).copy()
            frame[np.all(frame == BACKGROUND, axis=2)] = (69, 57, 57)
            images.append((time, Image.fromarray(frame)))
        self.assertEqual(checks(bars_scene(), images)['bars.background'].status, 'FAIL')
        scene = bars_scene(shots=[{'file': 'assets/photo.jpg'}])
        rows = checks(scene, images)
        self.assertTrue(all(row.status == 'PASS' for row in rows.values()), rows)

    def test_bar_text_overlap_is_measured(self):
        scene = bars_scene()
        for y, expected in ((95, False), (116, True)):
            image = bar_frame(120, ['range'], 120)
            ImageDraw.Draw(image).rectangle((152, y, 170, y + 15), fill=(249, 249, 249))
            entry = {'text': 'I', 'at': [150, y]}
            rows = bar_text_checks(np.asarray(image), (scene, entry, 0))
            self.assertEqual(rows[0][4], not expected)
            self.assertTrue(rows[1][4])
        unsafe = bar_frame(120, ['range'], 120)
        ImageDraw.Draw(unsafe).rectangle((5, 40, 15, 55), fill=(249, 249, 249))
        rows = bar_text_checks(np.asarray(unsafe), (scene, {'text': 'I', 'at': [4, 40]}, 0))
        self.assertFalse(rows[1][4])

    def test_single_bars_use_evidence_style(self):
        faint = tuple((a + b) // 2 for a, b in zip(INFERENCE, BACKGROUND))
        for evidence, colour, dashed in (('fossil', FOSSIL, False), ('inference', INFERENCE, True),
                                         ('faint', faint, True)):
            with self.subTest(evidence=evidence):
                bar = {'id': 'test', 'fact': '40', 'evidence': evidence, 'lane': [60, 102]}
                scene = {'kind': 'bars', 'plot': [30, 330], 'max': 100, 'bars': [bar]}
                good = checks(scene, [(0, single_bar_frame(colour, dashed))])
                self.assertTrue(all(row.status == 'PASS' for row in good.values()), good)
                planted = checks(scene, [(0, single_bar_frame(colour, not dashed))])
                self.assertEqual(planted['bars.test.style.final'].status, 'FAIL')


def tally_scene(evidence='fossil'):
    return {'kind': 'tally', 'groups': [{'id': 'discs', 'fact': '7', 'area': [40, 50, 200, 140],
                                       'columns': 4, 'cue': 'go', 'evidence': evidence, 'drawSeconds': .6}],
            'cues': CUES}


def disc_frame(indices=range(7), style='fossil', pitch=30):
    image = blank()
    draw = ImageDraw.Draw(image)
    tone = tuple(COLOURS[style])
    for index in indices:
        x, y = 45 + index % 4 * pitch, 56 + index // 4 * 28
        box = (x, y, x + 19, y + 19)
        if style == 'inference':
            draw.ellipse(box, outline=tone, width=4)
        else:
            draw.ellipse(box, fill=tone)
    return image


class TallyDrawingTests(unittest.TestCase):
    def test_solid_discs_and_rings_count_exactly(self):
        for style in ('fossil', 'reference', 'inference'):
            with self.subTest(style=style):
                scene = tally_scene(style)
                beginning = [(0, blank()), (1, disc_frame(range(2), style))]
                good = checks(scene, beginning + [(1.6, disc_frame(style=style))])
                self.assertTrue(all(row.status == 'PASS' for row in good.values()), good)
                for count in (6, 8):
                    bad = checks(scene, beginning + [(1.6, disc_frame(range(count), style))])
                    self.assertEqual(bad['tally.discs.final'].status, 'FAIL')

    def test_disc_cues_order_grid_and_spacing(self):
        scene = tally_scene()
        final = disc_frame()
        cases = (([(.8, disc_frame(range(1))), (1.6, final)], 'tally.discs.before'),
                 ([(1.4, disc_frame(range(1))), (1.6, final)], 'tally.discs.cue'),
                 ([(1, disc_frame(range(1))), (1.6, disc_frame(range(6))), (2.2, final)], 'tally.discs.settled'),
                 ([(1, disc_frame((1,))), (1.6, final)], 'tally.discs.order'),
                 ([(1, disc_frame(range(1))), (1.6, disc_frame((0, 1, 2, 4, 5, 6, 7)))], 'tally.discs.grid.final'),
                 ([(1, disc_frame(range(1))), (1.6, disc_frame(pitch=22))], 'tally.discs.spacing.final'))
        for frames, name in cases:
            with self.subTest(check=name):
                self.assertEqual(checks(scene, frames)[name].status, 'FAIL')

    def test_disc_shape_and_extra_pixels(self):
        scene = tally_scene('inference')
        altered = disc_frame(style='inference')
        draw = ImageDraw.Draw(altered)
        draw.ellipse((45, 56, 64, 75), fill=INFERENCE)
        self.assertEqual(checks(scene, [(1, altered), (1.6, altered)])['tally.discs.discs.final'].status, 'FAIL')
        extra = disc_frame(style='inference')
        ImageDraw.Draw(extra).point((200, 130), fill=INFERENCE)
        self.assertEqual(checks(scene, [(1, extra), (1.6, extra)])['tally.discs.discs.final'].status, 'FAIL')


PULSE_SCENE = {'kind': 'pulse', 'spanSeconds': 4, 'beats': [1, 2.6], 'start': 'go', 'cues': CUES}


def pulse_frame(elapsed, first=560, defect=None):
    image = blank((1920, 1080))
    path = [(160, 560)]
    for start in (first, 1200):
        path.extend([(start, 560), (start + 11, 440), (start + 20, 670), (start + 36, 560)])
    if defect == 'baseline':
        path.extend([(1510, 560), (1550, 585), (1600, 585), (1640, 560)])
    path.append((1760, 560))
    ImageDraw.Draw(image).line(path, fill=REFERENCE, width=6, joint='curve')
    frame = np.asarray(image).copy()
    pen = min(1760, round(160 + 400 * elapsed)) if elapsed >= 0 else 0
    if defect == 'pen':
        pen += 20
    frame[:, pen + 1:] = BACKGROUND
    return Image.fromarray(frame)


def pulse_samples(first=560, defect=None):
    return [(1 + time, pulse_frame(time, first, defect)) for time in (-.1, .4, 1.4, 2.2, 3, 4)]


class PulseDrawingTests(unittest.TestCase):
    def test_spike_timing_baseline_and_pen(self):
        good = checks(PULSE_SCENE, pulse_samples())
        self.assertTrue(all(row.status == 'PASS' for row in good.values()), good)
        for frames, name in ((pulse_samples(first=650), 'pulse.beat.1'),
                             (pulse_samples(defect='pen'), 'pulse.pen'),
                             (pulse_samples(defect='baseline'), 'pulse.baseline')):
            with self.subTest(check=name):
                self.assertEqual(checks(PULSE_SCENE, frames)[name].status, 'FAIL')

    def test_trace_is_absent_before_start_and_spikes_finish_in_time(self):
        samples = pulse_samples()
        early = [(samples[0][0], pulse_frame(.2))] + samples[1:]
        self.assertEqual(checks(PULSE_SCENE, early)['pulse.before'].status, 'FAIL')
        late = samples.copy()
        frame = np.asarray(late[2][1]).copy()
        frame[:, 550:621] = BACKGROUND
        frame[557:563, 550:621] = REFERENCE
        late[2] = (late[2][0], Image.fromarray(frame))
        self.assertEqual(checks(PULSE_SCENE, late)['pulse.beat.1'].status, 'FAIL')

    def test_thick_spike_fails_with_thin_baseline(self):
        samples = pulse_samples()
        thick = samples[-1][1].copy()
        ImageDraw.Draw(thick).line([(560, 560), (571, 440), (580, 670), (596, 560)],
                                   fill=REFERENCE, width=15, joint='curve')
        samples[-1] = (samples[-1][0], thick)
        self.assertEqual(checks(PULSE_SCENE, samples)['pulse.beat.1'].status, 'FAIL')


def note_frame(message):
    image = blank((1920, 1080))
    font = ImageFont.truetype(font_path(), 27)
    ImageDraw.Draw(image).text((1450, 65), message, font=font, fill=SMALL_PRINT)
    return np.asarray(image)


def gradient_note_frame(message):
    red = np.interp(np.arange(1920), [640, 1430], [195, 10])
    row = np.stack((red, red + 18, red + 55), axis=1).astype(np.uint8)
    image = Image.fromarray(np.broadcast_to(row, (1080, 1920, 3)))
    font = ImageFont.truetype(font_path(), 27)
    ImageDraw.Draw(image).text((1825, 65), message, font=font, fill=SMALL_PRINT, anchor='ra')
    return np.asarray(image)


class WhaleNoteTests(unittest.TestCase):
    def test_shot_notes_on_a_left_bright_gradient(self):
        note = 'LIVING BLUE WHALE, CALIFORNIA'
        shot = {'file': 'assets/blue-whale-swims.mp4', 'note': note}
        cases = ((note, True), ('', False), ('LIVING FIN WHALE, CALIFORNIA', False),
                 ('LIVING BLUE WHALE, RECONSTRUCTION', False),
                 ('LIVING BLUE WHALE, ILLUSTRATION', False))
        for message, expected in cases:
            with self.subTest(message=message):
                frame = gradient_note_frame(message)
                captured = {(0, label): (frame, 0) for label in ('early', 'middle', 'end')}
                rows = blue_whale_note_checks(shot, captured, 0)
                self.assertTrue(rows[0][4], rows[0])
                for row in rows[1:]:
                    self.assertEqual(row[4], expected, row)
                    if message:
                        self.assertEqual(row[1], message, row)

    def test_shot_notes_fall_back_to_white_letters(self):
        image = Image.new('1', (1920, 1080))
        font = ImageFont.truetype(font_path(), 27)
        for message in ('RECONSTRUCTION', 'ILLUSTRATION'):
            with self.subTest(message=message):
                frame = image.copy()
                ImageDraw.Draw(frame).text((1825, 65), message, font=font, fill=1, anchor='ra')
                self.assertEqual(note_words(np.asarray(frame.convert('RGB'))), message)

    def test_living_blue_whale_read_in_footage(self):
        shot = {'file': 'assets/blue-whale-swims.mp4', 'note': 'LIVING BLUE WHALE'}
        captured = {(0, label): (note_frame(shot['note']), 0) for label in ('early', 'middle', 'end')}
        rows = blue_whale_note_checks(shot, captured, 0)
        self.assertTrue(all(row[4] for row in rows), rows)
        for message in ('LIVING FIN WHALE', 'BLUE WHALE', ''):
            with self.subTest(note=message):
                bad = captured.copy()
                bad[0, 'middle'] = (note_frame(message), 0)
                rows = {row[0]: result(*row) for row in blue_whale_note_checks(shot, bad, 0)}
                self.assertEqual(rows['shot.0.note.middle'].status, 'FAIL')
        missing = {'file': shot['file']}
        self.assertFalse(blue_whale_note_checks(missing, captured, 0)[0][4])
        self.assertTrue(blue_whale_before(1, {(1, 'before'): (note_frame(''), 0)})[4])
        self.assertFalse(blue_whale_before(1, {(1, 'before'): (note_frame(shot['note']), 0)})[4])


class DrawingDataTests(unittest.TestCase):
    def test_unknown_and_missing_drawings_fail(self):
        cases = ({'kind': 'barr'}, length_scene(shape='octopus'), length_scene(evidence='guess'),
                 length_scene(shape='bone-row', evidence='fossil'), dict(bars_scene(), bars=[]),
                 length_scene(fact='unknown'), dict(tally_scene(), groups=[]),
                 dict(PULSE_SCENE, start='unknown'), dict(PULSE_SCENE, beats=[1, 1]))
        for scene in cases:
            with self.subTest(scene=scene):
                rows = drawing_data_checks(scene, FACTS, (WORDS, 0), True)
                self.assertTrue(rows)
                self.assertEqual(result(*rows[0]).status, 'FAIL')

    def test_missing_decoded_drawing_fails(self):
        rows = checks(tally_scene(), [(0, blank()), (1.6, blank())])
        self.assertEqual(rows['tally.discs.final'].status, 'FAIL')
        rows = drawing_data_checks(tally_scene(), FACTS, (WORDS, 0), False)
        self.assertEqual(result(*rows[0]).status, 'FAIL')


if __name__ == '__main__':
    unittest.main()
