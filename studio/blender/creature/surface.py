from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Surface:
    vertices: np.ndarray
    faces: np.ndarray
    shade: np.ndarray
    dark: np.ndarray


def smoothstep(low, high, value):
    t = np.clip((value - low) / (high - low), 0, 1)
    return t * t * (3 - 2 * t)


def grid_faces(rows, columns, wrap):
    row, column = np.meshgrid(np.arange(rows - 1), np.arange(columns if wrap else columns - 1), indexing="ij")
    following = (column + 1) % columns
    corners = (row * columns + column, row * columns + following, (row + 1) * columns + following, (row + 1) * columns + column)
    return np.stack([corner.ravel() for corner in corners], axis=1)


def merge_surfaces(surfaces):
    offsets = np.cumsum([0] + [len(surface.vertices) for surface in surfaces[:-1]])
    return Surface(
        np.concatenate([surface.vertices for surface in surfaces]),
        np.concatenate([surface.faces + offset for surface, offset in zip(surfaces, offsets)]),
        np.concatenate([surface.shade for surface in surfaces]),
        np.concatenate([surface.dark for surface in surfaces]),
    )
