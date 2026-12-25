import numpy as np

from .drawing import DEFAULT_DRAW_SECONDS, Phase, Timeline, box_mask, cue_time, drawing_windows, fact_value, number, visible_boxes, whole


TALLY_EVIDENCE = {'reference', 'fossil', 'inference'}
DISC_GAP = 3


def disc_centres(boxes):
    return [(left + (right - left - 1) / 2, top + (bottom - top - 1) / 2)
            for left, right, top, bottom, _ in boxes]


def disc_shape(mask, bounds, ring):
    left, right, top, bottom, _ = bounds
    width, height = right - left, bottom - top
    if min(width, height) < 3 or abs(width - height) > max(2, .12 * max(width, height)):
        return False
    y, x = np.ogrid[:height, :width]
    radius = (width + height) / 4
    distance = np.hypot(x - (width - 1) / 2, y - (height - 1) / 2)
    disc = mask[top:bottom, left:right]
    outside = distance > radius + 1
    if outside.any() and disc[outside].sum() > max(1, .04 * disc.sum()):
        return False
    centre = distance <= max(.75, .22 * radius)
    rim = (distance >= .64 * radius) & (distance <= radius - .5)
    if ring:
        return disc[centre].mean() <= .25 and (not rim.any() or disc[rim].mean() >= .25)
    interior = distance <= radius - 1
    return disc[interior].mean() >= .85


def tally_rows(boxes, diameter):
    rows = []
    for centre in sorted(disc_centres(boxes), key=lambda point: point[1]):
        if rows and centre[1] - rows[-1][0][1] <= max(2, .15 * diameter):
            rows[-1].append(centre)
        else:
            rows.append([centre])
    return [sorted(row) for row in rows]


def grid_ok(rows, columns, diameter):
    if not rows or any(len(row) != columns for row in rows[:-1]) or len(rows[-1]) > columns:
        return False
    tolerance = max(2, .12 * diameter)
    return all(abs(x - rows[0][index][0]) <= tolerance
               for row in rows[1:] for index, (x, _) in enumerate(row))


def spacing_ok(boxes, diameter):
    if len(boxes) < 2:
        return True
    centres = np.asarray(disc_centres(boxes))
    horizontal = centres[:, None, 0] - centres[:, 0]
    vertical = centres[:, None, 1] - centres[:, 1]
    distance = np.hypot(horizontal, vertical)
    widths = np.asarray([(right - left + bottom - top) / 2 for left, right, top, bottom, _ in boxes])
    gaps = distance - (widths + widths[:, None]) / 2
    smallest = float(gaps[np.triu_indices(len(boxes), k=1)].min())
    return smallest >= DISC_GAP - min(.55, diameter * .03)


class TallyGroup:
    def __init__(self, scene, group, context):
        facts, timing = context
        self.group = group
        self.name = f"tally.{group['id']}"
        self.columns = whole(group['columns'])
        self.count = whole(fact_value(facts, group['fact']), minimum=0)
        cue = cue_time(scene, group, timing)
        seconds = number(group.get('drawSeconds', DEFAULT_DRAW_SECONDS)) if 'cue' in group else 0
        self.timeline = Timeline(self.name, [Phase(cue, seconds, self.count)],
                                 (count_matches, drawing_windows(scene, timing)))
        self.first_positions = {}
        self.final_boxes = []
        self.empty_pixels = None

    def observe(self, frame, moment):
        x, y, width, height = self.group['area']
        region = frame[y:y + height, x:x + width]
        if region.shape[:2] != (height, width):
            raise ValueError(f'{self.name} area extends beyond the decoded frame')
        mask = box_mask(region, self.group['evidence'])
        if self.count == 0:
            count = int(mask.sum())
            self.empty_pixels = count if self.empty_pixels is None else max(self.empty_pixels, count)
            return
        boxes = visible_boxes(mask, minimum=5)
        for centre in disc_centres(boxes):
            self.first_positions.setdefault(centre, moment)
        self.final_boxes = boxes
        self.timeline.observe(len(boxes) or None, moment,
                              lambda count: self.inspect(mask, boxes, (count, discs_contained(frame, self.group))))

    def inspect(self, mask, boxes, expected):
        count, contained = expected
        sizes = [max(right - left, bottom - top) for left, right, top, bottom, _ in boxes]
        diameter = float(np.median(sizes)) if sizes else 0
        ring = self.group['evidence'] == 'inference'
        rows = tally_rows(boxes, diameter)
        shapes = bool(sizes) and all(disc_shape(mask, box, ring) for box in boxes)
        equal = bool(sizes) and max(sizes) - min(sizes) <= max(2, .12 * diameter)
        extra = int(mask.sum()) - sum(box[4] for box in boxes)
        separated = spacing_ok(boxes, diameter)
        return [(self.name, len(boxes), count, 0, len(boxes) == count),
                (f'{self.name}.discs', sizes, 'equal separate rings' if ring else 'equal separate solid discs', 0,
                 shapes and equal and contained and extra == 0),
                (f'{self.name}.grid', [len(row) for row in rows], f'rows of {self.columns}', 0,
                 grid_ok(rows, self.columns, diameter)),
                (f'{self.name}.spacing', separated, '>= 3 px between discs', 0, separated)]

    def checks(self):
        if self.count == 0:
            return [(self.name, self.empty_pixels if self.empty_pixels is not None else 'no frame',
                     0, 0, self.empty_pixels == 0)]
        width = max((right - left for left, right, _, _, _ in self.final_boxes), default=0)
        rows = tally_rows(self.final_boxes, width)
        times = [self.first_seen(centre) for row in rows for centre in row]
        ordered = bool(times) and times == sorted(times)
        return self.timeline.checks() + [(f'{self.name}.order', times, 'top left, row by row', 0, ordered)]

    def first_seen(self, centre):
        x, y = centre
        return min(moment for (left, top), moment in self.first_positions.items()
                   if abs(left - x) <= 2 and abs(top - y) <= 2)


def discs_contained(frame, group):
    x, y, width, height = group['area']
    left, top = max(0, x - 3), max(0, y - 3)
    mask = box_mask(frame[top:y + height + 3, left:x + width + 3], group['evidence'])
    x, y = x - left, y - top
    for start, stop, first, last, _ in visible_boxes(mask, minimum=5):
        contained = x <= start < stop <= x + width and y <= first < last <= y + height
        intersects = start < x + width and stop > x and first < y + height and last > y
        if not contained and intersects:
            return False
    return True


def count_matches(reading, expected):
    return reading == expected
