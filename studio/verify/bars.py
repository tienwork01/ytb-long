import numpy as np

from .drawing import (DEFAULT_DRAW_SECONDS, EDGE_PIXELS, Phase, Timeline, box_mask, cue_time,
                      drawing_windows, exclude_labels, fact_value, outline_thickness, pixel_width, positive,
                      print_mask, visible_boxes)
from .scale import SAFE_FRACTION, clear_small_print, extent, row_runs
from .text_pixels import TEXT_PADDING, text_region_bounds


BAR_EVIDENCE = {'reference', 'fossil', 'inference', 'faint'}
BAR_STROKE = 6
BENCHMARK_STROKE = 5
BENCHMARK_OVERHANG = 30
BENCHMARK_SECONDS = .7


def plot_value(scene, facts, key):
    left, right = scene['plot']
    value = fact_value(facts, key)
    maximum = positive(scene['max'])
    if right <= left or value > maximum:
        raise ValueError(f'bar value {value} is outside its plot scale')
    return left + value * (right - left) / maximum


def bar_phases(scene, bar, facts, timing):
    start = plot_value(scene, facts, bar['fact'])
    end = plot_value(scene, facts, bar['toFact']) if 'toFact' in bar else start
    left = start if 'toFact' in bar else scene['plot'][0]
    if left == end or left > end:
        raise ValueError('bar needs increasing, distinct endpoints')
    cue = cue_time(scene, bar, timing)
    phases = [Phase(cue, DEFAULT_DRAW_SECONDS if 'cue' in bar else 0, [left, end])]
    if 'fromFact' in bar:
        if 'cue' not in bar:
            raise ValueError('fromFact needs a cue')
        initial = plot_value(scene, facts, bar['fromFact'])
        previous = [initial, end] if 'toFact' in bar else [left, initial]
        if previous[0] >= previous[1]:
            raise ValueError('bar fromFact needs increasing, distinct endpoints')
        phases.insert(0, Phase(0, 0, previous, '.initial'))
    return phases


def endpoints_match(reading, target):
    if reading is None:
        return False
    tolerance = pixel_width(target[1] - target[0])
    return abs(reading[0] - target[0]) <= tolerance and abs(reading[1] - target[1]) <= tolerance


def dashed_box(mask, bounds):
    left, right, top, bottom = bounds
    mask = mask[top:bottom, left:right]
    height, width = mask.shape
    if min(height, width) <= BAR_STROKE:
        return False
    edges = (mask[:BAR_STROKE].any(axis=0), mask[-BAR_STROKE:].any(axis=0),
             mask[:, :BAR_STROKE].any(axis=1), mask[:, -BAR_STROKE:].any(axis=1))
    core = mask[BAR_STROKE + EDGE_PIXELS:-BAR_STROKE - EDGE_PIXELS,
                BAR_STROKE + EDGE_PIXELS:-BAR_STROKE - EDGE_PIXELS]
    gaps = [sum(end - start >= 3 for start, end in row_runs(~edge)) for edge in edges]
    gapped = sum(gaps) >= (3 if width >= 48 else 1)
    return (gapped and all(edge.mean() >= .20 for edge in edges) and
            all(edge.mean() <= .95 for edge in edges[:2]) and (not core.size or core.mean() <= .025)
            and 3 <= outline_thickness(mask) <= BAR_STROKE + EDGE_PIXELS)


def guide_ok(frame, x0, x1):
    left, right = round(x0) + 3, round(x1) - 2
    if right <= left:
        return True
    guide = print_mask(frame[:, left:right])
    runs = list(row_runs(guide.mean(axis=1) >= .90))
    return len(runs) == 1 and 1 <= int(runs[0][1] - runs[0][0]) <= 4


def axis_coverage(frame, limits, x):
    top, bottom = limits
    left, right = round(x) - 3, round(x) + 4
    region = frame[top:bottom, max(0, left):right]
    guide = print_mask(region)
    columns = np.flatnonzero(guide.mean(axis=0) >= .90)
    return len(columns) if guide.size else 0


class Benchmark:
    def __init__(self, scene, facts, timing):
        entry = scene['benchmark']
        self.x = plot_value(scene, facts, entry['fact'])
        start = cue_time(scene, entry, timing)
        self.top = min(bar['lane'][0] for bar in scene['bars']) - BENCHMARK_OVERHANG
        self.bottom = max(bar['lane'][1] for bar in scene['bars']) + BENCHMARK_OVERHANG
        self.lanes = sorted(bar['lane'] for bar in scene['bars'])
        phase = Phase(start, BENCHMARK_SECONDS if 'cue' in entry else 0, self.x, appearance=BENCHMARK_SECONDS)
        self.timeline = Timeline('bars.benchmark', [phase],
                                 (self.matches, drawing_windows(scene, timing)))

    def matches(self, reading, x):
        return reading is not None and abs(reading[0] - x) <= EDGE_PIXELS and abs(reading[1] - BENCHMARK_STROKE) <= EDGE_PIXELS

    def observe(self, frame, moment):
        top = max(0, self.top)
        bottom = min(frame.shape[0], self.bottom)
        mask = box_mask(frame[top:bottom], 'reference')
        hits = mask.sum(axis=0)
        lines = list(row_runs(hits >= .9 * (self.bottom - self.top)))
        line = min(lines, key=lambda pair: abs(sum(pair) / 2 - self.x), default=None)
        reading = [(int(line[0]) + int(line[1]) - 1) / 2, int(line[1] - line[0])] if line else None
        vertical = self.line_height(frame, line) if line else None
        partial = mask[:, max(0, round(self.x) - 2):round(self.x) + 3]
        first = reading or ([self.x, 0] if partial.size and (partial.sum(axis=0) >= 12).any()
                            and self.partial_line(frame) else None)
        self.timeline.observe(first, moment, lambda x: self.inspect(reading, vertical, x))
        return line

    def line_height(self, frame, line):
        left, right = line
        white = box_mask(frame[:, left:right], 'reference').mean(axis=1) >= .5
        middle = (self.top + self.bottom) / 2
        return next(([int(top), int(bottom)] for top, bottom in row_runs(white) if top <= middle < bottom), None)

    def partial_line(self, frame):
        near_x = slice(max(0, round(self.x) - 2), round(self.x) + 3)
        gaps = zip([max(0, self.top), *(bottom + 2 for _, bottom in self.lanes)],
                   [*(top - 2 for top, _ in self.lanes), self.bottom])
        for start, end in gaps:
            if end > start and box_mask(frame[start:end, near_x], 'reference').sum() >= 12:
                return True
        return False

    def inspect(self, reading, vertical, x):
        height_ok = vertical is not None and all(abs(actual - wanted) <= EDGE_PIXELS
                                                for actual, wanted in zip(vertical, (self.top, self.bottom)))
        return [('bars.benchmark', [*reading, *vertical] if reading and vertical else 'absent',
                 [x, BENCHMARK_STROKE, self.top, self.bottom], EDGE_PIXELS,
                 height_ok and self.matches(reading, x))]


def without_benchmark(mask, line):
    if line is not None:
        left, right = line
        if 0 < left < right < mask.shape[1]:
            mask[:, left:right] = (mask[:, left - 1] & mask[:, right])[:, None]


def bar_endpoints(bounds, line):
    if bounds is None:
        return None
    left, right = bounds[:2]
    if line is not None:
        first, last = line
        if last <= left <= last + EDGE_PIXELS:
            left = (int(first) + int(last) - 1) / 2
        if first - EDGE_PIXELS <= right <= first:
            right = (int(first) + int(last) - 1) / 2
    return [left, right]


def bar_spill(frame, bar, scene, line):
    top, bottom = bar['lane']
    height = bottom - top
    evidence = bar['evidence']
    mask = box_mask(frame, evidence)
    if evidence == 'reference':
        without_benchmark(mask, line)
    for other in scene['bars']:
        if other['evidence'] == evidence or evidence == 'faint' and other['evidence'] == 'inference':
            first, last = other['lane']
            mask[first:last] = False
    exclude_labels(mask, frame, scene)
    clear_small_print(mask, frame, scene)
    return any(x1 - x0 >= BAR_STROKE and y1 - y0 > EDGE_PIXELS and
               (not scene.get('shots') or top - height <= y1 <= top or bottom <= y0 <= bottom + height)
               for x0, x1, y0, y1, _ in visible_boxes(mask, minimum=18))


class Bar:
    def __init__(self, scene, entry, context):
        facts, timing = context
        self.scene, self.entry = scene, entry
        self.name = f"bars.{entry['id']}"
        self.range = 'toFact' in entry
        self.dashed = self.range or entry['evidence'] in ('inference', 'faint')
        self.timeline = Timeline(self.name, bar_phases(scene, entry, facts, timing),
                                 (endpoints_match, drawing_windows(scene, timing)))

    def observe(self, frame, moment, line):
        top, bottom = self.entry['lane']
        region = frame[top:bottom]
        mask = box_mask(region, self.entry['evidence'])
        if self.entry['evidence'] == 'reference':
            without_benchmark(mask, line)
        exclude_labels(mask, frame, self.scene, top)
        bounds = extent(mask) if mask.sum() >= 8 else None
        self.timeline.observe(bar_endpoints(bounds, line), moment,
                              lambda target: self.inspect(frame, mask, (bounds, line, target)))

    def inspect(self, frame, mask, measurement):
        bounds, line, target = measurement
        endpoints = bar_endpoints(bounds, line)
        top, bottom = self.entry['lane']
        tolerance = pixel_width(target[1] - target[0])
        rows = [(self.name, endpoints if endpoints else 'absent', target, tolerance,
                 endpoints_match(endpoints, target)),
                (f'{self.name}.lane', [top + bounds[2], top + bounds[3]] if bounds else 'absent',
                 [top, bottom], EDGE_PIXELS,
                 bounds is not None and bounds[2] <= EDGE_PIXELS and bottom - top - bounds[3] <= EDGE_PIXELS
                 and not bar_spill(frame, self.entry, self.scene, line))]
        rows.append(self.style_check(mask, bounds))
        if self.range:
            x0 = self.scene['plot'][0]
            guide = guide_ok(frame[top:bottom], x0, target[0]) and self.empty_lead(frame, target[0], line)
            rows.append((f'{self.name}.guide', guide, 'thin small-print guide to range start', 0, guide))
        return rows

    def empty_lead(self, frame, start, line):
        top, bottom = self.entry['lane']
        left, right = round(self.scene['plot'][0]) + 4, round(start) - EDGE_PIXELS
        if right <= left:
            return True
        region = frame[top:bottom, left:right]
        if self.scene.get('shots'):
            pale = np.logical_or.reduce([box_mask(region, evidence) for evidence in ('reference', 'fossil', 'inference')])
        else:
            pale = region.max(axis=2) >= 105
        pale &= ~print_mask(region)
        if line is not None:
            first, last = line
            pale[:, max(0, first - left - EDGE_PIXELS):max(0, last - left + EDGE_PIXELS)] = False
        for entry in self.scene.get('texts', []):
            y0, y1, x0, x1 = text_region_bounds(frame, entry)
            pale[max(0, y0 - top):max(0, y1 - top), max(0, x0 - left):max(0, x1 - left)] = False
        return not visible_boxes(pale, minimum=14)

    def style_check(self, mask, bounds):
        if not bounds:
            return (f'{self.name}.style', 'absent', 'bar', 0, False)
        left, right, top, bottom = bounds
        fill = float(mask[top:bottom, left:right].mean())
        style = 'dashed 6 px box' if self.dashed else 'solid'
        valid = dashed_box(mask, bounds) if self.dashed else fill >= .94
        return (f'{self.name}.style', round(fill, 3), style, 0, valid)


def bar_text_checks(frame, context):
    scene, entry, index = context
    top, bottom, left, right = text_region_bounds(frame, entry)
    text = (top + TEXT_PADDING, bottom - TEXT_PADDING, left + TEXT_PADDING, right - TEXT_PADDING)
    overlap = bar_text_overlap(frame, scene, text)
    height, width = frame.shape[:2]
    y_margin, x_margin = int(height * SAFE_FRACTION), int(width * SAFE_FRACTION)
    safe = y_margin <= text[0] < text[1] <= height - y_margin and x_margin <= text[2] < text[3] <= width - x_margin
    return [(f'text.{index}.overlap', overlap, 0, 0, overlap == 0),
            (f'text.{index}.safe_margin', list(text), 'letters inside 5% safe margin', 0, safe)]


def bar_text_overlap(frame, scene, text):
    text_top, text_bottom, text_left, text_right = text
    overlap = 0
    for bar in scene['bars']:
        top, bottom = bar['lane']
        height = min(bottom, text_bottom) - max(top, text_top)
        if height <= 0 or text_left >= text_right:
            continue
        region = frame[top:bottom]
        mask = box_mask(region, bar['evidence'])
        if bar['evidence'] == 'reference':
            mask &= region[:, :, 0] <= 241
        bounds = extent(mask)
        if bounds:
            overlap += height * max(0, min(text_right, bounds[1]) - max(text_left, bounds[0]))
    return overlap


class BarsDrawing:
    def __init__(self, scene, facts, timing):
        self.scene = scene
        self.bars = [Bar(scene, bar, (facts, timing)) for bar in scene['bars']]
        self.benchmark = Benchmark(scene, facts, timing) if 'benchmark' in scene else None
        self.axis_min = None
        self.background_luma = None
        self.blue_background = True

    def observe(self, frame, moment):
        line = self.benchmark.observe(frame, moment) if self.benchmark else None
        for bar in self.bars:
            bar.observe(frame, moment, line)
        limits = (min(bar.entry['lane'][0] for bar in self.bars), max(bar.entry['lane'][1] for bar in self.bars))
        axis = axis_coverage(frame, limits, self.scene['plot'][0])
        self.axis_min = axis if self.axis_min is None else min(self.axis_min, axis)
        if not self.scene.get('shots'):
            pixels = frame[::24, ::24]
            luma = float(np.median(pixels @ np.array([.2126, .7152, .0722])))
            self.background_luma = luma if self.background_luma is None else max(luma, self.background_luma)
            red, green, blue = np.median(pixels, axis=(0, 1))
            self.blue_background &= bool(blue > max(red, green))

    def checks(self):
        rows = [row for bar in self.bars for row in bar.timeline.checks()]
        if self.benchmark:
            rows.extend(self.benchmark.timeline.checks())
        rows.append(('bars.axis', self.axis_min if self.axis_min is not None else 'absent',
                     'thin small-print line at plot origin', 0, self.axis_min in (1, 2, 3, 4)))
        if not self.scene.get('shots'):
            rows.append(('bars.background', self.background_luma if self.background_luma is not None else 'absent',
                         'dark blue background, luma < 60', 0,
                         self.background_luma is not None and self.background_luma < 60 and self.blue_background))
        return rows
