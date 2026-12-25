import numpy as np

CHUNK = 6000


def smooth_loop(corners, steps=14):
    """A closed curve through every corner, as a row of points."""
    corners = np.asarray(corners, dtype=float)
    first, third, fourth = (np.roll(corners, turn, axis=0)[:, None, :] for turn in (1, -1, -2))
    second, share = corners[:, None, :], np.linspace(0, 1, steps, endpoint=False)[None, :, None]
    square = 2 * first - 5 * second + 4 * third - fourth
    cube = 3 * (second - third) + fourth - first
    return (second + 0.5 * share * (third - first + share * (square + share * cube))).reshape(-1, 2)


def smooth_line(corners, steps=14):
    """An open curve through every corner."""
    corners = np.asarray(corners, dtype=float)
    extended = np.vstack([2 * corners[0] - corners[1], corners, 2 * corners[-1] - corners[-2]])
    return np.vstack([smooth_loop(extended, steps)[steps : -2 * steps], corners[-1:]])


def distance_to_line(points, line):
    """How far every point lies from an open row of points, and how far along the row its nearest place is."""
    start, step = line[:-1].astype(np.float32), np.diff(line, axis=0).astype(np.float32)
    squared = np.maximum(np.sum(step**2, axis=1), 1e-14)
    away, along = np.empty(len(points), np.float32), np.empty(len(points), np.float32)
    for low in range(0, len(points), CHUNK):
        offset = points[low : low + CHUNK, None, :].astype(np.float32) - start
        share = np.clip(np.sum(offset * step, axis=2) / squared, 0, 1)
        reach = np.sum((offset - share[..., None] * step) ** 2, axis=2)
        nearest = np.argmin(reach, axis=1)
        rows = np.arange(len(nearest))
        away[low : low + CHUNK] = np.sqrt(reach[rows, nearest])
        along[low : low + CHUNK] = (nearest + share[rows, nearest]) / len(step)
    return away, along


def is_inside(points, loop):
    inside = np.zeros(len(points), bool)
    for start, end in zip(loop, np.roll(loop, -1, axis=0)):
        if start[1] == end[1]:
            continue
        crosses = (start[1] > points[:, 1]) != (end[1] > points[:, 1])
        meets = start[0] + (points[:, 1] - start[1]) * (end[0] - start[0]) / (end[1] - start[1])
        inside ^= crosses & (points[:, 0] < meets)
    return inside


def depth_inside(points, loop):
    """Distance to a closed curve: positive inside it, negative outside."""
    away, _ = distance_to_line(points, np.vstack([loop, loop[:1]]))
    return np.where(is_inside(points, loop), away, -away)


def reach_at(loop, x):
    """The lowest and highest place of a closed curve at every x, and 0 for both where it does not reach."""
    lowest, highest = loop[:, 0].min(), loop[:, 0].max()
    known = lowest + (highest - lowest) * (0.5 - 0.5 * np.cos(np.linspace(0, np.pi, 160)[1:-1]))
    start, end = loop, np.roll(loop, -1, axis=0)
    step = np.where(end[:, 0] == start[:, 0], 1e-9, end[:, 0] - start[:, 0])
    share = (known[:, None] - start[:, 0]) / step
    met = (share >= 0) & (share <= 1)
    height = start[:, 1] + share * (end[:, 1] - start[:, 1])
    low, high = np.where(met, height, np.inf).min(axis=1), np.where(met, height, -np.inf).max(axis=1)
    return np.interp(x, known, low, left=0, right=0), np.interp(x, known, high, left=0, right=0)
