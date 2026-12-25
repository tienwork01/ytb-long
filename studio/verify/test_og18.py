import unittest

import numpy as np
from PIL import ImageDraw

from verify.overlays import prepare_drawing
from verify.scale import length_checks, style_checks
from verify.test_og22 import BACKGROUND, FACTS, INFERENCE, REFERENCE, WORDS, blank, length_scene
from verify.verify import legacy_length_scene


WIDTH = 200
FAINT = tuple((shade + tone) // 2 for shade, tone in zip(BACKGROUND, INFERENCE))


def ship_frame(width=WIDTH):
    image = blank()
    draw = ImageDraw.Draw(image)
    draw.polygon([(50, 164), (49 + width, 164), (39 + width, 184), (62, 184)], fill=REFERENCE)
    draw.rectangle((130, 60, 134, 157), fill=REFERENCE)
    draw.polygon([(140, 68), (249, 150), (140, 150)], fill=REFERENCE)
    return image


def whale_frame(evidence, dashed=False):
    image = blank()
    draw = ImageDraw.Draw(image)
    bounds = (50, 80, 249, 155)
    tone = FAINT if evidence == 'faint' else REFERENCE
    if dashed:
        for angle in range(-3, 357, 15):
            draw.arc(bounds, angle, angle + 7, fill=tone, width=5)
    else:
        draw.ellipse(bounds, fill=tone)
    return image


def shape_checks(shape, evidence, samples, **item_options):
    scene = length_scene(id=shape, shape=shape, fact='20', evidence=evidence,
                         lane=[50, 200], **item_options)
    drawing = prepare_drawing(scene, FACTS, (WORDS, 0))
    for time, image in samples:
        final = np.asarray(image)
        drawing.observe(final, time)
    legacy = legacy_length_scene(scene)
    results = drawing.checks() + length_checks(final, legacy, FACTS) + style_checks(final, legacy)
    return {row[0]: row for row in results}


class Og18LengthTests(unittest.TestCase):
    def assert_passes(self, results):
        self.assertTrue(results)
        self.assertEqual([row for row in results.values() if not row[-1]], [])

    def test_reference_ship_with_separate_hull_and_rigging(self):
        self.assert_passes(shape_checks('ship', 'reference', [(0, ship_frame())]))

    def test_short_hull_fails_even_when_sail_reaches_expected_end(self):
        results = shape_checks('ship', 'reference', [(0, ship_frame(width=194))])
        for name in ('scale.ship', 'scale.ship.settled', 'scale.ship.final'):
            self.assertEqual(results[name][1], 194, results[name])
            self.assertFalse(results[name][-1], results[name])
        self.assertTrue(results['style.ship'][-1], results['style.ship'])

    def test_ship_rigging_outside_lane_fails_containment(self):
        image = ship_frame()
        ImageDraw.Draw(image).rectangle((128, 42, 136, 60), fill=REFERENCE)
        results = shape_checks('ship', 'reference', [(0, image)])
        self.assertFalse(results['lane.ship'][-1], results['lane.ship'])
        self.assertEqual(results['lane.ship'][1], 'outside lane')
        self.assertTrue(results['scale.ship'][-1], results['scale.ship'])

    def test_reference_whale_is_one_filled_silhouette(self):
        good = whale_frame('reference')
        self.assert_passes(shape_checks('sperm-whale', 'reference', [(0, good)]))
        split = good.copy()
        ImageDraw.Draw(split).rectangle((145, 80, 150, 155), fill=BACKGROUND)
        results = shape_checks('sperm-whale', 'reference', [(0, split)])
        self.assertFalse(results['style.sperm-whale.silhouette'][-1])
        self.assertTrue(results['scale.sperm-whale'][-1])

    def test_faint_whale_passes_as_dashed_outline(self):
        self.assert_passes(shape_checks('sperm-whale', 'faint', [(0, whale_frame('faint', dashed=True))]))

    def test_faint_whale_fails_when_filled(self):
        results = shape_checks('sperm-whale', 'faint', [(0, whale_frame('faint'))])
        self.assertFalse(results['style.sperm-whale.dashes'][-1], results['style.sperm-whale.dashes'])
        self.assertTrue(results['scale.sperm-whale'][-1], results['scale.sperm-whale'])

    def test_ship_uses_existing_cue_and_settling_deadline(self):
        samples = [(0, blank()), (1, ship_frame(width=194)), (2.2, ship_frame())]
        self.assert_passes(shape_checks('ship', 'reference', samples, cue='go'))
        samples[0] = (.9, ship_frame())
        samples[2] = (2.2, ship_frame(width=194))
        results = shape_checks('ship', 'reference', samples, cue='go')
        self.assertFalse(results['scale.ship.before'][-1])
        self.assertFalse(results['scale.ship.settled'][-1])
