"""Drawing rules that use studio/drawings.json: one screen box per defined step, and steady base lines."""

import json

import numpy as np

from .aviation_grid import grid_model
from .aviation_overlays import FPS, changed, half


EARLY_FRAMES = 3
SETTLE_FRAMES = 36
QUIET_LIMIT = .002
QUIET_COVERAGE = .5
PERSIST_STRIDE = 15
CHANGE_MINIMUM = .01
BASE_DEVIATION = 40
BASE_LIMIT = .02
MIN_BASE_PIXELS = 200


def drawing_definitions(root):
    path = root / 'drawings.json'
    if not path.is_file():
        return None
    with open(path, encoding='utf-8') as source:
        return json.load(source)


def box_slices(box):
    x, y, width, height = box
    return slice(max(0, y // 2), (y + height) // 2), slice(max(0, x // 2), (x + width) // 2)


class BoxStep:
    """Inside a step's box: nothing changes from the opaque frame to cue - 0.1 s; at cue + 1.2 s at least 1% of the box
    differs from the pre-step state, taken at the later of cue - 0.1 s and the opaque frame.

    Pixels inside the boxes of earlier steps are left out of the quiet test, since their motion may continue. A
    caption's box is left out from its own cue on; at least half of the step box must stay measured.
    """

    def __init__(self, box, earlier, cue, window, captions=()):
        opaque, self.end = window
        self.rows_slice, self.columns_slice = box_slices(box)
        height = self.rows_slice.stop - self.rows_slice.start
        width = self.columns_slice.stop - self.columns_slice.start
        self.quiet = np.ones((max(0, height), max(0, width)), dtype=bool)
        for other in earlier:
            rows, columns = box_slices(other)
            top, left = rows.start - self.rows_slice.start, columns.start - self.columns_slice.start
            self.quiet[max(0, top):max(0, rows.stop - self.rows_slice.start),
                       max(0, left):max(0, columns.stop - self.columns_slice.start)] = False
        self.cue, self.opaque = cue, opaque
        self.captions = [(self.local_mask(rectangle), shown - EARLY_FRAMES) for rectangle, shown in captions]
        self.coverage = 1.0
        self.reference = max(cue - EARLY_FRAMES, opaque)
        self.quiet_reference = None
        self.quiet_peak = (0.0, None)
        self.quiet_frames = 0
        self.change_reference = None
        self.end_state = None
        self.settled = cue + SETTLE_FRAMES
        self.persist = (None, None)

    def local_mask(self, rectangle):
        """A caption rectangle [x0, y0, x1, y1] in screen pixels as a mask over this box at half resolution."""
        mask = np.zeros(self.quiet.shape, dtype=bool)
        x0, y0, x1, y1 = (value // 2 for value in rectangle)
        top, left = max(0, y0 - self.rows_slice.start), max(0, x0 - self.columns_slice.start)
        mask[top:max(0, y1 - self.rows_slice.start), left:max(0, x1 - self.columns_slice.start)] = True
        return mask

    def measured(self, index):
        mask = self.quiet.copy()
        for caption, shown in self.captions:
            if index >= shown:
                mask &= ~caption
        return mask

    def observe(self, image, index):
        crop = image[self.rows_slice, self.columns_slice]
        if self.opaque <= index < self.reference:
            if self.quiet_reference is None:
                self.quiet_reference = crop
                return
            self.quiet_frames += 1
            mask = self.measured(index)
            self.coverage = min(self.coverage, float(mask.mean()) if mask.size else 0.0)
            fraction = float(changed(self.quiet_reference, crop)[mask].mean()) if mask.any() else 0.0
            if fraction > self.quiet_peak[0]:
                self.quiet_peak = (fraction, round(index / FPS, 3))
        if index == self.reference:
            self.change_reference = crop
        elif index == self.settled and self.change_reference is not None:
            self.end_state = self.difference(crop, index)
        elif (self.change_reference is not None and self.settled < index < self.end
              and ((index - self.settled) % PERSIST_STRIDE == 0 or index == self.end - 1)):
            fraction = self.difference(crop, index)
            if self.persist[0] is None or fraction < self.persist[0]:
                self.persist = (fraction, round(index / FPS, 3))

    def difference(self, crop, index):
        """Share of the box, captions shown by now left out, that differs from the pre-step state."""
        mask = np.ones(crop.shape[:2], dtype=bool)
        for caption, shown in self.captions:
            if shown <= index:
                mask &= ~caption
        return float(changed(self.change_reference, crop)[mask].mean()) if mask.any() else 0.0

    def rows(self, name):
        quiet = (f'{name}.quiet', round(self.quiet_peak[0], 4), f'<= {QUIET_LIMIT} of the box changes before cue - 0.1 s',
                 0, self.quiet_peak[0] <= QUIET_LIMIT,
                 f'{self.quiet_frames} frames compared; worst at {self.quiet_peak[1]} s' if self.quiet_frames
                 else 'shot opaque only after cue - 0.1 s: nothing to compare')
        expected = f'>= {CHANGE_MINIMUM} of the box differs at cue + 1.2 s from the pre-step state'
        if self.end_state is None:
            change = (f'{name}.changes', None, expected, 0, False,
                      'pre-step frame or cue + 1.2 s frame outside the shot')
        else:
            change = (f'{name}.changes', round(self.end_state, 4), expected, 0, self.end_state >= CHANGE_MINIMUM,
                      f'pre-step frame {self.reference}, end frame {self.settled}')
        cover = (f'{name}.quiet_coverage', round(self.coverage, 3), f'>= {QUIET_COVERAGE} of the box measured', 0,
                 self.coverage >= QUIET_COVERAGE, 'earlier step boxes and shown captions left out')
        expected = f'>= {CHANGE_MINIMUM} of the box still differs from the pre-step state until the shot ends'
        if self.persist[0] is None:
            persists = (f'{name}.persists', 'no frame after cue + 1.2 s', expected, 0, True,
                        'the shot ends at the deadline')
        else:
            persists = (f'{name}.persists', round(self.persist[0], 4), expected, 0, self.persist[0] >= CHANGE_MINIMUM,
                        f'every {PERSIST_STRIDE} frames from cue + 1.2 s and the last frame; lowest at {self.persist[1]} s')
        return [quiet, cover, change, persists]


class BaseLines:
    """Drawn pixels outside every cued step box at the opaque frame stay unchanged until the shot ends.

    A defined step without a cue is never shown, so its box belongs to the base.
    """

    def __init__(self, boxes, opaque, end, region):
        self.opaque, self.end = opaque, end
        self.region = region[::2, ::2].copy()
        for box in boxes:
            self.region[box_slices(box)] = False
        self.reference = None
        self.drawn = None
        self.peak = (0.0, None)

    def observe(self, image, index):
        if index == self.opaque:
            grid = half(grid_model((image.shape[0] * 2, image.shape[1] * 2, 3)))
            self.reference = image
            self.drawn = (np.max(np.abs(image - grid), axis=2) > BASE_DEVIATION) & self.region
        elif self.reference is not None and self.opaque < index < self.end and self.drawn.sum() >= MIN_BASE_PIXELS:
            fraction = float(changed(self.reference, image)[self.drawn].mean())
            if fraction > self.peak[0]:
                self.peak = (fraction, round(index / FPS, 3))

    def row(self, name):
        if self.drawn is None:
            return (f'{name}.base', None, 'opaque frame of the shot', 0, False)
        count = int(self.drawn.sum())
        if count < MIN_BASE_PIXELS:
            return (f'{name}.base', 'no base lines', f'>= {MIN_BASE_PIXELS} drawn pixels outside the step boxes', 0, False)
        return (f'{name}.base', round(self.peak[0], 4), f'<= {BASE_LIMIT} of base-line pixels change after the opaque frame',
                0, self.peak[0] <= BASE_LIMIT, f'{count} base pixels at half resolution; worst at {self.peak[1]} s')



PALETTE = np.array([[120, 190, 255], [255, 179, 65], [150, 215, 255]], dtype=np.float32)
PALETTE_DISTANCE = 32
PALETTE_SHARE = .9
LINE_REACH = 3
BARE_GRID = 12
MAX_LINE_WIDTH = 14
MIN_LINE_PIXELS = 500


def shifted(mask, reach, grow):
    """Grow (or with grow False, shrink) a mask by reach pixels along rows and columns."""
    result = mask.copy()
    for shift in range(1, reach + 1):
        for moved in (np.roll(mask, shift, 0), np.roll(mask, -shift, 0), np.roll(mask, shift, 1), np.roll(mask, -shift, 1)):
            result = result | moved if grow else result & moved
    return result


def run_lengths(mask):
    """For each set pixel, the length of the run of set pixels along its row."""
    padded = np.zeros((mask.shape[0], mask.shape[1] + 2), dtype=np.int32)
    padded[:, 1:-1] = mask
    edges = np.diff(padded, axis=1)
    lengths = np.zeros(mask.shape, dtype=np.int32)
    for row in np.flatnonzero(mask.any(axis=1)):
        starts, stops = np.flatnonzero(edges[row] == 1), np.flatnonzero(edges[row] == -1)
        for start, stop in zip(starts, stops):
            lengths[row, start:stop] = stop - start
    return lengths


def line_pixels(frame, region):
    """Inner pixels of lines at least 3 px wide that run beside the grid: drawn pixels whose four neighbours are drawn,
    within three pixels of bare grid, and at most 14 px thick across or along the row. Bare grid is strict, so grid
    lines seen through a translucent fill do not make the fill look like a line, and the edge of a fill is too thick
    in both directions to count."""
    deviation = np.max(np.abs(frame.astype(np.float32) - grid_model(frame.shape)), axis=2)
    drawn = (deviation > BASE_DEVIATION) & region
    bare = (deviation <= BARE_GRID) & region
    thin = np.minimum(run_lengths(drawn), run_lengths(drawn.T).T) <= MAX_LINE_WIDTH
    return shifted(drawn, 1, grow=False) & shifted(bare, LINE_REACH, grow=True) & drawn & thin


def palette_row(frame, region, name):
    """Lines, outlines and lettering at full opacity in one of the three drawing colours."""
    pixels = frame[line_pixels(frame, region)].astype(np.float32)
    expected = f'>= {PALETTE_SHARE} of line pixels within {PALETTE_DISTANCE} of a drawing colour'
    if len(pixels) < MIN_LINE_PIXELS:
        return (name, None, expected, 0, False, f'{len(pixels)} line pixels')
    distance = np.min(np.max(np.abs(pixels[:, None, :] - PALETTE[None]), axis=2), axis=1)
    share = float((distance <= PALETTE_DISTANCE).mean())
    return (name, round(share, 3), expected, 0, share >= PALETTE_SHARE, f'{len(pixels)} line pixels')
