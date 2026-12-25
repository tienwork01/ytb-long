import numpy as np

from creature.surface import grid_faces

DASH, GAP, RADIUS = 0.80, 0.52, 0.068
DASH_POINTS, ROUND = 7, 8
PROFILE_BINS = 110
CLEARANCE = 0.13
TOWARD_CAMERA = np.array([0.0, -1.0, 0.0])


def smooth_loop(loop, passes=3):
    for _ in range(passes):
        loop = (np.roll(loop, 1, axis=0) + 2 * loop + np.roll(loop, -1, axis=0)) / 4
    return loop


def widened(loop, clearance):
    """Moves a loop outward; it must run along the top from nose to tail, then back below."""
    slope = np.roll(loop, -1, axis=0) - np.roll(loop, 1, axis=0)
    outward = np.stack([-slope[:, 1], slope[:, 0]], axis=1)
    return loop + clearance * outward / np.linalg.norm(outward, axis=1, keepdims=True)


class Silhouette:
    """The edge of a floating animal as the eye sees it, on an upright plane at a chosen distance."""

    def __init__(self, placed, eye, distance):
        self.eye, self.distance = eye, distance
        x = placed[:, 0]
        slices = np.digitize(x, np.linspace(x.min(), x.max(), PROFILE_BINS + 1)[1:-1])
        self.members = [np.flatnonzero(slices == number) for number in range(PROFILE_BINS)]

    def seen(self, points):
        return self.eye + (points - self.eye) * (self.distance / (points[..., 1:2] - self.eye[1]))

    def outline(self, placed, water):
        """A closed path; its lower side is the waterline, given as the water height at every vertex."""
        top, foot = [], []
        for inside in self.members:
            points, level = placed[inside], water[inside]
            dry = np.flatnonzero(points[:, 2] > level)
            lowest = dry[np.argmin(self.seen(points[dry])[:, 2])] if len(dry) else np.argmax(points[:, 2] - level)
            shore = self.seen(np.array([points[:, 0].mean(), points[lowest, 1], level[lowest]]))
            peak = self.seen(points[dry])[:, 2].max() if len(dry) else shore[2]
            top.append((shore[0], max(peak, shore[2])))
            foot.append((shore[0], shore[2]))
        loop = widened(smooth_loop(np.array(top + foot[::-1])), CLEARANCE)
        loop = np.concatenate([loop, loop[:1]])
        return np.stack([loop[:, 0], np.full(len(loop), self.distance), loop[:, 1]], axis=1)


def travelled(path):
    return np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))])


def dash_count(path):
    return int(travelled(path)[-1] / (DASH + GAP))


def dash_vertices(path, count):
    distance = travelled(path)
    along = (np.arange(count)[:, None] + np.linspace(0, DASH / (DASH + GAP), DASH_POINTS)) * distance[-1] / count
    points = np.stack([np.interp(along, distance, path[:, axis]) for axis in range(3)], axis=-1)
    direction = np.gradient(points, axis=1)
    direction /= np.linalg.norm(direction, axis=-1, keepdims=True)
    beside = np.cross(direction, TOWARD_CAMERA)
    turn = np.linspace(0, 2 * np.pi, ROUND, endpoint=False)[:, None]
    ring = np.cos(turn) * beside[:, :, None, :] + np.sin(turn) * TOWARD_CAMERA
    return (points[:, :, None, :] + RADIUS * ring).reshape(-1, 3)


def dash_faces(count):
    one = grid_faces(DASH_POINTS, ROUND, wrap=True)
    return np.concatenate([one + number * DASH_POINTS * ROUND for number in range(count)])
