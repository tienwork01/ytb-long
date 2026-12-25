import numpy as np

from creature.surface import grid_faces

DASH, GAP, RADIUS = 0.62, 0.34, 0.056
DASH_POINTS, ROUND = 9, 8
PROFILE_BINS, LOOP_POINTS = 260, 1000
CLEARANCE = 0.05
TOWARD_CAMERA = np.array([0.0, -1.0, 0.0])


def travelled(path):
    return np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))])


def evenly_spaced(loop, count):
    closed = np.concatenate([loop, loop[:1]])
    distance = travelled(closed)
    even = np.linspace(0, distance[-1], count, endpoint=False)
    return np.stack([np.interp(even, distance, closed[:, axis]) for axis in range(2)], axis=1)


def smooth_loop(loop, passes=5):
    for _ in range(passes):
        loop = (np.roll(loop, 1, axis=0) + 2 * loop + np.roll(loop, -1, axis=0)) / 4
    return loop


def widened(loop, clearance):
    """Moves a loop outward; it must run along the top from nose to tail, then back below."""
    slope = np.roll(loop, -1, axis=0) - np.roll(loop, 1, axis=0)
    outward = np.stack([-slope[:, 1], slope[:, 0]], axis=1)
    return loop + clearance * outward / np.linalg.norm(outward, axis=1, keepdims=True)


class Silhouette:
    """The edge of an animal as the eye sees it, on an upright plane at a chosen distance."""

    def __init__(self, placed, eye, distance):
        self.eye, self.distance = eye, distance
        x = self.seen(placed)[:, 0]
        slices = np.digitize(x, np.linspace(x.min(), x.max(), PROFILE_BINS + 1)[1:-1])
        self.members = [inside for inside in (np.flatnonzero(slices == number) for number in range(PROFILE_BINS)) if len(inside)]

    def seen(self, points):
        return self.eye + (points - self.eye) * (self.distance / (points[..., 1:2] - self.eye[1]))

    def outline(self, placed):
        """A closed path around the animal, from the front of the head over the back to the flukes and home below."""
        across, _, up = self.seen(placed).T
        places = [across[self.members[0]].min(), *(across[inside].mean() for inside in self.members[1:-1]), across[self.members[-1]].max()]
        top = [(place, up[inside].max()) for place, inside in zip(places, self.members)]
        foot = [(place, up[inside].min()) for place, inside in zip(places, self.members)]
        front = (places[0], (top[0][1] + foot[0][1]) / 2)
        loop = widened(smooth_loop(evenly_spaced(np.array([front, *top, *foot[::-1]]), LOOP_POINTS)), CLEARANCE)
        loop = np.concatenate([loop, loop[:1]])
        return np.stack([loop[:, 0], np.full(len(loop), self.distance), loop[:, 1]], axis=1)


def dash_count(path):
    return int(travelled(path)[-1] / (DASH + GAP))


def dash_vertices(path, count):
    """Dashes spread evenly along the path; its start, the front of the head, is a gap, so dashes turn the corners."""
    distance = travelled(path)
    share = DASH / (DASH + GAP)
    along = (np.arange(count)[:, None] + 0.5 + np.linspace(-0.5 * share, 0.5 * share, DASH_POINTS)) * distance[-1] / count % distance[-1]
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
