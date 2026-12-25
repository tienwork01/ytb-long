import numpy as np

from creature.surface import Surface, grid_faces, merge_surfaces

VERTEBRA_COUNT = 141
RING_POINTS = 40
HEAD_SHARE = 6 / 54
TRUNK_SHARE = 36 / 54
WIDEST = 0.0155

PROFILE_ALONG = np.array([0.30, 0.10, 0.0, 0.02, 0.10, 0.26, 0.50, 0.74, 0.90, 0.98, 1.0, 0.90, 0.70])
PROFILE_RADIUS = np.array([0.05, 0.62, 0.90, 0.98, 1.0, 0.80, 0.70, 0.80, 1.0, 0.98, 0.90, 0.62, 0.05])


def height_share(position):
    return 0.50 + 0.50 * np.sin(np.pi * np.minimum(1, position * 0.82 + 0.14)) ** 0.8


def build_vertebra(start, length, radius):
    angle = np.linspace(0, 2 * np.pi, RING_POINTS, endpoint=False)
    along = start + PROFILE_ALONG[:, None] * length
    ring = PROFILE_RADIUS[:, None] * radius
    vertices = np.stack([np.broadcast_to(along, (len(PROFILE_ALONG), RING_POINTS)), ring * np.cos(angle), ring * np.sin(angle)], axis=-1).reshape(-1, 3)
    shade = np.repeat(PROFILE_RADIUS, RING_POINTS)
    return Surface(vertices, grid_faces(len(PROFILE_ALONG), RING_POINTS, wrap=True), shade, np.zeros(len(vertices)))


def build_spine():
    pitch = TRUNK_SHARE / VERTEBRA_COUNT
    return merge_surfaces(
        [
            build_vertebra(HEAD_SHARE + number * pitch, pitch * 0.74, WIDEST * height_share(number / (VERTEBRA_COUNT - 1)))
            for number in range(VERTEBRA_COUNT)
        ]
    )
