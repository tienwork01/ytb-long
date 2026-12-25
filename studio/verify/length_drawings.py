import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from .drawing import (DEFAULT_DRAW_SECONDS, Phase, Timeline, box_mask, cue_time, drawing_windows, exclude_labels,
                      fact_value, number, outline_thickness, pixel_width, positive, visible_boxes, whole)
from .scale import clear_small_print, extent, length_bounds, measurement_mask, row_runs


GREY_SHAPES = {'whale-side', 'whale-top', 'ichthyotitan', 'perucetus'}
OG18_SHAPES = {'ship', 'sperm-whale'}
LENGTH_SHAPES = GREY_SHAPES | OG18_SHAPES | {'bone-row', 'column', 'diver', 'shark-slim', 'shark-stout'}
LENGTH_EVIDENCE = {'measured', 'reference', 'fossil', 'inference', 'faint'}
RULER_RUN = 80


def custom_style(item):
    return item.get('shape') in GREY_SHAPES | {'bone-row'} or item['evidence'] == 'measured'


def extended_length(item):
    return custom_style(item) or item.get('shape') in OG18_SHAPES or 'growth' in item or 'drawSeconds' in item


def check_length_item(item):
    if 'shape' in item and item['shape'] not in LENGTH_SHAPES:
        raise ValueError(f"unknown length shape {item['shape']!r}")
    if item['evidence'] not in LENGTH_EVIDENCE:
        raise ValueError(f"unknown length evidence {item['evidence']!r}")
    if item.get('shape') == 'bone-row':
        whole(item['count'])
        if item['evidence'] != 'fossil':
            raise ValueError('a bone-row uses fossil evidence for its first slot')
    if 'body' in item and item['body'] not in ('plain', 'spine'):
        raise ValueError(f"unknown body {item['body']!r}")


def length_phases(item, scene, facts, timing):
    scale = positive(scene['pxPerFt'])
    target = positive(fact_value(facts, item['fact'])) * scale
    start = cue_time(scene, item, timing)
    duration = number(item.get('drawSeconds', DEFAULT_DRAW_SECONDS))
    phases = [Phase(start, duration if 'cue' in item else 0, target)]
    if 'fromFact' in item:
        if 'cue' not in item:
            raise ValueError('fromFact needs a cue')
        initial = positive(fact_value(facts, item['fromFact'])) * scale
        phases.insert(0, Phase(0, 0, initial, '.initial'))
    if 'growth' in item:
        for index, step in enumerate(item['growth']):
            if 'cue' not in step:
                raise ValueError('growth needs a cue')
            width = positive(fact_value(facts, step['fact'])) * scale
            phases.append(Phase(cue_time(scene, step, timing), DEFAULT_DRAW_SECONDS, width, f'.growth.{index + 1}'))
    return phases


def occupied(mask, item):
    if mask.sum() < 8:
        return None
    bounds = length_bounds(mask, item)
    return [bounds[0], bounds[1] - bounds[0]] if bounds is not None else None


def enclosed(mask):
    closing_size = 3
    padding = closing_size // 2 + 1
    canvas = Image.fromarray(np.pad(mask.astype(np.uint8) * 255, padding))
    closed = canvas.filter(ImageFilter.MaxFilter(closing_size)).filter(ImageFilter.MinFilter(closing_size))
    ImageDraw.floodfill(closed, (0, 0), 128)
    return np.asarray(closed)[padding:-padding, padding:-padding] == 0


def outline_checks(name, mask, area):
    components = visible_boxes(mask)
    hole = enclosed(mask) if len(components) == 1 else np.zeros_like(mask)
    thickness = outline_thickness(mask)
    closed = len(components) == 1 and hole.sum() >= .08 * mask.size
    return [
        (name, len(components), 'one continuous, closed outline', 0, closed),
        (f'{name}.stroke', thickness, '6 px outline', 2.5, 3.5 <= thickness <= 8.5),
        (f'{name}.body', round(float((area & hole).sum() / max(1, hole.sum())), 3),
         'mid-grey inside outline', .35, closed and (area & hole).sum() >= .65 * hole.sum()),
    ]


def dashed_checks(name, mask, body):
    width = mask.shape[1]
    components = visible_boxes(mask, minimum=12)
    dashes = len(components) >= 6 and all(box[1] - box[0] < .8 * width for box in components)
    interior = mask[3:-3, 3:-3]
    fill = float(interior.mean()) if interior.size else 0
    grey_width = float(body.any(axis=0).mean())
    return [(name, round(fill, 3), 'dashed outline', .20, dashes and fill < .20),
            (f'{name}.body', round(float(body.mean()), 3), 'mid-grey body under outline', 0,
             grey_width >= .65 and body.mean() >= .10)]


def grey_pixels(region):
    high, low = region.max(axis=2), region.min(axis=2)
    return (low >= 75) & (high <= 230) & (high - low <= 24)


def body_spill(region, bounds):
    left, right, top, bottom = bounds
    margin = 6
    x0, y0 = max(0, left - 3 * margin), max(0, top - 3 * margin)
    x1, y1 = right + 3 * margin, bottom + 3 * margin
    grey = grey_pixels(region[y0:y1, x0:x1])
    grey[max(0, top - margin - y0):bottom + margin - y0,
         max(0, left - margin - x0):right + margin - x0] = False
    return bool(visible_boxes(grey, minimum=20))


def grey_style(name, mask, region, evidence):
    bounds = extent(mask)
    if bounds is None:
        return [(name, 'absent', 'outline and body', 0, False)]
    left, right, top, bottom = bounds
    mask = mask[top:bottom, left:right]
    grey = grey_pixels(region[top:bottom, left:right])
    spill = body_spill(region, bounds)
    fit = [(f'{name}.body_bounds', 'outside outline bounds' if spill else 'inside',
            'body inside outline bounds plus 6 px', 6, not spill)]
    if evidence in ('reference', 'measured'):
        return outline_checks(name, mask, grey) + fit
    if evidence in ('inference', 'faint'):
        return dashed_checks(name, mask, grey) + fit
    return [(name, evidence, 'measured, reference, inference or faint outline', 0, False)]


def bone_slots(masks, span, count):
    start, width = span
    edges = np.rint(start + np.arange(count + 1) * width / count).astype(int)
    solid, dashed = masks
    return [(solid[:, max(0, left):right], dashed[:, max(0, left):right])
            for left, right in zip(edges, edges[1:])]


def bone_slot_valid(slot, first):
    solid, dashed = (visible_boxes(mask) for mask in slot)
    if first:
        if len(solid) != 1 or dashed:
            return False
        left, right, top, bottom, area = solid[0]
        return right - left >= .5 * slot[0].shape[1] and area >= .40 * (right - left) * (bottom - top)
    bounds = extent(slot[1])
    if solid or len(dashed) < 2 or bounds is None:
        return False
    left, right, top, bottom = bounds
    return right - left >= .5 * slot[1].shape[1] and slot[1].sum() < .65 * (right - left) * (bottom - top)


class LengthDrawing:
    def __init__(self, scene, item, context):
        facts, timing = context
        self.scene, self.item = scene, item
        self.start = scene['originX'] + item.get('offsetFt', 0) * scene['pxPerFt']
        self.name = f"scale.{item['id']}"
        self.order_error = None
        self.all_slots_seen = False
        phases = length_phases(item, scene, facts, timing)
        self.timeline = Timeline(self.name, phases, (self.matches, drawing_windows(scene, timing)))

    def matches(self, reading, width):
        return reading is not None and abs(reading[0] - self.start) <= pixel_width(width) and abs(reading[1] - width) <= width * .015

    def observe(self, frame, moment):
        top, bottom = self.item['lane']
        region = frame[top:bottom]
        masks = self.item_masks(frame, region)
        mask = np.logical_or.reduce(masks)
        reading = occupied(mask, self.item)
        if len(masks) == 2 and not self.all_slots_seen:
            self.observe_slots(masks, moment)
        activity = reading
        if activity is None and self.item.get('shape') == 'ship' and mask.sum() >= 8:
            activity = [self.start, 0]
        if activity is None and len(masks) == 1 and custom_style(self.item) and self.unoutlined_body(frame, region):
            activity = [self.start, 0]
        self.timeline.observe(activity, moment, lambda width: self.inspect(frame, masks, (reading, width)))

    def unoutlined_body(self, frame, region):
        widest = max(phase.target for phase in self.timeline.phases)
        grey = grey_pixels(region)
        exclude_labels(grey, frame, self.scene, self.item['lane'][0])
        left, right = max(0, round(self.start)), round(self.start + widest)
        return any(x1 - x0 >= 3 and y1 - y0 >= 3
                   for x0, x1, y0, y1, _ in visible_boxes(grey[:, left:right], minimum=24))

    def item_masks(self, frame, region):
        if not custom_style(self.item):
            widest = max(phase.target for phase in self.timeline.phases)
            return [measurement_mask(frame, self.item, self.scene, self.start, widest)]
        tone = self.item['evidence']
        if tone == 'reference' and self.item.get('shape') in GREY_SHAPES:
            tone = 'measured'
        evidence = ('fossil', 'inference') if self.item.get('shape') == 'bone-row' else (tone,)
        masks = [box_mask(region, tone) for tone in evidence]
        for mask in masks:
            exclude_labels(mask, frame, self.scene, self.item['lane'][0])
        return masks

    def observe_slots(self, masks, moment):
        slots = bone_slots(masks, (self.start, self.timeline.phases[0].target), self.item['count'])
        seen = [bool(visible_boxes(solid | dashed)) for solid, dashed in slots]
        self.all_slots_seen = all(seen)
        if self.order_error is None and seen != sorted(seen, reverse=True):
            self.order_error = moment

    def inspect(self, frame, masks, measurement):
        reading, width = measurement
        name = self.name
        measured = reading[1] if reading else 'absent'
        rows = [(name, measured, width, width * .015, reading is not None and abs(measured - width) <= width * .015),
                (f'{name}.origin', reading[0] if reading else 'absent', self.start, pixel_width(width),
                 reading is not None and abs(reading[0] - self.start) <= pixel_width(width))]
        if not custom_style(self.item):
            return rows
        return rows + self.custom_checks(frame, masks, width)

    def custom_checks(self, frame, masks, width):
        item, scene = self.item, self.scene
        top, bottom = item['lane']
        name = f"style.{item['id']}"
        evidence = ('fossil', 'inference') if len(masks) == 2 else (item['evidence'],)
        spill = lane_spill(frame, item, scene, evidence)
        rows = [(f"lane.{item['id']}", spill, 'no item pixels outside lane', 0, not spill)]
        if len(masks) == 2:
            slots = bone_slots(masks, (self.start, width), item['count'])
            correct = sum(bone_slot_valid(slot, index == 0) for index, slot in enumerate(slots))
            return rows + [(f'{name}.slots', correct, item['count'], 0, correct == item['count'])]
        return rows + grey_style(name, masks[0], frame[top:bottom], item['evidence'])

    def checks(self):
        rows = self.timeline.checks()
        if self.item.get('shape') == 'bone-row':
            rows.append((f'{self.name}.slot_order', self.order_error if self.order_error is not None else 'left to right',
                         'left to right', 0, self.order_error is None))
        return rows


def masks_share_colour(item, tone):
    return (item['evidence'] == tone or item.get('shape') == 'column' or
            {item['evidence'], tone} <= {'measured', 'reference'} or
            item.get('shape') == 'bone-row' and tone == 'inference' or
            tone == 'faint' and item['evidence'] == 'inference')


def lane_spill(frame, item, scene, evidence):
    for tone in evidence:
        outside = box_mask(frame, tone)
        for other in scene['items']:
            if other is item or masks_share_colour(other, tone):
                top, bottom = other['lane']
                outside[top:bottom] = False
        exclude_labels(outside, frame, scene)
        clear_small_print(outside, frame, scene)
        if tone in ('reference', 'measured'):
            for mark in scene.get('marks', []):
                outside[max(0, mark['y'] - 25):mark['y'] + 26] = False
        if any(right - left >= 6 and bottom - top >= 3
               for left, right, top, bottom, area in visible_boxes(outside, minimum=24)):
            return True
    return False


def ruler_visible(frame, scene):
    height, width = frame.shape[:2]
    first, last = 0, height
    if 'rulerY' in scene:
        first, last = max(0, scene['rulerY'] - 16), min(height, scene['rulerY'] + 4)
    region = frame[first:last]
    high, low = region.max(axis=2), region.min(axis=2)
    pale = (low >= 92) & (high - low <= 28)
    if 'rulerY' not in scene:
        for item in scene['items']:
            top, bottom = item['lane']
            pale[top:bottom] = False
        for mark in scene.get('marks', []):
            pale[max(0, mark['y'] - 25):mark['y'] + 26] = False
    exclude_labels(pale, frame, scene, first)
    origin = int(scene['originX'])
    anchored = 'rulerY' not in scene
    rows = (list(row_runs(row)) for row in pale if not anchored or row[max(0, origin - 8):origin + 9].any())
    ticks = 0
    for runs in rows:
        if any((not anchored or abs(left - origin) <= 8) and right - left >= min(RULER_RUN, width // 4)
               for left, right in runs):
            return True
        if ruler_ticks(runs, origin):
            ticks += 1
    return ticks >= 4


def ruler_ticks(runs, origin):
    starts = [left for left, right in runs if 1 <= right - left <= 4 and left >= origin - 3]
    if len(starts) < 3 or abs(starts[0] - origin) > 3:
        return False
    gaps = np.diff(starts)
    return any(a >= 8 and abs(a - b) <= 2 for a, b in zip(gaps, gaps[1:]))
