import numpy as np

from creature.surface import Surface
from creature.blue_whale.throat_pouch import HINGE, POUCH_ROWS, pose_pouch, pouch_section
from creature.blue_whale.body import CHIN_X

KRILL_COUNT = 45000
PATCH_COUNT = 60
SLICES = 90
SWALLOW_SECONDS = 0.7
OUT_OF_SIGHT = 1000.0
BODY = np.array([(-1, 0, 0.05), (0, 0.22, 0), (0, -0.22, 0), (0, 0, 0.26), (0, 0, -0.20), (1, 0, -0.25)])
SHELL = np.array([(0, 1, 3), (0, 3, 2), (0, 2, 4), (0, 4, 1), (5, 3, 1), (5, 2, 3), (5, 4, 2), (5, 1, 4)])


def scatter_swarm(generator, centre, spread):
    patches = generator.normal(0, 0.62, (PATCH_COUNT, 3)) * spread
    chosen = patches[generator.integers(PATCH_COUNT, size=KRILL_COUNT)]
    return np.asarray(centre) + chosen + generator.normal(0, 0.24, (KRILL_COUNT, 3)) * spread


def girth_by_slice(vertices):
    edges = np.linspace(CHIN_X, 1, SLICES + 1)
    slice_of = np.clip(np.digitize(vertices[:, 0], edges) - 1, 0, SLICES - 1)
    low, high, side = np.full(SLICES, np.inf), np.full(SLICES, -np.inf), np.zeros(SLICES)
    np.minimum.at(low, slice_of, vertices[:, 2])
    np.maximum.at(high, slice_of, vertices[:, 2])
    np.maximum.at(side, slice_of, np.abs(vertices[:, 1]))
    return edges, low, high, side


def girth_at(body_rest, gulp):
    return girth_by_slice(np.concatenate([body_rest, pose_pouch(gulp)[0][::7]]))


def push_aside(positions, girth, clearance):
    edges, low, high, side = girth
    slice_of = np.clip(np.digitize(positions[:, 0], edges) - 1, 0, SLICES - 1)
    middle = (low[slice_of] + high[slice_of]) / 2
    tall = (high[slice_of] - low[slice_of]) / 2 + clearance
    wide = side[slice_of] + clearance
    alongside = (positions[:, 0] > CHIN_X) & (positions[:, 0] < 1)
    radius = np.hypot(positions[:, 1] / wide, (positions[:, 2] - middle) / tall)
    touching = alongside & (radius < 1)
    scale = np.where(touching, 1 / np.maximum(radius, 0.05), 1)
    moved = np.stack([positions[:, 0], positions[:, 1] * scale, middle + (positions[:, 2] - middle) * scale], axis=1)
    return np.where(touching[:, None], moved, positions), touching


def ahead_or_swallowed(positions, girth):
    _, inside = push_aside(positions, girth, 0.0)
    straggling = (positions[:, 0] > HINGE[0] / 2) & ~inside
    return np.where(straggling[:, None], OUT_OF_SIGHT, positions)


class Swarm:
    """Whale frame: the whale is one unit long and the water streams past it."""

    def __init__(self, centre, spread, seed=11):
        self.generator = np.random.default_rng(seed)
        self.positions = scatter_swarm(self.generator, centre, spread)
        self.swallowed_at = np.full(KRILL_COUNT, np.inf)
        self.entry = np.zeros((KRILL_COUNT, 3))
        self.clearance = 0.004 + self.generator.exponential(0.016, KRILL_COUNT)
        self.seat_row = self.generator.integers(int(0.30 * POUCH_ROWS), int(0.72 * POUCH_ROWS), KRILL_COUNT)
        self.seat_depth = self.generator.uniform(0.15, 0.75, KRILL_COUNT)
        self.seat_across = self.generator.uniform(-0.5, 0.5, KRILL_COUNT)

    def seats(self, gulp):
        across, depth = np.meshgrid(np.array([0.0, 1.0]), np.array([0.0, 1.0]), indexing="ij")
        corners = pouch_section(gulp, across.ravel()[None, :], np.broadcast_to(depth.ravel(), (POUCH_ROWS, 4)))[self.seat_row]
        centre = corners[:, 0] * (1 - self.seat_depth[:, None]) + corners[:, 1] * self.seat_depth[:, None]
        centre[:, 1] = self.seat_across * corners[:, 2, 1]
        return centre

    def step(self, seconds, stream, gulp, girth):
        free = np.isinf(self.swallowed_at)
        self.positions[free, 0] += stream
        moved, touching = push_aside(self.positions, girth, self.clearance)
        caught = free & touching & (gulp.gape > 0.12) & (self.positions[:, 0] < HINGE[0])
        self.swallowed_at[caught] = seconds
        self.entry[caught] = self.positions[caught]
        self.positions = np.where((free & ~caught)[:, None], moved, self.positions)
        share = np.clip((seconds - self.swallowed_at) / SWALLOW_SECONDS, 0, 1)[:, None]
        inside = self.entry * (1 - share) + self.seats(gulp) * share
        self.positions = np.where(np.isinf(self.swallowed_at)[:, None], self.positions, inside)
        return self.positions.copy()


def swarm_surface(positions, size, seed=5):
    generator = np.random.default_rng(seed)
    yaw, pitch = generator.uniform(0, 2 * np.pi, KRILL_COUNT), generator.normal(0, 0.4, KRILL_COUNT)
    forward = np.stack([np.cos(yaw) * np.cos(pitch), np.sin(yaw) * np.cos(pitch), np.sin(pitch)], axis=1)
    sideways = np.stack([-np.sin(yaw), np.cos(yaw), np.zeros(KRILL_COUNT)], axis=1)
    axes = np.stack([forward, sideways, np.cross(forward, sideways)], axis=1)
    offsets = np.einsum("vk,nkc->nvc", BODY, axes) * size * generator.uniform(0.7, 1.2, KRILL_COUNT)[:, None, None]
    faces = (SHELL[None] + np.arange(KRILL_COUNT)[:, None, None] * len(BODY)).reshape(-1, 3)
    blank = np.zeros(KRILL_COUNT * len(BODY))
    return Surface((positions[:, None] + offsets).reshape(-1, 3), faces, blank, blank), offsets
