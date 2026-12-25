import numpy as np

NEIGHBOURS = ((0, -1), (-1, -1), (-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1))


def trace_boundary(mask):
    padded = np.pad(mask, 1)
    start = tuple(np.argwhere(padded)[0])
    boundary, current, heading = [start], start, 0
    while True:
        for turn in range(8):
            direction = (heading + turn) % 8
            step = NEIGHBOURS[direction]
            candidate = (current[0] + step[0], current[1] + step[1])
            if padded[candidate]:
                heading = (direction + 6) % 8
                current = candidate
                break
        if current == start:
            return np.array(boundary)[:, ::-1] - 1
        boundary.append(current)


def smooth_closed(points, radius):
    offsets = np.arange(-3 * radius, 3 * radius + 1)
    weights = np.exp(-0.5 * (offsets / radius) ** 2)
    weights /= weights.sum()
    return sum(weight * np.roll(points, offset, axis=0) for offset, weight in zip(offsets, weights))
