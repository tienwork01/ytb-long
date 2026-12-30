"""Page shots: register every measured frame against the scan placed by the contract's page geometry."""

import numpy as np
from PIL import Image, ImageFilter

from .aviation_grid import NAVY, grid_checks, grid_model
from .aviation_overlays import FADE_FRAMES, FPS, overlay_mask, rectangle_mask, small_print_rows


PAPER = np.array([255, 255, 255], dtype=np.float32)
AMBER = np.array([255, 179, 65], dtype=np.float32)
PAGE_COVER = .62
DARK_PAPER = PAPER * (1 - PAGE_COVER) + NAVY.astype(np.float32) * PAGE_COVER
PAGE_BOX = (140, 70, 1780, 960)
PRE_CUE_ZOOM = .08
DRIFT_PER_SECOND = .002
HIGHLIGHT_SIZE = (1500, 820)
CENTRE = (960, 540)
DARKEN_FRAMES = 12
ZOOM_FRAMES = 27
RING_OFFSET = 8
RING_STROKE = 6
STROKE_BAND = (3, 7)
CLEAR_OUTSIDE = (11, 15)
CLEAR_INSIDE = (2, 5)
STROKE_COVERAGE = .9
CLEAR_COVERAGE = .1
AMBER_DISTANCE = 45
RING_RUN = 40
EARLY_BAND = 20
HIGHLIGHT_CENTRE_TOLERANCE = 4
HIGHLIGHT_SIZE_TOLERANCE = .01
COVER_TOLERANCE = .06
REGISTRATION_SCORE = .6
REGISTRATION_RESIDUAL = 6
DETAIL_BLUR = 3
LEVEL_BLUR = 4
MASK_SHRINK = 2
MASK_MIN_PIXELS = 12
MASK_DEVIATION_LIMIT = 24
MASK_PERCENTILE = 99.9
RING_EDGE_REACH = 16
RING_INSIDE_REACH = 6
RING_TOLERANCE = 1.5
RING_PLACE_TOLERANCE = 2.5
RING_GAP = RING_OFFSET - RING_STROKE
RING_OPACITY = .9
PAPER_CHANNEL = float(PAPER.min() + DARK_PAPER.min()) / 2
RING_LINES = .9
PRE_CUE_STRIDE = 60
POST_ZOOM_STRIDE = 30
CUELESS_FACTORS = 17
PICTURE_MARGIN = 6


def fit_transform(page_size):
    left, top, right, bottom = PAGE_BOX
    scale = min((right - left) / page_size[0], (bottom - top) / page_size[1])
    return scale, (left + right) / 2 - page_size[0] * scale / 2, (top + bottom) / 2 - page_size[1] * scale / 2


def zoomed(transform, anchor, factor):
    """Scale a page-to-screen transform by factor around a page point that stays where it is on screen."""
    scale, left, top = transform
    screen = (left + anchor[0] * scale, top + anchor[1] * scale)
    return scale * factor, screen[0] - anchor[0] * scale * factor, screen[1] - anchor[1] * scale * factor


def final_transform(highlight):
    x, y, width, height = highlight
    scale = min(HIGHLIGHT_SIZE[0] / width, HIGHLIGHT_SIZE[1] / height)
    return scale, CENTRE[0] - (x + width / 2) * scale, CENTRE[1] - (y + height / 2) * scale


def on_screen(rectangle, transform):
    scale, left, top = transform
    x, y, width, height = rectangle
    return left + x * scale, top + y * scale, width * scale, height * scale


def from_highlight(highlight, rectangle):
    """The page transform implied by the highlight's measured on-screen rectangle."""
    scale = rectangle[2] / highlight[2]
    return scale, rectangle[0] - highlight[0] * scale, rectangle[1] - highlight[1] * scale


def amber_mask(frame):
    return np.max(np.abs(frame.astype(np.int16) - AMBER.astype(np.int16)), axis=2) <= AMBER_DISTANCE


def ring_highlight(amber):
    """Highlight rectangle from the amber frame: long amber runs only, so specks of amber ink do not count."""
    rows = np.flatnonzero(amber.sum(axis=1) >= RING_RUN)
    columns = np.flatnonzero(amber.sum(axis=0) >= RING_RUN)
    if not rows.size or not columns.size:
        return None
    left, top = columns[0] + RING_OFFSET, rows[0] + RING_OFFSET
    right, bottom = columns[-1] + 1 - RING_OFFSET, rows[-1] + 1 - RING_OFFSET
    if right <= left or bottom <= top:
        return None
    return float(left), float(top), float(right - left), float(bottom - top)


def side_bands(rectangle, offsets, shape):
    """Bands at the given distances outside (positive) or inside (negative) each side of a rectangle."""
    left, top, width, height = rectangle
    left, top, right, bottom = (int(round(value)) for value in (left, top, left + width, top + height))
    near, far = offsets
    height_limit, width_limit = shape[:2]

    def clip(start, stop, limit):
        return slice(max(0, min(start, stop)), max(0, min(limit, max(start, stop))))

    return {'top': (clip(top - far, top - near, height_limit), clip(left, right, width_limit)),
            'bottom': (clip(bottom + near, bottom + far, height_limit), clip(left, right, width_limit)),
            'left': (clip(top, bottom, height_limit), clip(left - far, left - near, width_limit)),
            'right': (clip(top, bottom, height_limit), clip(right + near, right + far, width_limit))}


def ring_bands(amber, highlight):
    """Amber coverage in the stroke band and in the clear bands just outside it and just inside the highlight."""
    measured = {}
    for label, offsets in (('stroke', STROKE_BAND), ('outside', CLEAR_OUTSIDE), ('inside', (-CLEAR_INSIDE[1], -CLEAR_INSIDE[0]))):
        for side, (rows, columns) in side_bands(highlight, offsets, amber.shape).items():
            band = amber[rows, columns]
            measured.setdefault(side, {})[label] = round(float(band.mean()), 3) if band.size else None
    valid = all((values['outside'] or 0) <= CLEAR_COVERAGE and (values['inside'] or 0) <= CLEAR_COVERAGE
                for values in measured.values())
    return measured, valid


def amber_share(pixels):
    """How much of a pixel is the amber stroke: red minus blue is high for amber, near zero for paper, page and grid."""
    signal = pixels[..., 0].astype(np.float32) - pixels[..., 2].astype(np.float32)
    return np.clip(signal / float(AMBER[0] - AMBER[2]), 0, 1)


def ring_profile(frame, excluded, highlight):
    """Per side: share of lines crossing the frame, median outer edge, and stroke width as the summed amber share.

    Summing the share keeps the width right when the stroke sits between pixels or chroma is blurred. Each line
    starts a few pixels inside the expected highlight edge, and offsets are counted from that edge.
    """
    share = amber_share(frame) * ~excluded
    paper = frame.min(axis=2) >= PAPER_CHANNEL  # midway between darkened and plain paper, so edge blur cancels
    left, top, width, height = highlight
    left, top, right, bottom = (int(round(value)) for value in (left, top, left + width, top + height))
    limit_y, limit_x = share.shape
    reach, inside = RING_EDGE_REACH, RING_INSIDE_REACH
    def cut(image):
        return {'top': [image[max(0, top - reach):top + inside, x][::-1] for x in range(max(0, left), min(limit_x, right))],
                'bottom': [image[max(0, bottom - inside):bottom + reach, x] for x in range(max(0, left), min(limit_x, right))],
                'left': [image[y, max(0, left - reach):left + inside][::-1] for y in range(max(0, top), min(limit_y, bottom))],
                'right': [image[y, max(0, right - inside):right + reach] for y in range(max(0, top), min(limit_y, bottom))]}

    lines, papers = cut(share), cut(paper)
    measured = {}
    for side, values in lines.items():
        outers, widths, gaps = [], [], []
        for line, bright in zip(values, papers[side]):
            total = float(line.sum())
            strong = np.flatnonzero(line >= .5)
            if total < RING_STROKE / 2 or not strong.size:
                continue
            outers.append(int(strong[-1]) + 1 - inside)
            widths.append(total)
            paper_inside = np.flatnonzero(bright[:strong[0]])
            if paper_inside.size:
                gaps.append(int(strong[0] - paper_inside[-1] - 1))
        covered = len(outers) / len(values) if values else 0.0
        measured[side] = {'lines': round(covered, 3),
                          'outer': float(np.median(outers)) if outers else None,
                          'width': round(float(np.median(widths)), 2) if widths else None,
                          'gap': float(np.median(gaps)) if gaps else None}
    valid = all(values['lines'] >= RING_LINES and values['outer'] is not None
                and abs(values['outer'] - RING_OFFSET) <= RING_PLACE_TOLERANCE
                and abs(values['width'] - RING_STROKE) <= RING_TOLERANCE
                and (values['gap'] is None or abs(values['gap'] - RING_GAP) <= RING_PLACE_TOLERANCE)
                for values in measured.values())
    return measured, valid


def with_ring(picture, highlight):
    """The amber frame as the contract draws it: 6 px stroke whose outer edge is 8 px outside the highlight."""
    outer = rectangle_mask(picture.shape, highlight, RING_OFFSET)
    inner = rectangle_mask(picture.shape, highlight, RING_OFFSET - RING_STROKE)
    picture[outer & ~inner] = AMBER
    return picture


def early_ring_lines(amber, highlight):
    """Rows and columns near the highlight holding a long amber run: a ring, not specks of amber ink."""
    band = rectangle_mask(amber.shape, highlight, EARLY_BAND) & ~rectangle_mask(amber.shape, highlight, -4)
    near = amber & band
    return int((near.sum(axis=1) >= RING_RUN).sum() + (near.sum(axis=0) >= RING_RUN).sum())


def blurred(image, radius):
    picture = Image.fromarray(np.clip(image, 0, 255).astype(np.uint8))
    return np.asarray(picture.filter(ImageFilter.GaussianBlur(radius)), dtype=np.float32)


def detail(image):
    grey = Image.fromarray(np.clip(image, 0, 255).astype(np.uint8)).convert('L')
    plain = np.asarray(grey, dtype=np.float32)
    return plain - np.asarray(grey.filter(ImageFilter.GaussianBlur(DETAIL_BLUR)), dtype=np.float32)


class PageRender:
    """The scan with masks painted, placed on the grid by a page transform."""

    def __init__(self, path, shot):
        with Image.open(path) as image:
            page = np.asarray(image.convert('RGB'), dtype=np.float32).copy()
        for x, y, width, height in shot.get('masks', []):
            page[y:y + height, x:x + width] = PAPER
        self.page = page
        self.highlight = shot.get('highlight')

    def covered(self, cover):
        if not cover or self.highlight is None:
            return self.page
        x, y, width, height = self.highlight
        outside = np.ones(self.page.shape[:2], dtype=bool)
        outside[y:y + height, x:x + width] = False
        page = self.page.copy()
        page[outside] = page[outside] * (1 - cover) + NAVY.astype(np.float32) * cover
        return page

    def render(self, transform, shape, cover=0.0):
        scale, left, top = transform
        page = self.covered(cover)
        rows, columns = page.shape[:2]
        x0, y0 = max(0, int(np.floor(-left / scale))), max(0, int(np.floor(-top / scale)))
        x1 = min(columns, int(np.ceil((shape[1] - left) / scale)) + 1)
        y1 = min(rows, int(np.ceil((shape[0] - top) / scale)) + 1)
        expected = grid_model(shape).copy()
        area = np.zeros(shape[:2], dtype=bool)
        if x1 <= x0 or y1 <= y0:
            return expected, area
        width, height = max(1, round((x1 - x0) * scale)), max(1, round((y1 - y0) * scale))
        crop = Image.fromarray(page[y0:y1, x0:x1].astype(np.uint8)).resize((width, height), Image.Resampling.BILINEAR)
        picture = np.asarray(crop, dtype=np.float32)
        origin_x, origin_y = round(left + x0 * scale), round(top + y0 * scale)
        fx0, fy0 = max(0, origin_x), max(0, origin_y)
        fx1, fy1 = min(shape[1], origin_x + width), min(shape[0], origin_y + height)
        expected[fy0:fy1, fx0:fx1] = picture[fy0 - origin_y:fy1 - origin_y, fx0 - origin_x:fx1 - origin_x]
        area[fy0:fy1, fx0:fx1] = True
        return expected, area


def registration(frame, expected, area):
    """Detail correlation and mean blurred difference between a frame and the expected page."""
    if area.sum() < 1000:
        return None, None
    left, right = detail(frame)[area], detail(expected)[area]
    left, right = left - left.mean(), right - right.mean()
    norm = np.linalg.norm(left) * np.linalg.norm(right)
    score = float(left @ right / norm) if norm else 0.0
    residual = float(np.abs(blurred(frame, LEVEL_BLUR) - blurred(expected, LEVEL_BLUR))[area].mean())
    return round(score, 3), round(residual, 2)


def fitted_cover(frame, render, transform):
    """Least-squares cover of the page outside the highlight, against the corresponding scan pixels."""
    plain, area = render.render(transform, frame.shape)
    if render.highlight is None:
        return None
    inside = rectangle_mask(frame.shape, on_screen(render.highlight, transform), RING_OFFSET + 8)
    selected = area & ~inside
    source = blurred(plain, LEVEL_BLUR)[selected]
    shown = blurred(frame.astype(np.float32), LEVEL_BLUR)[selected]
    towards = source - NAVY.astype(np.float32)
    denominator = float((towards * towards).sum())
    return round(float(((source - shown) * towards).sum()) / denominator, 3) if denominator else None


def mask_deviation(frame, rectangle, colours, excluded):
    """99th percentile distance from the allowed mask colours; colours(y0, y1, x0, x1) gives (low, high)."""
    left, top, width, height = rectangle
    y0, y1 = max(0, int(np.ceil(top + MASK_SHRINK))), min(frame.shape[0], int(top + height - MASK_SHRINK))
    x0, x1 = max(0, int(np.ceil(left + MASK_SHRINK))), min(frame.shape[1], int(left + width - MASK_SHRINK))
    if y1 <= y0 or x1 <= x0:
        return None
    usable = ~excluded[y0:y1, x0:x1]
    if usable.sum() < MASK_MIN_PIXELS:
        return None
    low, high = colours(y0, y1, x0, x1)
    pixels = frame[y0:y1, x0:x1].astype(np.float32)
    span = high - low
    length = np.maximum((span * span).sum(axis=2, keepdims=True), 1e-6)
    position = np.clip(((pixels - low) * span).sum(axis=2, keepdims=True) / length, 0, 1)
    nearest = low + position * span
    return float(np.percentile(np.max(np.abs(pixels - nearest), axis=2)[usable], MASK_PERCENTILE))


class PageShot:
    def __init__(self, scene, index, shot, span, path):
        self.scene, self.index, self.shot, self.name = scene, index, shot, f'shot.{index}'
        self.first, self.end = span
        self.opaque = self.first + (FADE_FRAMES if index else 0)
        self.cue = shot.get('cueFrame')
        self.fit = fit_transform(shot['pageSize'])
        self.highlight = shot.get('highlight')
        width, height = shot['pageSize']
        self.anchor = ((self.highlight[0] + self.highlight[2] / 2, self.highlight[1] + self.highlight[3] / 2)
                       if self.highlight else (width / 2, height / 2))
        self.final = final_transform(self.highlight) if self.highlight else None
        self.render = PageRender(path, shot) if path.is_file() else None
        self.samples = self.sample_frames()
        self.rows = []
        self.excluded = None
        self.early_amber = (0, None)
        self.masks = {position: [] for position in range(len(shot.get('masks', [])))}
        self.unmeasured_zoom = 0
        self.seen = set()

    def sample_frames(self):
        if self.cue is None:
            return {self.opaque: 'first'}
        samples = {}
        if self.cue > self.opaque:
            span = self.cue - self.opaque
            for label, index in (('first', self.opaque), ('third', self.opaque + span // 3),
                                 ('two_thirds', self.opaque + 2 * span // 3), ('before_cue', self.cue - 1)):
                samples.setdefault(index, label)
            for index in range(self.opaque + PRE_CUE_STRIDE, self.cue - 1, PRE_CUE_STRIDE):
                samples.setdefault(index, f'pre_{index}')
        if self.opaque <= self.cue < self.end:
            samples.setdefault(self.cue, 'cue')
        after = self.cue + ZOOM_FRAMES
        if after < self.end and self.final is not None:
            for label, index in (('zoomed', after), ('drift', (after + self.end - 1) // 2), ('last', self.end - 1)):
                samples.setdefault(index, label)
            for index in range(after + POST_ZOOM_STRIDE, self.end - 1, POST_ZOOM_STRIDE):
                samples.setdefault(index, f'post_{index}')
        return samples

    def before_transform(self, index):
        """Linear 1.00 -> 1.08 from the shot's first frame to the cue frame; only the first frame without a cue."""
        if self.cue is None:
            return self.fit if index == self.first else None
        factor = 1 + PRE_CUE_ZOOM * min(1.0, (index - self.first) / max(1, self.cue - self.first))
        return zoomed(self.fit, self.anchor, factor)

    def model(self, index):
        """Expected full frame at index where the contract fixes it, else None."""
        if self.render is None:
            return None
        if self.cue is None or index <= self.cue:
            transform = self.before_transform(index)
            return None if transform is None else self.render.render(transform, (1080, 1920, 3))[0]
        if self.final is not None and index >= self.cue + ZOOM_FRAMES:
            transform = self.after_transform(index)
            return with_ring(self.render.render(transform, (1080, 1920, 3), PAGE_COVER)[0],
                             on_screen(self.highlight, transform))
        return None

    def after_transform(self, index):
        seconds = (index - self.cue - ZOOM_FRAMES) / FPS
        return zoomed(self.final, self.anchor, 1 + DRIFT_PER_SECOND * seconds)

    def observe(self, frame, index):
        if index < self.opaque or index >= self.end:
            return
        if self.excluded is None:
            self.excluded = overlay_mask(self.scene, self.shot, frame.shape)
        if self.cue is None or index < self.cue:
            transform = self.before_transform(index)
            if transform is not None:
                self.check_masks(frame, index, transform, 'before')
                self.count_early_amber(frame, index, transform)
        elif self.final is not None and index < self.cue + ZOOM_FRAMES:
            self.observe_zoom(frame, index)
        elif self.final is not None:
            self.check_masks(frame, index, self.after_transform(index), 'after')
        if index == self.opaque:
            self.observe_opaque(frame, index)
        if index in self.samples:
            self.observe_sample(frame, index, self.samples[index])

    def count_early_amber(self, frame, index, transform):
        if self.highlight is None:
            return
        count = early_ring_lines(amber_mask(frame) & ~self.excluded, on_screen(self.highlight, transform))
        if count > self.early_amber[0]:
            self.early_amber = (count, round(index / FPS, 3))

    def observe_zoom(self, frame, index):
        amber = amber_mask(frame) & ~self.excluded
        measured = ring_highlight(amber)
        if measured is None:
            self.unmeasured_zoom += 1
            if index == self.cue + DARKEN_FRAMES:
                self.rows.append((f'{self.name}.highlight.ring_opacity', 'no amber frame found', f'>= {RING_OPACITY}',
                                  0, False))
            return
        transform = from_highlight(self.highlight, measured)
        self.check_masks(frame, index, transform, 'zoom')
        if index == self.cue + DARKEN_FRAMES and self.render is not None:
            self.rows.append(self.ring_opacity(frame, transform))
            self.seen.add('darken')
            cover = fitted_cover(frame, self.render, transform)
            self.rows.append((f'{self.name}.highlight.darken', cover, PAGE_COVER, COVER_TOLERANCE,
                              cover is not None and abs(cover - PAGE_COVER) <= COVER_TOLERANCE,
                              'cover fitted against the scan through the measured amber-frame transform'))

    def ring_opacity(self, frame, transform):
        """Amber frame opacity 0.4 s after the cue, against the darkened scan under it."""
        under = self.render.render(transform, frame.shape, PAGE_COVER)[0]
        shown = frame.astype(np.float32)
        towards = AMBER - under
        opacity = ((shown - under) * towards).sum(axis=2) / np.maximum((towards * towards).sum(axis=2), 1e-6)
        sides = {}
        for side, (rows, columns) in side_bands(on_screen(self.highlight, transform), (3, 7), frame.shape).items():
            values = opacity[rows, columns][~self.excluded[rows, columns]]
            sides[side] = round(float(np.median(values)), 3) if values.size else None
        valid = all(value is not None and value >= RING_OPACITY for value in sides.values())
        return (f'{self.name}.highlight.ring_opacity', sides, f'>= {RING_OPACITY} on every side at cue + 0.4 s', 0, valid,
                'stroke middle against the scan darkened to 62% under it')

    def observe_opaque(self, frame, index):
        """Grid around the page and the small print on the first fully opaque frame, whatever else is sampled."""
        transform = self.expected_state(index, 'first')[0] if self.render is not None else None
        if transform is None and self.render is not None:
            transform = self.cueless_transform(frame, ~self.excluded)[0]
        if transform is not None:
            background = ~rectangle_mask(frame.shape, on_screen((0, 0, *self.shot['pageSize']), transform),
                                         PICTURE_MARGIN) & ~self.excluded
            self.rows.extend(grid_checks(frame, background, self.name))
        self.rows.extend(small_print_rows(frame, self.shot, self.index))

    def mask_colours(self, transform, phase):
        highlight = on_screen(self.highlight, transform) if self.highlight and phase != 'before' else None
        low = PAPER if phase == 'before' else DARK_PAPER
        high = PAPER if phase in ('before', 'zoom') else DARK_PAPER

        def colours(y0, y1, x0, x1):
            shape = (y1 - y0, x1 - x0, 3)
            darkest = np.broadcast_to(low, shape).copy()
            lightest = np.broadcast_to(high, shape).copy()
            if highlight is not None:
                left, top, width, height = highlight
                rows = (np.arange(y0, y1) >= top) & (np.arange(y0, y1) < top + height)
                columns = (np.arange(x0, x1) >= left) & (np.arange(x0, x1) < left + width)
                inside = rows[:, None] & columns[None, :]
                darkest[inside] = PAPER
                lightest[inside] = PAPER
            return darkest, lightest
        return colours

    def check_masks(self, frame, index, transform, phase):
        colours = self.mask_colours(transform, phase)
        for position, mask in enumerate(self.shot.get('masks', [])):
            deviation = mask_deviation(frame, on_screen(mask, transform), colours, self.excluded)
            if deviation is not None:
                self.masks[position].append((deviation, round(index / FPS, 3), phase))

    def expected_state(self, index, label):
        if self.cue is None or index <= self.cue:
            return self.before_transform(index), 0.0
        return self.after_transform(index), PAGE_COVER

    def cueless_transform(self, frame, usable_mask):
        """Without a cue the zoom rate is not fixed: take the best of 1.00 to 1.08 about the anchor."""
        best = (None, None, None)
        for factor in np.linspace(1, 1 + PRE_CUE_ZOOM, CUELESS_FACTORS):
            transform = zoomed(self.fit, self.anchor, factor)
            expected, area = self.render.render(transform, frame.shape)
            score, residual = registration(frame.astype(np.float32), expected, area & usable_mask)
            if score is not None and (best[1] is None or score > best[1]):
                best = (transform, score, residual)
        return best

    def observe_sample(self, frame, index, label):
        name = f'{self.name}.page.{label}'
        if self.render is None:
            self.rows.append((name, None, 'page image', 0, False))
            return
        transform, cover = self.expected_state(index, label)
        if transform is None:
            transform = self.cueless_transform(frame, ~self.excluded)[0]
            if transform is None:
                self.rows.append((name, None, 'page placement', 0, False))
                return
        expected, area = self.render.render(transform, frame.shape, cover)
        usable = area & ~self.excluded
        if self.highlight and cover:
            ring = rectangle_mask(frame.shape, on_screen(self.highlight, transform), RING_OFFSET + 3)
            usable &= ~(ring & ~rectangle_mask(frame.shape, on_screen(self.highlight, transform), -3))
        score, residual = registration(frame.astype(np.float32), expected, usable)
        self.rows.append((name, {'score': score, 'residual': residual, 'frame': index},
                          {'score': f'>= {REGISTRATION_SCORE}', 'residual': f'<= {REGISTRATION_RESIDUAL}'}, 0,
                          score is not None and score >= REGISTRATION_SCORE and residual <= REGISTRATION_RESIDUAL,
                          f'scale {transform[0]:.4f}, cover {cover}'))
        if cover:
            self.observe_ring(frame, transform, label)

    def observe_ring(self, frame, transform, label):
        amber = amber_mask(frame) & ~self.excluded
        expected = on_screen(self.highlight, transform)
        bands, clear = ring_bands(amber, expected)
        profile, shaped = ring_profile(frame, self.excluded, expected)
        for side, values in profile.items():
            values.update({key: bands[side][key] for key in ('outside', 'inside')})
        self.rows.append((f'{self.name}.highlight.ring.{label}', profile,
                          {'lines': f'>= {RING_LINES}', 'outer': RING_OFFSET, 'width': RING_STROKE, 'gap': RING_GAP,
                           'outside': f'<= {CLEAR_COVERAGE}', 'inside': f'<= {CLEAR_COVERAGE}'}, RING_TOLERANCE,
                          clear and shaped, 'amber run per line, measured outward from the expected on-screen highlight'))
        if label != 'zoomed':
            return
        self.seen.add('zoom')
        measured = ring_highlight(amber)
        if measured is None:
            for check in ('centre', 'size'):
                self.rows.append((f'{self.name}.highlight.{check}', 'no amber frame', 'measured from the amber frame', 0, False))
            return
        left, top, width, height = measured
        centre = [left + width / 2, top + height / 2]
        self.rows.append((f'{self.name}.highlight.centre', centre, list(CENTRE), HIGHLIGHT_CENTRE_TOLERANCE,
                          all(abs(a - b) <= HIGHLIGHT_CENTRE_TOLERANCE for a, b in zip(centre, CENTRE))))
        wanted = [self.highlight[2] * self.final[0], self.highlight[3] * self.final[0]]
        limits = [value * HIGHLIGHT_SIZE_TOLERANCE + 1 for value in wanted]
        self.rows.append((f'{self.name}.highlight.size', [width, height], [round(value, 1) for value in wanted],
                          [round(value, 1) for value in limits],
                          all(abs(a - b) <= limit for a, b, limit in zip((width, height), wanted, limits))))

    def checks(self):
        rows = list(self.rows)
        for label in set(self.samples.values()) - {self.samples[index] for index in self.samples if index < self.end}:
            rows.append((f'{self.name}.page.{label}', None, 'sampled frame inside the shot', 0, False))
        if self.highlight and self.shot.get('highlightCue') and self.cue is None:
            rows.append((f'{self.name}.highlight', 'unresolved highlightCue', 'highlight checks', 0, False))
        if self.cue is not None and self.highlight:
            rows.append((f'{self.name}.highlight.before', self.early_amber[0],
                         'no row or column of amber ring near the highlight before cue', 0,
                         self.early_amber[0] == 0, f'peak at {self.early_amber[1]} s'))
            for stage, frames in (('darken', DARKEN_FRAMES), ('zoom', ZOOM_FRAMES)):
                if stage not in self.seen:
                    rows.append((f'{self.name}.highlight.{stage}', None, f'frame at cue + {frames} frames', 0, False))
        for position, measured in self.masks.items():
            name = f'{self.name}.mask.{position}'
            if not measured:
                rows.append((name, None, f'<= {MASK_DEVIATION_LIMIT}', 0, False, 'never measurable'))
                continue
            worst = max(measured)
            phases = {phase: sum(1 for row in measured if row[2] == phase) for phase in ('before', 'zoom', 'after')}
            rows.append((name, round(worst[0], 2), f'{MASK_PERCENTILE} percentile distance from paper (under any cover) <= '
                         f'{MASK_DEVIATION_LIMIT}', MASK_DEVIATION_LIMIT, worst[0] <= MASK_DEVIATION_LIMIT,
                         f'frames per phase {phases}; zoom frames without amber frame {self.unmeasured_zoom}; '
                         f'worst at {worst[1]} s ({worst[2]})'))
        return rows
