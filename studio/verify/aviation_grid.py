"""Measure the aviation grid background and the geometry of contained pictures."""

import numpy as np


NAVY = np.array([10, 21, 32], dtype=float)
GRID_COLOUR = np.array([140, 200, 255], dtype=float)
MAJOR_PERIOD = 200
MAJOR_WIDTH = 2
MAJOR_OPACITY = .11
MINOR_PERIOD = 40
MINOR_OPACITY = .045
LUMA = np.array([.2126, .7152, .0722])
LUMA_LIMIT = 60
FRAME_LINE = NAVY + .5 * (GRID_COLOUR - NAVY)
FRAME_LINE_WIDTH = 3
CONTAIN_BOX = (1720, 968)
CENTRE = (960, 540)
BASE_TOLERANCE = 5
GRID_DEVIATION_LIMIT = 16
MINOR_TOLERANCE = .015
MAJOR_TOLERANCE = .045
OFFSET_TOLERANCE = 1.0
LINE_WINDOW = (-2, 4)
NEAR_LINE_ROWS = {38, 39, 0, 1, 2, 3}
MIN_PROFILE_PIXELS = 16
MIN_BACKGROUND_PIXELS = 5000
LINE_SEARCH = 12
LINE_COLOUR_DISTANCE = 32
GEOMETRY_TOLERANCE = 3
CENTRE_TOLERANCE = 2
ASPECT_TOLERANCE = .006
FILLED_BAND = (4, 12)
FILLED_DEVIATION = 24
FILLED_FRACTION = .8
SOURCE_EDGE_DEVIATION = 24
MIN_EDGE_PIXELS = 50
CROSSING_EXCESS = .04
MIN_CROSSINGS = 8
LINE_WIDTH_TOLERANCE = 1
_MODEL = {}


def line_opacity(coordinates):
    major = (coordinates % MAJOR_PERIOD) < MAJOR_WIDTH
    minor = (coordinates % MINOR_PERIOD == 0) & ~((coordinates % MAJOR_PERIOD) < MAJOR_WIDTH)
    return np.where(major, MAJOR_OPACITY, np.where(minor, MINOR_OPACITY, 0.0))


def grid_model(shape):
    """The contract grid: a crossing takes the brighter of its two lines."""
    key = tuple(shape[:2])
    if key not in _MODEL:
        height, width = key
        opacity = np.maximum(line_opacity(np.arange(width))[None, :], line_opacity(np.arange(height))[:, None])
        _MODEL[key] = (NAVY + opacity[..., None] * (GRID_COLOUR - NAVY)).astype(np.float32)
    return _MODEL[key]


def luma(pixels):
    return pixels.astype(np.float32) @ LUMA.astype(np.float32)


def axis_profile(frame, background):
    """Median colour per column over background rows that are away from horizontal lines."""
    rows = np.arange(frame.shape[0]) % MINOR_PERIOD
    usable = background & ~np.isin(rows, list(NEAR_LINE_ROWS))[:, None]
    values = np.where(usable[..., None], frame.astype(np.float32), np.nan)
    counts = usable.sum(axis=0)
    profile = np.full((frame.shape[1], 3), np.nan, dtype=np.float32)
    columns = np.flatnonzero(counts >= MIN_PROFILE_PIXELS)
    if columns.size:
        profile[columns] = np.nanmedian(values[:, columns], axis=0)
    return profile


def line_measurements(profile, base):
    direction = GRID_COLOUR - NAVY
    opacity = (profile - base) @ direction / float(direction @ direction)
    found = {'major': [], 'minor': []}
    for position in range(0, profile.shape[0], MINOR_PERIOD):
        window = np.arange(position + LINE_WINDOW[0], position + LINE_WINDOW[1])
        if window[0] < 0 or window[-1] >= profile.shape[0] or np.isnan(opacity[window]).any():
            continue
        values = opacity[window]
        positive = np.clip(values, 0, None)
        offset = float((positive * (window - position)).sum() / positive.sum()) if positive.sum() > 0 else None
        kind = 'major' if position % MAJOR_PERIOD == 0 else 'minor'
        found[kind].append((float(values.sum()), offset))
    return found


def summarise_lines(found):
    summary = {}
    for kind, entries in found.items():
        if not entries:
            summary[kind] = None
            continue
        offsets = [offset for _, offset in entries if offset is not None]
        summary[kind] = {'opacity': round(float(np.mean([value for value, _ in entries])), 4),
                         'offset': round(float(np.mean(offsets)), 2) if offsets else None,
                         'lines': len(entries)}
    return summary


def lines_valid(summary):
    major, minor = summary['major'], summary['minor']
    major_expected = MAJOR_OPACITY * MAJOR_WIDTH
    major_centre = (MAJOR_WIDTH - 1) / 2
    return (major is not None and minor is not None and major['offset'] is not None and minor['offset'] is not None
            and abs(major['opacity'] - major_expected) <= MAJOR_TOLERANCE
            and abs(minor['opacity'] - MINOR_OPACITY) <= MINOR_TOLERANCE
            and abs(major['offset'] - major_centre) <= OFFSET_TOLERANCE
            and abs(minor['offset']) <= OFFSET_TOLERANCE)


def far_from_lines(shape):
    rows = np.arange(shape[0]) % MINOR_PERIOD
    columns = np.arange(shape[1]) % MINOR_PERIOD
    return ((rows >= 6) & (rows <= 34))[:, None] & ((columns >= 6) & (columns <= 34))[None, :]


def grid_checks(frame, background, name):
    """Compare background pixels with the contract grid; background is a boolean mask of measurable pixels."""
    count = int(background.sum())
    expected_lines = {'major': MAJOR_OPACITY * MAJOR_WIDTH, 'minor': MINOR_OPACITY,
                      'major_offset': (MAJOR_WIDTH - 1) / 2, 'minor_offset': 0}
    if count < MIN_BACKGROUND_PIXELS:
        detail = f'{count} background pixels'
        return [(f'{name}.grid.match', None, f'<= {GRID_DEVIATION_LIMIT}', 0, False, detail),
                (f'{name}.grid.luma', None, f'< {LUMA_LIMIT}', 0, False, detail)]
    pixels = frame[background].astype(np.float32)
    deviation = np.max(np.abs(pixels - grid_model(frame.shape)[background]), axis=1)
    worst = float(np.percentile(deviation, 99))
    brightest = float(luma(pixels).max())
    calm = background & far_from_lines(frame.shape)
    base = np.median(frame[calm].astype(np.float32), axis=0) if calm.sum() >= MIN_PROFILE_PIXELS else None
    rows = [(f'{name}.grid.match', round(worst, 2), f'99th percentile channel deviation from grid <= {GRID_DEVIATION_LIMIT}',
             GRID_DEVIATION_LIMIT, worst <= GRID_DEVIATION_LIMIT, f'{count} background pixels'),
            (f'{name}.grid.luma', round(brightest, 2), f'every background pixel < {LUMA_LIMIT}', 0, brightest < LUMA_LIMIT)]
    rows.append(crossing_row(frame, background, name))
    if base is None:
        rows.append((f'{name}.grid.base', None, NAVY.tolist(), BASE_TOLERANCE, False))
        return rows
    rows.append((f'{name}.grid.base', [round(float(value), 1) for value in base], NAVY.tolist(), BASE_TOLERANCE,
                 bool(np.all(np.abs(base - NAVY) <= BASE_TOLERANCE))))
    for axis, image, mask in (('x', frame, background), ('y', frame.transpose(1, 0, 2), background.T)):
        summary = summarise_lines(line_measurements(axis_profile(image, mask), base))
        measurable = summary['major'] is not None and summary['minor'] is not None
        rows.append((f'{name}.grid.lines_{axis}', summary if measurable else None, expected_lines,
                     {'major': MAJOR_TOLERANCE, 'minor': MINOR_TOLERANCE, 'offset': OFFSET_TOLERANCE},
                     measurable and lines_valid(summary)))
    return rows


def crossing_row(frame, background, name):
    """Major crossings measured against nearby major line pixels: additive drawing shows as excess."""
    direction = GRID_COLOUR - NAVY
    rows = np.arange(frame.shape[0])
    columns = np.arange(frame.shape[1])
    major_x = (columns % MAJOR_PERIOD) < MAJOR_WIDTH
    major_y = (rows % MAJOR_PERIOD) < MAJOR_WIDTH
    calm_y = ((rows % MINOR_PERIOD) >= 10) & ((rows % MINOR_PERIOD) <= 30)
    crossings = background & major_y[:, None] & major_x[None, :]
    lines = background & calm_y[:, None] & major_x[None, :]
    expected = f'major crossing no brighter than its lines (excess <= {CROSSING_EXCESS})'
    if crossings.sum() < MIN_CROSSINGS or lines.sum() < MIN_PROFILE_PIXELS:
        return (f'{name}.grid.crossings', None, expected, CROSSING_EXCESS, False, f'{int(crossings.sum())} crossing pixels')
    opacity = (frame.astype(np.float32) - NAVY) @ direction / float(direction @ direction)
    excess = float(np.median(opacity[crossings]) - np.median(opacity[lines]))
    return (f'{name}.grid.crossings', round(excess, 4), expected, CROSSING_EXCESS, excess <= CROSSING_EXCESS,
            f'{int(crossings.sum())} crossing pixels')


def contain_rectangle(aspect):
    ratio = aspect[0] / aspect[1]
    box_width, box_height = CONTAIN_BOX
    width, height = (box_width, box_width / ratio) if ratio >= box_width / box_height else (box_height * ratio, box_height)
    return CENTRE[0] - width / 2, CENTRE[1] - height / 2, width, height


def file_rectangle(rectangle, file_size):
    left, top, width, height = rectangle
    scale = min(width / file_size[0], height / file_size[1])
    inner_width, inner_height = file_size[0] * scale, file_size[1] * scale
    return left + (width - inner_width) / 2, top + (height - inner_height) / 2, inner_width, inner_height


def edge_centre(frame, axis, expected, span):
    """Centre of the frame line near an expected edge: columns for axis 'x', rows for axis 'y'."""
    start, stop = int(span[0]), int(span[1])
    matches = []
    for position in range(int(round(expected)) - LINE_SEARCH, int(round(expected)) + LINE_SEARCH + 1):
        if not 0 <= position < (frame.shape[1] if axis == 'x' else frame.shape[0]):
            continue
        strip = frame[start:stop, position] if axis == 'x' else frame[position, start:stop]
        colour = np.median(strip.astype(np.float32), axis=0)
        if np.max(np.abs(colour - FRAME_LINE)) <= LINE_COLOUR_DISTANCE:
            matches.append(position)
    if not matches:
        return None
    runs = np.split(np.array(matches), np.flatnonzero(np.diff(matches) > 1) + 1)
    run = min(runs, key=lambda values: abs(values.mean() - expected))
    return float(run.mean()), int(run.size)


def measured_rectangle(frame, rectangle):
    left, top, width, height = rectangle
    rows = (top + .2 * height, top + .8 * height)
    columns = (left + .2 * width, left + .8 * width)
    half = FRAME_LINE_WIDTH / 2
    edges = [edge_centre(frame, 'x', left - half, rows), edge_centre(frame, 'x', left + width + half, rows),
             edge_centre(frame, 'y', top - half, columns), edge_centre(frame, 'y', top + height + half, columns)]
    if any(edge is None for edge in edges):
        return None, edges
    measured_left, measured_right, measured_top, measured_bottom = (edge[0] for edge in edges)
    return (measured_left + half, measured_top + half, measured_right - measured_left - FRAME_LINE_WIDTH,
            measured_bottom - measured_top - FRAME_LINE_WIDTH), edges


def filled_sides(frame, content, source):
    """Inner edge bands: wherever the fitted source is not navy, the frame must show picture, not grid."""
    left, top, width, height = (int(round(value)) for value in content)
    fitted = np.asarray(source.resize((width, height)), dtype=np.float32)
    model = grid_model(frame.shape)
    near, far = FILLED_BAND
    bands = {'left': (slice(0, height), slice(near, far)), 'right': (slice(0, height), slice(width - far, width - near)),
             'top': (slice(near, far), slice(0, width)), 'bottom': (slice(height - far, height - near), slice(0, width))}
    fractions = {}
    for side, (rows, columns) in bands.items():
        required = np.max(np.abs(fitted[rows, columns] - NAVY), axis=2) > SOURCE_EDGE_DEVIATION
        screen = (slice(top + rows.start, top + rows.stop), slice(left + columns.start, left + columns.stop))
        shown = np.max(np.abs(frame[screen].astype(np.float32) - model[screen]), axis=2) > SOURCE_EDGE_DEVIATION
        if required.shape != shown.shape or required.sum() < MIN_EDGE_PIXELS:
            fractions[side] = None
            continue
        fractions[side] = round(float(shown[required].mean()), 3)
    return fractions


def edge_rows(edges, name):
    widths = [None if edge is None else edge[1] for edge in edges]
    centres = [None if edge is None else round(edge[0], 1) for edge in edges]
    found = all(edge is not None for edge in edges)
    return [(f'{name}.frame_line', centres, 'line centres just outside the rectangle', LINE_SEARCH, found),
            (f'{name}.frame_line.width', widths, FRAME_LINE_WIDTH, LINE_WIDTH_TOLERANCE,
             found and all(abs(width - FRAME_LINE_WIDTH) <= LINE_WIDTH_TOLERANCE for width in widths))]


def contain_checks(frame, shot, file_size, name, source=None):
    """Geometry of a contain shot on one decoded frame; returns rows and the measured rectangle."""
    aspect = shot.get('aspect', [4, 3])
    rectangle = contain_rectangle(aspect)
    found, edges = measured_rectangle(frame, rectangle)
    expected = [round(value, 2) for value in rectangle]
    rows = edge_rows(edges, name)
    if found is None:
        for check, wanted in (('rectangle', expected), ('centre', list(CENTRE)), ('aspect', aspect[0] / aspect[1])):
            rows.append((f'{name}.contain.{check}', 'no frame line', wanted, GEOMETRY_TOLERANCE, False))
        return rows, rectangle
    measured = [round(value, 2) for value in found]
    rows.append((f'{name}.contain.rectangle', measured, expected, GEOMETRY_TOLERANCE,
                 all(abs(a - b) <= GEOMETRY_TOLERANCE for a, b in zip(found, rectangle))))
    centre = [found[0] + found[2] / 2, found[1] + found[3] / 2]
    rows.append((f'{name}.contain.centre', [round(value, 2) for value in centre], list(CENTRE), CENTRE_TOLERANCE,
                 all(abs(a - b) <= CENTRE_TOLERANCE for a, b in zip(centre, CENTRE))))
    ratio = found[2] / found[3] if found[3] else 0
    wanted = aspect[0] / aspect[1]
    rows.append((f'{name}.contain.aspect', round(ratio, 4), round(wanted, 4), f'{ASPECT_TOLERANCE:.1%}',
                 abs(ratio - wanted) <= wanted * ASPECT_TOLERANCE))
    if file_size is None or source is None:
        rows.append((f'{name}.contain.filled', None, 'file covers its letterboxed rectangle', FILLED_FRACTION, False))
    else:
        fractions = filled_sides(frame, file_rectangle(found, file_size), source)
        measurable = [value for value in fractions.values() if value is not None]
        rows.append((f'{name}.contain.filled', fractions,
                     f'>= {FILLED_FRACTION} of non-navy source edge pixels shown as picture', 0,
                     all(value >= FILLED_FRACTION for value in measurable)))
    return rows, found
