import numpy as np

from creature.surface import Surface, grid_faces, merge_surfaces

FACE_STEPS = 150
RIM_STEPS = 30
AROUND = 420
HALF_THICKNESS = 0.30
HOLLOW = 0.285
RING_EDGES = np.array([0.10, 0.21, 0.29, 0.40, 0.46, 0.55, 0.65, 0.70, 0.78, 0.85, 0.895, 0.945, 0.98])
RING_DEPTHS = np.array([0.4, 0.9, 0.35, 1.0, 0.3, 0.6, 0.95, 0.4, 0.8, 0.5, 0.9, 0.45, 0.7])


def ripple(values, seed, octaves=5):
    generator = np.random.default_rng(seed)
    total = np.zeros_like(values)
    for octave in range(1, octaves + 1):
        total += np.sin(values * (2 * octave + generator.integers(0, 3)) + generator.uniform(0, 6.3)) / octave
    return total / octaves


def smooth_rise(radius):
    return np.clip((radius - 0.18) / 0.5, 0, 1)


def half_profile():
    radius = np.linspace(0.0, 1.0, FACE_STEPS)
    grooves = np.sum(RING_DEPTHS[:, None] * np.exp(-(((radius[None, :] - RING_EDGES[:, None]) / 0.011) ** 2)), axis=0)
    fine = 0.5 + 0.5 * np.sin(radius * 170 + 5 * np.sin(radius * 9))
    depth = HALF_THICKNESS - HOLLOW * (1 - radius**1.12) - 0.011 * grooves - 0.0025 * fine
    lit = 0.30 + 0.70 * radius**0.7
    return radius, depth, lit * (0.98 - 0.30 * np.clip(grooves, 0, 1) - 0.12 * fine)


def rim_profile():
    turn = np.linspace(0, np.pi, RIM_STEPS + 2)[1:-1]
    return 1 - 0.10 * np.sin(turn), HALF_THICKNESS * np.cos(turn), 0.55 + 0.35 * np.cos(2 * turn)


def full_profile():
    face_radius, face_depth, face_rings = half_profile()
    rim_radius, rim_depth, rim_shade = rim_profile()
    radius = np.concatenate([face_radius, rim_radius, face_radius[::-1]])
    depth = np.concatenate([face_depth, rim_depth, -face_depth[::-1]])
    return radius, depth, np.concatenate([face_rings, rim_shade, face_rings[::-1]])


def revolve(angle, seed, wrap):
    radius, depth, shade = full_profile()
    outline = 1 + 0.022 * ripple(angle, seed) - 0.05 * np.clip(ripple(angle * 3, seed + 1) - 0.32, 0, 1)
    spread = radius[:, None] * (1 + (outline - 1)[None, :] * radius[:, None] ** 3)
    on_rim = np.clip(1 - np.abs(depth) / HALF_THICKNESS, 0, 1)[:, None] * (radius[:, None] > 0.88)
    spread = spread - 0.018 * on_rim * np.abs(np.sin(angle * 46))[None, :]
    x, y = spread * np.cos(angle) + 0.03 * (1 - radius[:, None]), 0.93 * spread * np.sin(angle) - 0.02 * (1 - radius[:, None])
    z = depth[:, None] + 0.022 * ripple(angle * 2, seed + 2)[None, :] * radius[:, None]
    vertices = np.stack([x, y, np.broadcast_to(z, x.shape)], axis=-1).reshape(-1, 3)
    wander = angle[None, :] + 0.10 * ripple(radius * 11, seed + 5)[:, None]
    crack = np.clip(ripple(wander * 5, seed + 3) - 0.36, 0, 1) * smooth_rise(radius)[:, None]
    rays = 1 - 0.16 * smooth_rise(radius)[:, None] * np.clip(ripple(wander * 17, seed + 4) * 2.2, 0, 1)
    return Surface(vertices, grid_faces(len(radius), len(angle), wrap), (shade[:, None] * rays).ravel(), np.clip(crack * 2, 0, 1).ravel())


def build_vertebra_model(seed=3):
    return revolve(np.linspace(0, 2 * np.pi, AROUND, endpoint=False), seed, wrap=True)


def broken_wall(angle, seed):
    radius, depth, _ = half_profile()
    jag = angle + 0.05 * ripple(radius * 9, seed)
    x, y = radius * np.cos(jag) + 0.03 * (1 - radius), 0.93 * radius * np.sin(jag) - 0.02 * (1 - radius)
    across = np.linspace(-1, 1, 12)[:, None]
    vertices = np.stack([np.broadcast_to(x, (12, len(radius))), np.broadcast_to(y, (12, len(radius))), across * depth], axis=-1).reshape(-1, 3)
    return Surface(vertices, grid_faces(12, len(radius), wrap=False), np.full(len(vertices), 0.25), np.full(len(vertices), 0.2))


def build_fragment(start_degrees, end_degrees, seed=3):
    start, end = np.radians(start_degrees), np.radians(end_degrees)
    piece = revolve(np.linspace(start, end, int(AROUND * (end - start) / 6.283)), seed, wrap=False)
    return merge_surfaces([piece, broken_wall(start, seed), broken_wall(end, seed + 9)])
