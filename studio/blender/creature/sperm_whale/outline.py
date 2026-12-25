import numpy as np

from creature.surface import grid_faces

DASH, GAP, RADIUS = 1.10, 0.80, 0.065
DASH_POINTS, ROUND = 7, 8
PROFILE_BINS = 110
CLEARANCE = 0.16
TOWARD_CAMERA = np.array([0.0, -1.0, 0.0])


def upper_edge(placed, floor):
    """Which vertices make the top edge of the animal as seen from the side, nose to tail."""
    x, height = placed[:, 0], placed[:, 2]
    bins = np.digitize(x, np.linspace(x.min(), x.max(), PROFILE_BINS + 1)[1:-1])
    members = [np.flatnonzero(bins == number) for number in range(PROFILE_BINS)]
    highest = [inside[np.argmax(height[inside])] for inside in members if len(inside)]
    return np.array([index for index in highest if height[index] > floor])


def smooth_path(path, passes=3):
    for _ in range(passes):
        path = np.concatenate([path[:1], (path[:-2] + 2 * path[1:-1] + path[2:]) / 4, path[-1:]])
    return path


def seen_on_plane(points, eye, distance):
    """Slides every point along its line of sight, so the outline is flat but looks the same."""
    return eye + (points - eye) * (distance / (points[:, 1] - eye[1]))[:, None]


def closed_outline(top, tail_end, waterline):
    """The top edge moved outward a little, then back along the water to the nose."""
    top = smooth_path(top)
    slope = np.gradient(top, axis=0)
    outward = np.stack([-slope[:, 2], np.zeros(len(top)), slope[:, 0]], axis=1)
    top = top + CLEARANCE * outward / np.linalg.norm(outward, axis=1, keepdims=True)
    nose, tail = top[0, 0] - 2 * CLEARANCE, tail_end + 2 * CLEARANCE
    plane = top[0, 1]
    return np.concatenate([top, [[tail, plane, waterline], [nose, plane, waterline]], top[:1]])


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
