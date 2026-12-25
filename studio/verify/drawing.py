from dataclasses import dataclass, field
from math import isfinite

import numpy as np

from .clips import clip_windows, covered
from .data import cue_seconds
from .scale import COLOURS, clear_visible_text, component_boxes


APPEARANCE_SECONDS = .25
DEFAULT_DRAW_SECONDS = 1.2
SMALL_PRINT = (188, 190, 190)
EDGE_PIXELS = 2
FAINT_SAMPLE_OFFSET = 12
MIN_MEASURED_RGB_SUM = 692


def number(value, minimum=0):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value) or value < minimum:
        raise ValueError(f'expected finite number >= {minimum}, got {value!r}')
    return value


def positive(value):
    if number(value) == 0:
        raise ValueError('expected a positive number')
    return value


def whole(value, minimum=1):
    if number(value, minimum) != int(value):
        raise ValueError(f'expected a whole number, got {value!r}')
    return int(value)


def fact_value(facts, key):
    return number(facts[key]['value'])


def cue_time(scene, entry, timing):
    words, lead_in = timing
    if 'cue' not in entry:
        return 0
    whole(scene['cues'][entry['cue']].get('nth', 1))
    time = cue_seconds(scene, words, lead_in, entry['cue'])
    if time is None:
        raise ValueError(f"spoken cue {entry['cue']!r} is missing")
    return number(time)


def box_mask(frame, evidence):
    if evidence == 'faint':
        return faint_mask(frame)
    red, green, blue = frame.transpose(2, 0, 1)
    if evidence in ('reference', 'measured'):
        mask = ((red >= 216) & (red <= 250) & (green >= 219) & (green <= 252) &
                (blue >= 222) & (blue <= 254))
        if evidence == 'measured':
            mask &= red.astype(np.int16) + green + blue >= MIN_MEASURED_RGB_SUM
        return mask
    target = COLOURS[evidence]
    return ((red >= target[0] - 34) & (red <= target[0] + 34) &
            (green >= target[1] - 34) & (green <= target[1] + 34) &
            (blue >= target[2] - 34) & (blue <= target[2] + 34))


def faint_mask(frame):
    pixels = frame.astype(np.int16)
    visible = np.zeros(frame.shape[:2], dtype=bool)
    tone = COLOURS['inference'].astype(np.int16)
    for axis in (0, 1):
        background = (np.roll(pixels, FAINT_SAMPLE_OFFSET, axis=axis) +
                      np.roll(pixels, -FAINT_SAMPLE_OFFSET, axis=axis)) // 2
        difference = np.max(np.abs(pixels - (background + tone) // 2), axis=2)
        visible |= (difference < 25) & (pixels[:, :, 1] > background[:, :, 1] + 25)
    return visible


def print_mask(frame):
    return np.max(np.abs(frame.astype(np.int16) - SMALL_PRINT), axis=2) <= 26


def visible_boxes(mask, minimum=8):
    return [box for box in component_boxes(mask) if box[4] >= minimum]


def pixel_width(expected):
    return max(EDGE_PIXELS, expected * .015)


def outline_thickness(mask):
    padded = np.pad(mask, 1)
    perimeter = sum(np.count_nonzero(np.diff(padded, axis=axis)) for axis in (0, 1))
    return round(2 * int(mask.sum()) / perimeter, 2) if perimeter else 0


def exclude_labels(mask, frame, scene, top=0):
    if scene.get('texts'):
        clear_visible_text(mask, frame, scene, top)


@dataclass
class Phase:
    start: float
    seconds: float
    target: object
    label: str = ''
    first: float | None = None
    complete: list = field(default_factory=list)
    drift: object = None
    last_reading: object = None
    appearance: float = APPEARANCE_SECONDS


class Timeline:
    def __init__(self, name, phases, timing):
        self.name = name
        self.phases = phases
        self.matches, self.windows = timing
        self.early = None
        self.active = None
        self.latest = None
        self.latest_reading = None
        for left, right in zip(phases, phases[1:]):
            simultaneous_initial = left.label == '.initial' and left.start == right.start
            if not simultaneous_initial and right.start <= left.start:
                raise ValueError(f'{name} has unordered drawing phases')

    def observe(self, reading, moment, inspect):
        while self.active != len(self.phases) - 1:
            next_index = 0 if self.active is None else self.active + 1
            if moment + 1e-8 < self.phases[next_index].start:
                break
            self.finish_previous(reading, moment, inspect)
            self.active = next_index
            if self.phases[next_index].label == '.initial' and self.phases[next_index].start == moment:
                self.observe_phase(reading, moment, inspect)
        if self.active is None:
            if reading is not None and self.early is None:
                self.early = moment
            return
        self.observe_phase(reading, moment, inspect)
        self.latest = inspect
        self.latest_reading = (self.active, reading, moment)

    def finish_previous(self, reading, moment, inspect):
        if self.active is None or self.latest_reading is None:
            return
        phase = self.phases[self.active]
        index, prior, prior_moment = self.latest_reading
        if phase.complete or index != self.active:
            return
        next_cue = self.phases[self.active + 1].start
        if moment <= next_cue + 1 / 30 and self.matches(reading, phase.target):
            phase.complete = inspect(phase.target)
            phase.last_reading = reading
        else:
            phase.complete = self.latest(phase.target)
            if self.matches(prior, phase.target):
                phase.last_reading = prior
            else:
                phase.drift = [prior_moment, prior if prior is not None else 'absent']

    def observe_phase(self, reading, moment, inspect):
        phase = self.phases[self.active]
        if phase.first is None and reading is not None:
            if self.changed(reading):
                phase.first = moment
        if moment + 1e-8 >= phase.start + phase.seconds:
            if not phase.complete:
                phase.complete = inspect(phase.target)
            if phase.drift is None and not self.matches(reading, phase.target):
                phase.drift = [moment, reading if reading is not None else 'absent']
            if self.matches(reading, phase.target):
                phase.last_reading = reading

    def changed(self, reading):
        if not self.active:
            return True
        previous = self.phases[self.active - 1]
        if previous.target == self.phases[self.active].target:
            return self.matches(reading, previous.target)
        if isinstance(previous.last_reading, list) and isinstance(reading, list):
            return any(abs(current - initial) > EDGE_PIXELS
                       for current, initial in zip(reading, previous.last_reading))
        return not self.matches(reading, previous.target)

    def checks(self):
        rows = []
        if self.phases[0].start > 0:
            rows.append((f'{self.name}.before', self.early if self.early is not None else 'absent',
                         'absent before cue', 0, self.early is None))
        for phase in self.phases:
            name = f'{self.name}{phase.label}'
            rows.extend(self.phase_checks(name, phase))
        if self.latest is not None:
            rows.extend((f'{name}.final', *values)
                        for name, *values in self.latest(self.phases[-1].target))
        return rows

    def phase_checks(self, name, phase):
        latest = phase.start
        tolerance = 0
        if phase.seconds:
            latest += min(phase.appearance, phase.seconds)
        elif phase.start > 0:
            tolerance = 1 / 30
        for start, stop in self.windows:
            if covered(latest, [(start, stop)]):
                latest = stop + .3
                tolerance = 1 / 30
        visible = phase.first is not None and phase.first <= latest + tolerance + 1e-8
        rows = [(f'{name}.cue', phase.first if phase.first is not None else 'absent',
                 latest, tolerance, visible)]
        deadline = phase.start + phase.seconds
        if phase.complete:
            rows.extend((f'{check}{phase.label}.settled', *values) for check, *values in phase.complete)
        else:
            rows.append((f'{name}.settled', 'no decoded frame at deadline', deadline, 0, False))
        rows.append((f'{name}.hold', phase.drift if phase.drift is not None else 'steady',
                     phase.target, 0, phase.drift is None and bool(phase.complete)))
        return rows


def drawing_windows(scene, timing):
    return clip_windows(scene, *timing)
