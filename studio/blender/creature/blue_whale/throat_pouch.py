from dataclasses import dataclass

import numpy as np

from creature.surface import Surface, grid_faces, smoothstep
from look import chosen_look
from creature.blue_whale.body import BELLY, CHIN_X, WAIST, half_width, profile, rounded

POUCH_ROWS, SKIN_POINTS, LINING_POINTS = 260, 560, 100
GROOVE_COUNT = 64
NAVEL_X = 0.56
HINGE = np.array([0.21, -0.030])
WIDEST_GAPE = np.radians(72)
JAW_OVERSHOOT = 1.06


@dataclass(frozen=True)
class Gulp:
    gape: float
    fill: float


def swing_jaw(points, gape):
    angle = gape * WIDEST_GAPE * (1 - smoothstep(0.13, 0.30, points[..., 0]))
    ahead, above = points[..., 0] - HINGE[0], points[..., 1] - HINGE[1]
    return np.stack([HINGE[0] + ahead * np.cos(angle) + above * np.sin(angle), HINGE[1] + above * np.cos(angle) + ahead * np.sin(angle)], axis=-1)


def bezier(controls, u):
    first, second, third, fourth = (np.asarray(control)[None, :] for control in controls)
    u = u[:, None]
    return (1 - u) ** 3 * first + 3 * (1 - u) ** 2 * u * second + 3 * (1 - u) * u**2 * third + u**3 * fourth


def pouch_edges(gulp):
    u = np.linspace(0, 1, POUCH_ROWS)
    x = CHIN_X + (NAVEL_X - CHIN_X) * u
    jaw_x = np.where(x < HINGE[0], HINGE[0] - (HINGE[0] - x) * JAW_OVERSHOOT, x)
    rim = swing_jaw(np.stack([jaw_x, profile(WAIST, x)], axis=-1), gulp.gape)
    clearance = 0.0018 - 0.006 * smoothstep(0.90, 1.0, u)
    slack = swing_jaw(np.stack([jaw_x, profile(BELLY, x) - clearance], axis=-1), gulp.gape * 0.999)
    chin, navel = slack[0], slack[-1]
    sag = np.array([0.08 + 0.06 * gulp.gape, -0.05 - 0.17 * gulp.fill * (1 - 0.55 * gulp.gape)])
    full = bezier((chin, chin + sag, navel + np.array([-0.17, -0.04 - 0.19 * gulp.fill]), navel), u)
    stretch = max(float(smoothstep(0, 0.35, gulp.gape)), float(smoothstep(0, 0.35, gulp.fill)))
    return x, rim, slack * (1 - stretch) + full * stretch


def pouch_section(gulp, across, depth_share):
    x, rim, keel = pouch_edges(gulp)
    swell = 1 + 0.95 * gulp.fill * np.sin(np.pi * np.linspace(0, 1, POUCH_ROWS)) ** 1.2
    sideways = half_width(x)[:, None] * across * (1 + (swell[:, None] - 1) * depth_share)
    centre = rim[:, None, :] + (keel - rim)[:, None, :] * depth_share[..., None]
    return np.stack([centre[..., 0], sideways, centre[..., 1]], axis=-1)


def pleat_ends(turn, row):
    if not chosen_look().natural:
        return 1 - smoothstep(0.90, 0.98, row)
    pleat = np.round(GROOVE_COUNT * turn / np.pi)
    end = 0.66 + 0.24 * np.sin(turn) ** 1.5 + 0.05 * np.sin(12.9 * pleat)
    return 1 - smoothstep(end - 0.16, end, row)


def tucked_rim(from_rim, row):
    if not chosen_look().natural:
        return 0.0
    return 0.05 * np.exp(-((from_rim / 0.16) ** 2)) * smoothstep(0.38, 0.52, row)


def pose_pouch(gulp):
    turn = np.linspace(0, np.pi, SKIN_POINTS)
    row = np.linspace(0, 1, POUCH_ROWS)[:, None]
    from_rim = np.minimum(turn, np.pi - turn)[None, :]
    pleated = smoothstep(0.10, 0.26, from_rim) * smoothstep(0.02, 0.06, row) * pleat_ends(turn[None, :], row)
    wander = 0.10 * np.sin(9 * row + 3 * turn[None, :]) + 0.05 * np.sin(23 * row + 11 * turn[None, :])
    strength = 0.70 + 0.30 * np.sin(37 * turn[None, :] + 5 * row)
    groove = (0.5 + 0.5 * np.cos(2 * GROOVE_COUNT * turn[None, :] + 2 * np.pi * wander)) ** 3 * strength * pleated
    inset = 1 - 0.030 * groove * (1 - 0.55 * gulp.fill)
    jawbone = 0.11 * np.exp(-((from_rim / 0.20) ** 2)) * (1 - smoothstep(0.28, 0.40, row))
    skin = pouch_section(gulp, rounded(np.cos(turn), 0.9)[None, :] * (inset + jawbone - tucked_rim(from_rim, row)), np.sin(turn)[None, :] ** 0.94 * inset)
    back = np.linspace(np.pi, 0, LINING_POINTS)
    lining = pouch_section(gulp, 0.93 * rounded(np.cos(back), 0.9)[None, :], np.broadcast_to(0.95 * np.sin(back) ** 0.94, (POUCH_ROWS, LINING_POINTS)))
    dark = np.concatenate([groove * (0.80 - 0.42 * gulp.fill), np.zeros((POUCH_ROWS, LINING_POINTS))], axis=1)
    return np.concatenate([skin, lining], axis=1).reshape(-1, 3), dark.ravel()


def build_pouch():
    vertices, dark = pose_pouch(Gulp(0, 0))
    columns = SKIN_POINTS + LINING_POINTS
    behind_lip = smoothstep(0.02, 0.05, np.linspace(0, 1, POUCH_ROWS))
    lining = np.outer(behind_lip, np.arange(columns) >= SKIN_POINTS).ravel()
    turn = np.linspace(0, np.pi, SKIN_POINTS)
    flank = 0.08 + 0.57 * np.exp(-((np.minimum(turn, np.pi - turn) / 0.38) ** 2))
    shade = np.tile(np.concatenate([flank, np.full(LINING_POINTS, 0.30)]), POUCH_ROWS)
    return Surface(vertices, grid_faces(POUCH_ROWS, columns, wrap=True), shade, dark), lining
