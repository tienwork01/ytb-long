import numpy as np

from .drawing import box_mask, cue_time, exclude_labels, number, outline_thickness, positive
from .scale import row_runs


LEFT = 160
RIGHT = 1760
BASELINE = 560
BASELINE_DRIFT = 12
STROKE = 6
SPIKE_WIDTH = 60
SPIKE_HEIGHT = 200
SPIKE_SECONDS = .4
SPIKE_X_TOLERANCE = 8
PEN_TOLERANCE = 4
STROKE_TOLERANCE = 2


def pulse_reading(frame, scene):
    mask = box_mask(frame, 'reference')
    exclude_labels(mask, frame, scene)
    rows, columns = np.nonzero(mask)
    lower = np.full(frame.shape[1], frame.shape[0], dtype=int)
    upper = np.full(frame.shape[1], -1, dtype=int)
    np.minimum.at(lower, columns, rows)
    np.maximum.at(upper, columns, rows)
    return lower, upper, mask


def spike_windows(locations, width):
    return [(max(0, round(x) - SPIKE_X_TOLERANCE),
             min(width, round(x) + SPIKE_WIDTH + SPIKE_X_TOLERANCE,
                 round(locations[index + 1]) - SPIKE_X_TOLERANCE if index + 1 < len(locations) else width))
            for index, x in enumerate(locations)]


def spike_box(reading, window):
    lower, upper, mask = reading
    left, right = window
    low, high = lower[left:right], upper[left:right]
    excursions = (high >= 0) & ((low < BASELINE - BASELINE_DRIFT) | (high > BASELINE + BASELINE_DRIFT))
    columns = np.flatnonzero(excursions)
    if not columns.size:
        return None
    peak = SPIKE_HEIGHT / 3
    crests = sum(1 for _ in row_runs(low < BASELINE - peak))
    troughs = sum(1 for _ in row_runs(high > BASELINE + peak))
    start, stop = int(left + columns[0]), int(left + columns[-1] + 1)
    top, bottom = int(low[excursions].min()), int(high[excursions].max() + 1)
    return [start, stop - start, bottom - top, max(crests, troughs),
            outline_thickness(mask[top:bottom, start:stop])]


def spike_valid(box, x):
    return (box is not None and abs(box[0] - x) <= SPIKE_X_TOLERANCE and
            box[1] <= SPIKE_WIDTH + STROKE and box[2] >= SPIKE_HEIGHT - STROKE_TOLERANCE
            and box[3] <= 1 and 3.5 <= box[4] <= 8.5)


def pulse_baseline(reading, windows, pen):
    lower, upper, _ = reading
    eligible = np.zeros(upper.size, dtype=bool)
    eligible[LEFT + PEN_TOLERANCE:min(RIGHT, int(pen)) - PEN_TOLERANCE] = True
    for start, stop in windows:
        eligible[start:stop] = False
    missing = eligible & (upper < 0)
    outside = eligible & ((lower < BASELINE - BASELINE_DRIFT) | (upper > BASELINE + BASELINE_DRIFT)) & (upper >= 0)
    thick = eligible & (upper >= 0) & (np.abs(upper - lower + 1 - STROKE) > STROKE_TOLERANCE)
    return [max((int(end - start) for start, end in row_runs(missing)), default=0),
            int(outside.sum()), int(thick.sum())]


def trace_gaps(reading, pen):
    lower, upper, _ = reading
    stop = min(RIGHT, int(pen)) - PEN_TOLERANCE
    if stop <= LEFT + PEN_TOLERANCE:
        return 0
    low, high = lower[LEFT + PEN_TOLERANCE:stop], upper[LEFT + PEN_TOLERANCE:stop]
    breaks = (high[:-1] < low[1:] - STROKE_TOLERANCE) | (high[1:] < low[:-1] - STROKE_TOLERANCE)
    return int(breaks.sum())


class PulseDrawing:
    def __init__(self, scene, timing):
        self.scene = scene
        self.span = positive(scene['spanSeconds'])
        self.start = cue_time(scene, {'cue': scene['start']}, timing)
        self.beats = [number(beat) for beat in scene['beats']]
        if self.beats != sorted(set(self.beats)) or (self.beats and self.beats[-1] >= self.span):
            raise ValueError('pulse beats must be ordered, distinct and inside its span')
        self.locations = [LEFT + (RIGHT - LEFT) * beat / self.span for beat in self.beats]
        self.before = None
        self.pen_error = None
        self.baseline_error = None
        self.path_error = None
        self.spikes = [None] * len(self.beats)
        self.bad_spike = [None] * len(self.beats)
        self.progress = None

    def observe(self, frame, moment):
        if frame.shape[1] <= RIGHT or frame.shape[0] <= BASELINE + BASELINE_DRIFT:
            raise ValueError('frame is smaller than the pulse plot')
        reading = pulse_reading(frame, self.scene)
        columns = np.flatnonzero(reading[1] >= 0)
        if moment + 1e-8 < self.start:
            if columns.size and self.before is None:
                self.before = moment
            return
        elapsed = moment - self.start
        pen = LEFT + (RIGHT - LEFT) * min(elapsed / self.span, 1)
        self.observe_pen(columns, pen, moment)
        self.observe_trace(reading, elapsed, pen)

    def observe_pen(self, columns, pen, moment):
        self.progress = int(columns[-1]) if columns.size else None
        if self.pen_error is not None:
            return
        outside = columns.size and (columns[0] < LEFT - PEN_TOLERANCE or columns[-1] > pen + PEN_TOLERANCE)
        behind = pen - LEFT > PEN_TOLERANCE and (not columns.size or columns[-1] < pen - PEN_TOLERANCE)
        if outside or behind:
            self.pen_error = [moment, self.progress if columns.size else 'absent', round(pen, 2)]

    def observe_trace(self, reading, elapsed, pen):
        windows = spike_windows(self.locations, reading[0].size)
        active = []
        for time, window in zip(self.beats, windows):
            if elapsed + 1e-8 >= time:
                box = spike_box(reading, window)
                if box:
                    active.append((max(0, box[0] - STROKE // 2), box[0] + box[1] + STROKE // 2))
        baseline = pulse_baseline(reading, active, pen)
        if self.baseline_error is None and (baseline[0] > 2 or baseline[1] > 0 or baseline[2] > 2):
            self.baseline_error = [round(elapsed, 3), *baseline]
        gaps = trace_gaps(reading, pen)
        if self.path_error is None and gaps > 2:
            self.path_error = [round(elapsed, 3), gaps]
        for index, (beat, location, window) in enumerate(zip(self.beats, self.locations, windows)):
            if elapsed + 1e-8 >= beat + SPIKE_SECONDS:
                box = spike_box(reading, window)
                self.spikes[index] = box
                if not spike_valid(box, location) and self.bad_spike[index] is None:
                    self.bad_spike[index] = box if box is not None else 'absent'

    def checks(self):
        rows = [('pulse.before', self.before if self.before is not None else 'absent',
                 'absent before start', 0, self.before is None),
                ('pulse.pen', self.pen_error if self.pen_error is not None else self.progress or 'absent',
                 'trace ends at moving pen and reaches x 1760', PEN_TOLERANCE,
                 self.pen_error is None and self.progress is not None and abs(self.progress - RIGHT) <= PEN_TOLERANCE),
                ('pulse.baseline', self.baseline_error if self.baseline_error is not None else BASELINE,
                 'continuous 6 px trace within 12 px of baseline y 560 between beats', BASELINE_DRIFT,
                 self.baseline_error is None and self.progress is not None),
                ('pulse.continuity', self.path_error if self.path_error is not None else 'connected',
                 'connected trace', 2, self.path_error is None and self.progress is not None)]
        for index, (location, observed, defect) in enumerate(zip(self.locations, self.spikes, self.bad_spike)):
            rows.append((f'pulse.beat.{index + 1}', defect if defect is not None else observed or 'absent',
                         [round(location, 2), f'<= {SPIKE_WIDTH} px wide', f'>= {SPIKE_HEIGHT} px high', 1, STROKE],
                         [SPIKE_X_TOLERANCE, STROKE, STROKE_TOLERANCE, 0, 2.5], defect is None and observed is not None))
        return rows
