"""Measure aviation shots frame by frame: transitions, grid, contained pictures, pages, drawings and cards."""

from fractions import Fraction

import subprocess

import numpy as np
from PIL import Image

from .aviation_grid import FRAME_LINE, FRAME_LINE_WIDTH, contain_checks, contain_rectangle, file_rectangle, grid_checks, grid_model
from .aviation_overlays import (FADE_FRAMES, FPS, changed, half, overlay_mask, rectangle_mask, small_print_rows,
                                text_rectangle)
from .aviation_drawing import SETTLE_FRAMES, BaseLines, BoxStep, drawing_definitions, palette_row
from .aviation_page import PageShot, blurred
from .aviation_shots import cue_frame, resolved, shot_frames, shot_kind
from .media import probe, run_remotion
from .shots import decoded_frame, expected_picture, thumbnail


STEP_SETTLE_FRAMES = 36
EARLY_FRAMES = 3
STATIC_FRAMES = 30
STEP_FRACTION = .05
MIN_STEP_PIXELS = 50
PICTURE_MARGIN = 6
DRAWING_LINE_DEVIATION = 40
TRANSITION_LEAD = 4
FADE_BLUR = 6
EARLY_ALPHA = .15
INCOMING_CHANGE = 48
GAP_COVERED = 24
GAP_GRID = 10
GAP_LIMIT = .02
MIN_TRANSITION_PIXELS = 200
THUMB_SIZE = (180, 320)
GAP_KINDS = ('file', 'page')
STEADY_KINDS = ('card', 'drawing')
SEGMENT_DISTANCE = 24
GRID_COVERAGE = .25
DRAWING_EDGE = 3
FADE_FIRST_ALPHA = .5
FADE_MAX_ALPHA = .95
FADE_DROP = .1
FADE_DIFFERENCE = 30
MIN_FADE_PIXELS = 50
THUMB_SEGMENT_DISTANCE = 24
FADE_TILES = (4, 3)
FADE_MIDDLE = range(2, 7)
BLEND_RANGE = (.05, .95)
BLEND_DISTANCE = 24
BLEND_LIMIT = .1
FADE_TILE_SPREAD = .15
MIN_TILE_PIXELS = 30


class DrawingStep:
    def __init__(self, cue, previous, opaque, limits):
        following, end = limits
        self.cue = cue
        self.early = cue - EARLY_FRAMES
        start = opaque if previous is None else previous + STEP_SETTLE_FRAMES
        self.base_index = max(start if start < self.early else self.early - 1, opaque)
        self.after_index = cue + STEP_SETTLE_FRAMES
        stop = end - 1 if following is None else min(end - 1, following - EARLY_FRAMES - 1)
        self.static_end = min(self.after_index + STATIC_FRAMES, stop)
        self.last_index = max(self.after_index, self.static_end)
        self.base = self.after = self.motion = None
        self.history = []

    def observe(self, image, index, region):
        if index == self.base_index:
            self.base = image
        elif self.base is not None and index <= self.after_index:
            self.history.append((index, np.packbits(changed(self.base, image) & region)))
            if index == self.after_index:
                self.after = image
                self.motion = np.zeros(region.shape, dtype=bool)
        elif self.after is not None and self.after_index < index <= self.static_end:
            self.motion |= changed(self.after, image)

    def result(self, region, name):
        expected = f'>= {self.early / FPS:.3f} s (cue frame {self.cue} - {EARLY_FRAMES})'
        if self.base is None or self.after is None:
            return (name, None, expected, 0, False, 'step frames outside the shot')
        motion = self.motion if self.motion is not None else np.zeros(region.shape, dtype=bool)
        added = changed(self.base, self.after) & region & ~motion
        count = int(added.sum())
        if count < MIN_STEP_PIXELS:
            return (name, 'no static pixels added', expected, 0, True, f'{count} added pixels at half resolution')
        packed = np.packbits(added)
        for index, mask in self.history:
            overlap = int(np.unpackbits(mask & packed)[:added.size].sum())
            if overlap >= STEP_FRACTION * count:
                return (name, round(index / FPS, 3), expected, 0, index >= self.early,
                        f'{count} added pixels at half resolution; {overlap} present at frame {index}')
        return (name, 'absent', expected, 0, False, f'{count} added pixels never appeared')


class DrawingShot:
    def __init__(self, scene, index, shot, span, definition):
        self.scene, self.index, self.shot, self.name = scene, index, shot, f'shot.{index}'
        self.first, self.end = span
        opaque = self.first + (FADE_FRAMES if index else 0)
        step_cues, defined, captions = definition
        self.defined = defined
        boxes = [step['box'] for step in defined or []]
        step_cues = step_cues[:len(boxes)] if defined is not None else step_cues
        self.boxes = [None if cue is None else BoxStep(box, boxes[:position], cue, (opaque, self.end), captions)
                      for position, (box, cue) in enumerate(zip(boxes, step_cues))]
        region = ~overlay_mask(scene, shot, (1080, 1920))
        cued = [box for box, cue in zip(boxes, step_cues) if cue is not None]
        self.base = BaseLines(cued, opaque, self.end, region) if defined is not None else None
        self.start = min([self.first] + [box.reference for box in self.boxes if box is not None])
        self.steps = []
        previous = None
        for position, cue in enumerate(step_cues):
            following = step_cues[position + 1] if position + 1 < len(step_cues) else None
            self.steps.append(None if cue is None else DrawingStep(cue, previous, opaque, (following, self.end)))
            previous = cue
        self.middle = (opaque + self.end) // 2
        self.palette_samples = {opaque: 'opaque', self.middle: 'middle', self.end - 1: 'last'}
        self.changing = [(cue, cue + SETTLE_FRAMES, box) for box, cue in zip(boxes, step_cues) if cue is not None]
        self.region = None
        self.rows = []

    def observe(self, frame, index):
        if self.region is None:
            self.region = ~overlay_mask(self.scene, self.shot, frame.shape)[::2, ::2]
        if index in self.palette_samples:
            region = ~overlay_mask(self.scene, self.shot, frame.shape)
            for cue, settled, (x, y, width, height) in self.changing:
                if cue <= index <= settled:
                    region[y:y + height, x:x + width] = False
            self.rows.append(palette_row(frame, region, f'{self.name}.palette.{self.palette_samples[index]}'))
        if index == self.middle:
            self.rows.extend(small_print_rows(frame, self.shot, self.index))
            self.rows.extend(drawing_grid_rows(self.scene, self.shot, frame, self.name))
        image = None
        for step in self.steps:
            if step is not None and step.base_index <= index <= step.last_index:
                image = half(frame) if image is None else image
                step.observe(image, index, self.region)
        if self.defined is not None and self.start <= index < self.end:
            image = half(frame) if image is None else image
            if index >= self.first:
                self.base.observe(image, index)
            for box in self.boxes:
                if box is not None:
                    box.observe(image, index)

    def checks(self):
        rows = list(self.rows)
        rows.append((f'{self.name}.drawing_defined', self.shot['drawing'] if self.defined is not None else 'absent',
                     'drawing listed in drawings.json', 0, self.defined is not None))
        if self.defined is not None:
            rows.append(self.base.row(self.name))
            for position, box in enumerate(self.boxes):
                name = f'{self.name}.box.{position}'
                rows.extend(box.rows(name) if box is not None else [(name, 'unresolved cue', 'spoken cue', 0, False)])
        for position, step in enumerate(self.steps):
            name = f'{self.name}.step.{position}.early'
            if step is None:
                rows.append((name, 'unresolved cue', 'spoken cue', 0, False))
            elif self.region is None:
                rows.append((name, None, 'decoded frames', 0, False))
            else:
                rows.append(step.result(self.region, name))
        return rows


def exposed_grid(frame):
    """Pixels where nothing is drawn over the grid, kept a few pixels clear of drawn lines and their soft edges."""
    deviation = np.max(np.abs(frame.astype(np.float32) - grid_model(frame.shape)), axis=2)
    drawn = deviation > DRAWING_LINE_DEVIATION
    grown = drawn.copy()
    for shift in range(1, DRAWING_EDGE + 1):
        grown[shift:] |= drawn[:-shift]
        grown[:-shift] |= drawn[shift:]
        grown[:, shift:] |= drawn[:, :-shift]
        grown[:, :-shift] |= drawn[:, shift:]
    return ~grown


def drawing_grid_rows(scene, shot, frame, name):
    """Grid behind a drawing: drawn lines deviate strongly from the grid; the rest is exposed background and must
    be the grid over at least a quarter of the frame."""
    open_area = ~overlay_mask(scene, shot, frame.shape)
    background = open_area & exposed_grid(frame)
    coverage = float(background.sum() / max(1, open_area.sum()))
    return [(f'{name}.grid.coverage', round(coverage, 3), f'>= {GRID_COVERAGE} of the open frame is exposed grid', 0,
             coverage >= GRID_COVERAGE)] + grid_checks(frame, background, name)


class SampledShot:
    """First, middle and last opaque frames of a contain or card shot: geometry and the grid around it."""

    def __init__(self, scene, index, shot, span, source):
        self.scene, self.index, self.shot, self.name = scene, index, shot, f'shot.{index}'
        first, end = span
        opaque = first + (FADE_FRAMES if index else 0)
        self.first = first
        self.samples = {opaque: 'first', (opaque + end - 1) // 2: 'middle', end - 1: 'last'}
        self.path, self.size = source
        self.rows = []
        self.seen = set()

    def source_picture(self, index):
        if self.path is None or not self.path.is_file():
            return None
        if self.path.suffix.lower() in ('.png', '.jpg', '.jpeg'):
            with Image.open(self.path) as image:
                return image.convert('RGB')
        seconds = (index - self.first) / FPS + float(self.shot.get('startAt', 0))
        return Image.fromarray(decoded_frame(self.path, seconds))

    def observe(self, frame, index):
        label = self.samples.get(index)
        if label is None:
            return
        self.seen.add(label)
        name = f'{self.name}.{label}'
        excluded = overlay_mask(self.scene, self.shot, frame.shape)
        if shot_kind(self.shot) == 'card':
            self.rows.extend(grid_checks(frame, ~excluded, name))
            return
        rows, rectangle = contain_checks(frame, self.shot, self.size, name, self.source_picture(index))
        self.rows.extend(rows)
        line_band = (rectangle_mask(frame.shape, rectangle, 3 + PICTURE_MARGIN)
                     & ~rectangle_mask(frame.shape, rectangle, -PICTURE_MARGIN))
        picture = (rectangle_mask(frame.shape, file_rectangle(rectangle, self.size), PICTURE_MARGIN)
                   if self.size else rectangle_mask(frame.shape, rectangle, PICTURE_MARGIN))
        self.rows.extend(grid_checks(frame, ~picture & ~line_band & ~excluded, name))

    def checks(self):
        missing = [(f'{self.name}.{label}', None, 'sampled frame of the shot', 0, False)
                   for label in set(self.samples.values()) - self.seen]
        return self.rows + missing


def file_size(path):
    """Displayed size: rotation metadata swaps the sides and a non-square sample aspect widens them."""
    if not path.is_file():
        return None
    if path.suffix.lower() in ('.png', '.jpg', '.jpeg'):
        with Image.open(path) as image:
            return image.size
    stream = next(stream for stream in probe(path)['streams'] if stream['codec_type'] == 'video')
    return displayed_size(stream)


def displayed_size(stream):
    width, height = stream['width'], stream['height']
    ratio = stream.get('sample_aspect_ratio', '1:1')
    if ratio not in ('0:1', '1:1', 'N/A'):
        width = width * Fraction(*map(int, ratio.split(':')))
    rotation = int(float(stream.get('tags', {}).get('rotate', 0)))
    for entry in stream.get('side_data_list', []):
        rotation = int(float(entry.get('rotation', rotation)))
    return (height, float(width)) if rotation % 180 else (float(width), height)


class Transition:
    """A later shot starts at its cue frame, is opaque 9 frames later, and the outgoing shot stays under it.

    The gap test needs the incoming picture to cover the same pixels during its fade as when opaque, which holds
    for pages and films but not for drawings and cards, whose content may still be building.
    """

    def __init__(self, index, first, region, incoming):
        self.name = f'shot.{index}.transition'
        self.incoming, self.boxes, self.models, self.outgoing = incoming
        self.shared = self.incoming in STEADY_KINDS and self.outgoing in STEADY_KINDS
        self.full_region = region
        self.full = {}
        self.first = first
        self.lead = first - TRANSITION_LEAD
        self.opaque = first + FADE_FRAMES
        self.region = region[::2, ::2]
        self.thumb_region = np.asarray(Image.fromarray(region.astype(np.uint8) * 255).resize(
            (THUMB_SIZE[1], THUMB_SIZE[0]), Image.Resampling.NEAREST)) > 0
        for x, y, width, height in self.boxes:
            self.thumb_region[y // 6:(y + height) // 6 + 1, x // 6:(x + width) // 6 + 1] = False
        self.frames = {}
        self.thumbs = {}

    def observe(self, frame, index):
        if self.lead <= index <= self.opaque:
            self.frames[index] = half(frame)
            self.thumbs[index] = thumbnail(frame).astype(np.float32)
            if self.shared and index >= self.first - 1:
                self.full[index] = frame.copy()

    def shared_grid_row(self):
        """Between cards and drawings the grid is behind both shots, so it must show on every fade frame."""
        background = self.full_region.copy()
        for index in (self.first - 1, self.opaque):
            background &= exposed_grid(self.full[index])
        failing = []
        for index in range(self.first, self.opaque):
            for row in grid_checks(self.full[index], background, f'{self.name}.frame_{index}'):
                if not row[4]:
                    failing.append((row[0], row[1]))
        return (f'{self.name}.grid', failing or 'grid on every fade frame', 'every grid row passes on every fade frame',
                0, not failing, f'{int(background.sum())} background pixels exposed before and after the fade')

    def expected(self, side, index):
        """Thumbnail of the outgoing (0) or incoming (1) shot at index from its model, else the nearest own frame."""
        model = self.models[side]
        picture = model(index) if model is not None else None
        if picture is not None:
            return picture
        return self.thumbs[self.first - 1] if side == 0 else self.thumbs[self.opaque]

    def fade_rows(self):
        """Incoming opacity on each fade frame, fitted against both shots' own frames at that moment, and checked to be
        the same in every part of the picture. Where the two shots look the same the frame must simply equal them."""
        alphas, spreads, same, residuals = [], [], [], []
        for index in range(self.first, self.opaque):
            outgoing, incoming = self.expected(0, index), self.expected(1, index)
            span = incoming - outgoing
            usable = (np.max(np.abs(span), axis=2) > FADE_DIFFERENCE) & self.thumb_region
            if usable.sum() < MIN_FADE_PIXELS:
                alphas.append(None)
                mismatch = (np.max(np.abs(self.thumbs[index] - outgoing), axis=2) > THUMB_SEGMENT_DISTANCE)
                same.append(float(mismatch[self.thumb_region].mean()))
                continue
            shown = self.thumbs[index] - outgoing
            alpha = float((shown[usable] * span[usable]).sum() / (span[usable] ** 2).sum())
            alphas.append(round(alpha, 3))
            spreads.append(self.tile_spread(shown, span, usable, alpha))
            off = np.max(np.abs(shown - alpha * span), axis=2) > BLEND_DISTANCE
            residuals.append(float(off[usable].mean()))
        if all(value is None for value in alphas):
            worst = max(same)
            return [(f'{self.name}.fade', 'identical layers', f'frame equals the shared picture (<= {GAP_LIMIT} off)', 0,
                     worst <= GAP_LIMIT, f'worst share of differing pixels {worst:.4f}')]
        expected = (f'first fade frame <= {FADE_FIRST_ALPHA}, every fade frame <= {FADE_MAX_ALPHA}, '
                    f'never falling by more than {FADE_DROP}')
        measured = [value for value in alphas if value is not None]
        if len(measured) < len(alphas):
            return [(f'{self.name}.fade', alphas, expected, 0, False, 'shots alike on only some fade frames')]
        valid = (measured[0] <= FADE_FIRST_ALPHA and max(measured) <= FADE_MAX_ALPHA
                 and all(later >= earlier - FADE_DROP for earlier, later in zip(measured, measured[1:])))
        worst = max(spreads)
        middle = [measured[position] for position in FADE_MIDDLE if position < len(measured)]
        blended = all(BLEND_RANGE[0] < value < BLEND_RANGE[1] for value in middle)
        return [(f'{self.name}.fade', alphas, expected, 0, valid,
                 f'frames {self.first} to {self.opaque - 1}; opaque at frame {self.opaque}'),
                (f'{self.name}.blend', {'middle': middle, 'residual': round(max(residuals), 3)},
                 f'middle fade frames strictly between {BLEND_RANGE[0]} and {BLEND_RANGE[1]}; <= {BLEND_LIMIT} of pixels '
                 f'more than {BLEND_DISTANCE} from the fitted blend', 0, blended and max(residuals) <= BLEND_LIMIT,
                 f'fade frames {self.first + FADE_MIDDLE[0]} to {self.first + FADE_MIDDLE[-1]}'),
                (f'{self.name}.uniform', round(worst, 3), f'every region within {FADE_TILE_SPREAD} of the frame opacity', 0,
                 worst <= FADE_TILE_SPREAD, f'{FADE_TILES[0]}x{FADE_TILES[1]} regions with at least {MIN_TILE_PIXELS} pixels')]

    @staticmethod
    def tile_spread(shown, span, usable, alpha):
        """Largest gap between one region's fitted opacity and the whole frame's: a wipe shows 0 here and 1 there."""
        height, width = usable.shape
        worst = 0.0
        for row in range(FADE_TILES[1]):
            for column in range(FADE_TILES[0]):
                rows = slice(row * height // FADE_TILES[1], (row + 1) * height // FADE_TILES[1])
                columns = slice(column * width // FADE_TILES[0], (column + 1) * width // FADE_TILES[0])
                tile = usable[rows, columns]
                if tile.sum() < MIN_TILE_PIXELS:
                    continue
                local_span, local_shown = span[rows, columns][tile], shown[rows, columns][tile]
                local = float((local_shown * local_span).sum() / (local_span ** 2).sum())
                worst = max(worst, abs(local - alpha))
        return worst

    def start_row(self, before, after, region):
        """Fade progress at the frame before the cue, on blurred frames so motion inside either shot averages out."""
        expected = f'fade alpha <= {EARLY_ALPHA} at cue frame - 1'
        before, after = blurred(before, FADE_BLUR), blurred(after, FADE_BLUR)
        incoming = (np.max(np.abs(after - before), axis=2) > INCOMING_CHANGE) & region
        if incoming.sum() < MIN_TRANSITION_PIXELS:
            return (f'{self.name}.start', 'no visible change', expected, 0, True,
                    f'{int(incoming.sum())} changed pixels at half resolution')
        span = (after - before)[incoming]
        shown = (blurred(self.frames[self.first - 1], FADE_BLUR) - before)[incoming]
        alpha = float(np.median((shown * span).sum(axis=1) / np.maximum((span * span).sum(axis=1), 1e-6)))
        return (f'{self.name}.start', round(alpha, 3), expected, 0, alpha <= EARLY_ALPHA,
                f'{int(incoming.sum())} pixels change between frames {self.lead} and {self.opaque}')

    def gap_row(self, after, region):
        grid = half(grid_model((after.shape[0] * 2, after.shape[1] * 2, 3)))
        outgoing = self.frames[self.first - 1]
        covered = ((np.max(np.abs(outgoing - grid), axis=2) > GAP_COVERED)
                   & (np.max(np.abs(after - grid), axis=2) > GAP_COVERED) & region)
        worst = (0.0, None)
        if covered.sum() >= MIN_TRANSITION_PIXELS:
            for index in range(self.first, self.opaque):
                bare = np.max(np.abs(self.frames[index] - grid), axis=2) <= GAP_GRID
                fraction = float(bare[covered].mean())
                if fraction > worst[0]:
                    worst = (fraction, index)
        return (f'{self.name}.gap', round(worst[0], 4), f'<= {GAP_LIMIT} of covered pixels show bare grid', 0,
                worst[0] <= GAP_LIMIT, f'{int(covered.sum())} pixels covered before and after; worst frame {worst[1]}')

    def checks(self):
        if any(index not in self.frames for index in range(self.lead, self.opaque + 1)):
            return [(f'{self.name}.start', None, 'frames around the cue', 0, False)]
        before, after = self.frames[self.lead], self.frames[self.opaque]
        region = self.region[:before.shape[0], :before.shape[1]]
        rows = [self.start_row(before, after, region), *self.fade_rows()]
        if self.shared:
            rows.append(self.shared_grid_row())
        if self.incoming in GAP_KINDS:
            rows.append(self.gap_row(after, region))
        elif self.incoming in STEADY_KINDS:
            rows.append(self.segment_row())
        return rows

    def segment_row(self):
        """Cards and drawing base lines are fixed from the opaque frame, so each fade frame mixes the outgoing shot at
        that moment with the incoming opaque frame. A gap shows only where the incoming shot is not bare grid."""
        incoming = self.thumbs[self.opaque]
        grid = thumbnail(np.clip(np.round(grid_model((1080, 1920, 3))), 0, 255).astype(np.uint8)).astype(np.float32)
        drawn = np.max(np.abs(incoming - grid), axis=2) > GAP_COVERED
        worst = (0.0, None)
        compared = 0
        for index in range(self.first, self.opaque):
            outgoing = self.expected(0, index)
            span = incoming - outgoing
            region = self.thumb_region & (np.max(np.abs(span), axis=2) > GAP_COVERED)
            if self.incoming == 'drawing':
                region &= drawn
            compared = max(compared, int(region.sum()))
            if not region.any():
                continue
            length = np.maximum((span * span).sum(axis=2, keepdims=True), 1e-6)
            shown = self.thumbs[index]
            position = np.clip(((shown - outgoing) * span).sum(axis=2, keepdims=True) / length, 0, 1)
            distance = np.max(np.abs(shown - outgoing - position * span), axis=2)
            fraction = float((distance > THUMB_SEGMENT_DISTANCE)[region].mean())
            if fraction > worst[0]:
                worst = (fraction, index)
        if compared < MIN_FADE_PIXELS:
            return (f'{self.name}.gap', 'nothing to compare', 'pixels that change across the fade', 0, True,
                    f'{compared} thumbnail pixels')
        return (f'{self.name}.gap', round(worst[0], 4), f'<= {GAP_LIMIT} of pixels off the mix of outgoing and incoming',
                0, worst[0] <= GAP_LIMIT, f'{compared} thumbnail pixels; worst frame {worst[1]}; step boxes left out')


def positive_box(values, length):
    return (isinstance(values, list) and len(values) == length
            and all(isinstance(value, int) and not isinstance(value, bool) for value in values)
            and all(value > 0 for value in values[-2:]) and all(value >= 0 for value in values))


def valid_page_geometry(shot):
    """Page size, highlight and masks a page can be drawn from; anything else is reported, never raised."""
    return (positive_box(shot.get('pageSize'), 2)
            and (shot.get('highlight') is None or positive_box(shot['highlight'], 4))
            and isinstance(shot.get('masks', []), list)
            and all(positive_box(mask, 4) for mask in shot.get('masks', [])))


class FileModel:
    """Expected thumbnail of a file shot at any frame, from its source and the contract geometry."""

    def __init__(self, path, shot, span):
        self.path = path
        self.shot = dict(shot, displaySize=file_size(path)) if shot.get('fit') == 'contain' else shot
        self.first, self.end = span

    def __call__(self, index):
        if not self.path.is_file():
            return None
        seconds = (index - self.first) / FPS
        moment = seconds + float(self.shot.get('startAt', 0))
        if self.shot.get('fit') == 'contain':
            return thumbnail(contained_frame(self.source(moment, full=True), self.shot)).astype(np.float32)
        source = self.source(moment)
        travel = (self.end + 8 - self.first) / FPS
        return expected_picture(source, self.shot, seconds, travel).astype(np.float32)

    def source(self, moment, full=False):
        if self.path.suffix.lower() in ('.png', '.jpg', '.jpeg'):
            with Image.open(self.path) as image:
                return np.asarray(image.convert('RGB'))
        return source_frame(self.path, moment) if full else decoded_frame(self.path, moment)


def source_frame(path, seconds):
    """One source frame at its displayed size."""
    width, height = (round(value) for value in file_size(path))
    command = run_remotion('ffmpeg', ['-loglevel', 'error', '-ss', str(max(0, seconds)), '-i', str(path),
                                      '-frames:v', '1', '-vf', f'scale={width}:{height}', '-pix_fmt', 'rgb24',
                                      '-c:v', 'rawvideo', '-f', 'image2pipe', '-'])
    data = subprocess.run(command, capture_output=True, check=True).stdout
    if len(data) != width * height * 3:
        raise ValueError(f'no frame at {seconds:.3f} s in {path}')
    return np.frombuffer(data, dtype=np.uint8).reshape(height, width, 3)


def contained_frame(source, shot):
    """A contained file on the grid at full size: frame line, letterbox gutters showing the grid, then the file."""
    frame = np.clip(np.round(grid_model((1080, 1920, 3))), 0, 255).astype(np.uint8)
    rectangle = contain_rectangle(shot.get('aspect', [4, 3]))
    left, top, width, height = rectangle
    outer = (int(round(left)) - FRAME_LINE_WIDTH, int(round(top)) - FRAME_LINE_WIDTH,
             int(round(left + width)) + FRAME_LINE_WIDTH, int(round(top + height)) + FRAME_LINE_WIDTH)
    inner = frame[int(round(top)):int(round(top + height)), int(round(left)):int(round(left + width))].copy()
    frame[outer[1]:outer[3], outer[0]:outer[2]] = np.round(FRAME_LINE)
    frame[int(round(top)):int(round(top + height)), int(round(left)):int(round(left + width))] = inner
    x, y, w, h = (int(round(value)) for value in file_rectangle(rectangle, (source.shape[1], source.shape[0])))
    frame[y:y + h, x:x + w] = np.asarray(Image.fromarray(source).resize((w, h), Image.Resampling.BILINEAR))
    return frame


def thumbnail_model(model):
    def thumb(index):
        picture = model(index)
        return None if picture is None else thumbnail(np.clip(np.round(picture), 0, 255).astype(np.uint8)).astype(np.float32)
    return thumb


GRID_THUMB = None


def card_model(index):
    global GRID_THUMB
    if GRID_THUMB is None:
        GRID_THUMB = thumbnail(np.clip(np.round(grid_model((1080, 1920, 3))), 0, 255).astype(np.uint8)).astype(np.float32)
    return GRID_THUMB


class AviationFrames:
    def __init__(self, root, scene, timing, frame_count):
        words, lead_in = timing
        spans = shot_frames(scene, words, lead_in, frame_count - 1)
        spans = [(first, end + 1 if position + 1 == len(spans) and end is not None else end)
                 for position, (first, end) in enumerate(spans)]
        self.observers = []
        self.rows = []
        definitions = drawing_definitions(root) or {}

        def defined_steps(shot):
            entry = definitions.get(shot.get('drawing')) if shot_kind(shot) == 'drawing' else None
            return entry.get('steps', []) if isinstance(entry, dict) else None

        def cue_at(name):
            return None if words is None else cue_frame(resolved(scene, words, lead_in, name))

        transitions = []
        models = {}
        for index, shot in enumerate(scene.get('shots', [])):
            kind, span = shot_kind(shot), spans[index]
            if None in span:
                self.rows.append((f'shot.{index}.frames', None if words is None else 'unresolved cue',
                                  'shot start and end', 0, False))
                continue
            if index:
                region = np.ones((1080, 1920), dtype=bool)
                for neighbour in (scene['shots'][index - 1], shot):
                    region &= ~overlay_mask(scene, neighbour, region.shape)
                boxes = [step['box'] for step in defined_steps(shot) or []]
                transitions.append((index, span[0], region, kind, boxes, shot_kind(scene['shots'][index - 1])))
            if kind == 'page' and not valid_page_geometry(shot):
                self.rows.append((f'shot.{index}.page_geometry',
                                  {key: shot.get(key) for key in ('pageSize', 'highlight', 'masks')},
                                  'positive pageSize [w, h]; highlight and masks as [x, y, w, h] with w and h > 0', 0,
                                  False))
            elif kind == 'page':
                page = dict(shot, cueFrame=cue_at(shot['highlightCue']) if shot.get('highlightCue') else None)
                observer = PageShot(scene, index, page, span, root / 'public' / shot['page'])
                self.observers.append(observer)
                models[index] = thumbnail_model(observer.model)
            elif kind == 'drawing':
                cues = [cue_at(step) for step in shot.get('steps', [])]
                captions = [(text_rectangle(entry), cue_at(entry['cue']) if entry.get('cue') else 0)
                            for entry in scene.get('texts', []) if 'at' in entry]
                captions = [(rectangle, 10 ** 9 if shown is None else shown) for rectangle, shown in captions]
                self.observers.append(DrawingShot(scene, index, shot, span, (cues, defined_steps(shot), captions)))
            elif kind == 'card' or (kind == 'file' and shot.get('fit') == 'contain'):
                path = root / 'public' / shot['file'] if kind == 'file' else None
                size = file_size(path) if path is not None else None
                self.observers.append(SampledShot(scene, index, shot, span, (path, size)))
            if kind == 'card':
                models[index] = card_model
            elif kind == 'file':
                models[index] = FileModel(root / 'public' / shot['file'], shot, span)
        for index, first, region, kind, boxes, outgoing in transitions:
            pair = (models.get(index - 1), models.get(index))
            self.observers.append(Transition(index, first, region, (kind, boxes, pair, outgoing)))

    def observe(self, frame, index):
        for observer in self.observers:
            observer.observe(frame, index)

    def checks(self):
        return self.rows + [row for observer in self.observers for row in observer.checks()]
