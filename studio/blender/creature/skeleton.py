import numpy as np

from creature.fins import fin_outline, fin_plans
from creature.spine import HEAD_SHARE, TRUNK_SHARE, WIDEST, build_vertebra, height_share
from creature.surface import Surface, grid_faces, merge_surfaces
from creature.trunk import MOUTH_HALF_ANGLE, cross_section, mouth_line

TUBE_SIDES = 12
TAIL_VERTEBRAE = 40
TAIL_TIP = 0.915
NECK_START = 0.097
TOOTH_COUNT = 30
TOOTH_LENGTH = 0.0095
TOOTH_LIFT = 0.72
RAY_PLACES = np.linspace(0.14, 0.80, 8)

CRANIUM_X = np.array([0.020, 0.030, 0.042, 0.050, 0.058, 0.068, 0.078, 0.088, 0.097, 0.104])
CRANIUM_Z = np.array([0.003, 0.004, 0.006, 0.008, 0.009, 0.009, 0.007, 0.005, 0.002, 0.0])
CRANIUM_RADIUS = np.array([0.0008, 0.0020, 0.0034, 0.0075, 0.0110, 0.0085, 0.0120, 0.0140, 0.0125, 0.0085])
GILL_ARCH_X = 0.128 + 0.0135 * np.arange(5)


def rings_to_surface(rings):
    count, sides = rings.shape[:2]
    blank = np.zeros(count * sides)
    return Surface(rings.reshape(-1, 3), grid_faces(count, sides, wrap=True), blank + 1, blank)


def build_tube(points, radii):
    points = np.asarray(points, dtype=float)
    tangent = np.gradient(points, axis=0)
    tangent /= np.linalg.norm(tangent, axis=1, keepdims=True)
    across = np.cross(tangent, np.where(np.abs(tangent[:, 2:]) > 0.9, (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)))
    across /= np.linalg.norm(across, axis=1, keepdims=True)
    upward = np.cross(across, tangent)
    angle = np.linspace(0, 2 * np.pi, TUBE_SIDES, endpoint=False)
    ring = np.cos(angle)[None, :, None] * across[:, None] + np.sin(angle)[None, :, None] * upward[:, None]
    return rings_to_surface(points[:, None] + ring * np.broadcast_to(radii, len(points))[:, None, None])


def inferred_vertebrae():
    tail_start = HEAD_SHARE + TRUNK_SHARE
    edges = tail_start + (TAIL_TIP - tail_start) * np.linspace(0, 1, TAIL_VERTEBRAE + 1) ** 0.9
    radii = np.linspace(WIDEST * height_share(1.0), 0.003, TAIL_VERTEBRAE)
    tail = [build_vertebra(start, 0.74 * (end - start), radius) for start, end, radius in zip(edges, edges[1:], radii)]
    neck = [build_vertebra(start, 0.0034, 0.0095) for start in np.arange(NECK_START, HEAD_SHARE - 0.003, 0.0046)]
    return tail + neck


def mouth_curve(depth, belly_angle):
    x = mouth_line(np.abs(belly_angle))
    y, z = cross_section(x, belly_angle - np.pi / 2, depth)[:2]
    return np.stack([x, y, z], axis=-1)


def build_jaws(depth):
    share = np.abs(np.linspace(-1, 1, 61))
    belly_angle = np.linspace(-1, 1, 61) * MOUTH_HALF_ANGLE * 1.02
    lips = mouth_curve(depth, belly_angle) * (1, 0.84, 0.90)
    radii = (0.0030 + 0.0040 * share**1.4) * np.sqrt(1.02 - share**10)
    rise = 0.0060 * np.exp(-(((share - 0.78) / 0.16) ** 2))
    upper = np.stack([0 * share + 0.004, 0 * share, 0.0050 + rise], axis=1)
    lower = np.stack([0.009 - 0.004 * share, 0 * share, -0.0035 - 0.45 * rise], axis=1)
    return [build_tube(lips + upper, 0.9 * radii), build_tube(lips + lower, 1.05 * radii)]


def build_gill_arches(depth):
    arches = []
    for x in GILL_ARCH_X:
        for side_angles in ((-0.25, -1.35), (np.pi + 0.25, np.pi + 1.35)):
            angle = np.linspace(*side_angles, 24)
            place = x + 0.010 * np.sin(np.linspace(0, np.pi, 24))
            lateral, vertical = cross_section(place, angle, depth)[:2]
            arches.append(build_tube(np.stack([place, 0.62 * lateral, 0.66 * vertical], axis=1), 0.0019 * np.sqrt(np.sin(np.linspace(0.08, np.pi - 0.08, 24)))))
    return arches


def build_fin_rays(plan):
    span_fraction = np.linspace(0.06, 0.70, 9)
    leading, chord = fin_outline(plan, span_fraction)
    direction = np.asarray(plan.direction, dtype=float)
    direction /= np.linalg.norm(direction)
    stem = np.asarray(plan.root) + (plan.span * span_fraction)[:, None] * direction
    thickness = 0.016 * plan.root_chord * np.linspace(1, 0.12, len(span_fraction))
    return [build_tube(stem + np.outer(leading + chord * place, (1.0, 0.0, 0.0)), thickness) for place in RAY_PLACES]


def build_cartilage(fineness):
    depth = 1 / fineness
    cranium = build_tube(np.stack([CRANIUM_X, 0 * CRANIUM_X, CRANIUM_Z], axis=1), CRANIUM_RADIUS)
    rays = [ray for plan in fin_plans(depth) for ray in build_fin_rays(plan)]
    return merge_surfaces([*inferred_vertebrae(), cranium, *build_jaws(depth), *build_gill_arches(depth), *rays])


def build_teeth(fineness):
    fine_angle = np.linspace(-0.90, 0.90, 400) * MOUTH_HALF_ANGLE
    travelled = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(mouth_curve(1 / fineness, fine_angle), axis=0), axis=1))])
    belly_angle = np.interp(np.linspace(0, travelled[-1], TOOTH_COUNT), travelled, fine_angle)
    lips = mouth_curve(1 / fineness, belly_angle)
    along = np.gradient(lips, axis=0)
    outward = np.stack([-0.3 * np.cos(belly_angle), np.sin(belly_angle), 0 * belly_angle], axis=1)
    length = TOOTH_LENGTH * (1 - 0.55 * (belly_angle / MOUTH_HALF_ANGLE) ** 2)
    teeth = []
    for place, step, out, reach in zip(lips, along, outward, length):
        root = place * (1, 0.92, 1) + (0, 0, 0.0016 + TOOTH_LIFT * reach)
        base = root + np.array([0.46 * step, 0.0011 * out, -0.46 * step, -0.0011 * out])
        tip = root + 0.0006 * out + (0.10 * reach, 0, -reach)
        teeth.append(rings_to_surface(np.stack([base, 0.45 * base + 0.55 * tip, 0.02 * base + 0.98 * tip])))
    return merge_surfaces(teeth)
