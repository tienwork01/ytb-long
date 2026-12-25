from dataclasses import replace

import numpy as np

from creature.fins import FinPlan, airfoil, build_fin
from creature.surface import Surface, grid_faces, merge_surfaces, smoothstep

BODY_ROWS, BODY_POINTS = 620, 220
JAW_ROWS, JAW_POINTS = 120, 40
FLUKE_STEPS = 121
BODY_END = 0.955
SNOUT_DEPTH, SNOUT_BLUNTNESS, SNOUT_MIDDLE = 0.036, 4.6, 0.012
JAW_TIP, JAW_HINGE = 0.072, 0.320
BLOWHOLE = np.array([0.026, -0.017])
EYE_X, EYE_SINE = 0.262, -0.50
FLUKE_FRONT, FLUKE_HALF_SPAN = 0.880, 0.135

STATIONS = np.array([0.0, 0.03, 0.08, 0.15, 0.22, 0.30, 0.36, 0.44, 0.54, 0.64, 0.74, 0.83, 0.90, 0.955])
BACK = np.array([0.074, 0.079, 0.084, 0.087, 0.086, 0.079, 0.080, 0.089, 0.087, 0.075, 0.055, 0.036, 0.021, 0.008])
BELLY = np.array([-0.036, -0.042, -0.048, -0.054, -0.062, -0.082, -0.098, -0.108, -0.102, -0.083, -0.057, -0.036, -0.021, -0.008])
HALF_WIDTH = np.array([0.042, 0.048, 0.054, 0.058, 0.061, 0.067, 0.075, 0.081, 0.074, 0.057, 0.036, 0.020, 0.012, 0.006])
DRAWN_KNUCKLES, DRAWN_SNOUT, DRAWN_FLUKES, HAZE_DEPTH = 0.35, 0.014, 0.2, 0.045
KNUCKLES = ((0.728, 0.0070), (0.760, 0.0065), (0.789, 0.0055), (0.818, 0.0045), (0.844, 0.0035))


def profile(values, x):
    slopes = np.gradient(values, STATIONS)
    index = np.clip(np.searchsorted(STATIONS, x) - 1, 0, len(STATIONS) - 2)
    width = STATIONS[index + 1] - STATIONS[index]
    t = np.clip((x - STATIONS[index]) / width, 0, 1)
    return (
        (2 * t**3 - 3 * t**2 + 1) * values[index]
        + (t**3 - 2 * t**2 + t) * width * slopes[index]
        + (-2 * t**3 + 3 * t**2) * values[index + 1]
        + (t**3 - t**2) * width * slopes[index + 1]
    )


def rounded(value, power):
    return np.sign(value) * np.abs(value) ** power


def blunt_snout(x, depth):
    ahead = np.clip(1 - x / depth, 0, 1)
    return (1 - ahead**SNOUT_BLUNTNESS) ** (1 / SNOUT_BLUNTNESS)


def hump_and_knuckles(x, knuckles):
    hump = 0.0155 * smoothstep(0.565, 0.658, x) * (1 - smoothstep(0.652, 0.738, x))
    return hump + knuckles * sum(height * np.exp(-(((x - middle) / 0.0105) ** 2)) for middle, height in KNUCKLES)


def cross_section(x, angle, knuckles=1.0):
    sine, cosine = np.sin(angle), np.cos(angle)
    in_head = 1 - smoothstep(0.24, 0.36, x)
    corner = 1 - 0.26 * in_head
    chin = 1 - 0.50 * in_head * np.clip(-sine, 0, 1) ** 1.6
    side = profile(HALF_WIDTH, x) * rounded(cosine, corner) * chin
    reach = np.where(sine > 0, profile(BACK, x), -profile(BELLY, x))
    height = rounded(sine, corner) * reach
    ridge = hump_and_knuckles(x, knuckles) * np.exp(-((cosine / 0.24) ** 2)) * (sine > 0)
    return side, height + ridge


def blowhole_marks(x, side, height):
    along, across = x - BLOWHOLE[0], side - BLOWHOLE[1]
    on_top = height > 0.03
    slit = np.exp(-((along / 0.011) ** 4) - (((across - 0.10 * along) / 0.0022) ** 2)) * on_top
    mound = np.exp(-((along / 0.020) ** 2) - ((across / 0.014) ** 2)) * on_top
    return slit, mound


def build_trunk(knuckles=1.0, snout=SNOUT_DEPTH):
    x_line = BODY_END * np.linspace(0, 1, BODY_ROWS) ** 1.45
    x, angle = np.meshgrid(x_line, np.linspace(0, 2 * np.pi, BODY_POINTS, endpoint=False), indexing="ij")
    side, height = cross_section(x, angle, knuckles)
    closing = blunt_snout(x, snout)
    side, height = side * closing, SNOUT_MIDDLE + (height - SNOUT_MIDDLE) * closing
    slit, mound = blowhole_marks(x, side, height)
    receding = 0.012 * smoothstep(0.045, -0.045, height) * (1 - smoothstep(0.0, 0.10, x))
    vertices = np.stack([x + receding, side, height + 0.0045 * mound - 0.002 * slit], axis=-1).reshape(-1, 3)
    lip = np.exp(-(((np.sin(angle) + 0.80) / 0.10) ** 2)) * smoothstep(0.05, 0.08, x) * (1 - smoothstep(0.25, 0.28, x))
    socket = np.exp(-(((x - EYE_X) / 0.0065) ** 2) - (((np.sin(angle) - EYE_SINE) / 0.055) ** 2))
    dark = np.maximum(slit, 0.55 * socket)
    shade = smoothstep(-0.9, 0.2, np.sin(angle))
    return Surface(vertices, grid_faces(BODY_ROWS, BODY_POINTS, wrap=True), shade.ravel(), dark.ravel()), lip.ravel()


def build_jaw():
    share, angle = np.meshgrid(np.linspace(0, 1, JAW_ROWS), np.linspace(0, 2 * np.pi, JAW_POINTS, endpoint=False), indexing="ij")
    x = JAW_TIP + (JAW_HINGE - JAW_TIP) * share
    tip = np.sqrt(np.clip(1 - np.clip(1 - share / 0.08, 0, 1) ** 2, 0, 1))
    half_width = (0.0085 + 0.020 * smoothstep(0.45, 1.0, share)) * tip
    half_height = (0.0085 + 0.007 * smoothstep(0.3, 1.0, share)) * tip
    middle = profile(BELLY, x) - 0.0055 + 0.026 * smoothstep(0.62, 1.0, share)
    side, height = half_width * rounded(np.cos(angle), 0.85), middle + half_height * rounded(np.sin(angle), 0.85)
    pale = 0.9 * smoothstep(-0.2, 0.7, np.sin(angle)) * (1 - smoothstep(0.62, 0.85, share))
    vertices = np.stack([x, side, height], axis=-1).reshape(-1, 3)
    return Surface(vertices, grid_faces(JAW_ROWS, JAW_POINTS, wrap=True), np.full(x.size, 0.45), np.zeros(x.size)), pale.ravel()


def build_flukes():
    along, thickness = airfoil()
    outward = np.linspace(-1, 1, FLUKE_STEPS)[:, None]
    share = np.abs(outward)
    leading = FLUKE_FRONT + 0.074 * share**1.10 + 0.022 * share**5
    trailing = 1.002 - 0.034 * np.exp(-((share / 0.085) ** 2)) - 0.030 * share**2
    rounding = np.sqrt(np.clip(1 - np.clip((share - 0.86) / 0.14, 0, 1) ** 2, 0, 1))
    chord = (trailing - leading) * rounding
    x = trailing - chord + chord * along[None, :]
    swelling = 0.085 + 0.16 * np.exp(-((share / 0.16) ** 2))
    lift = 0.5 * swelling * chord * thickness[None, :]
    height = lift - 0.006 * share**2
    vertices = np.stack([x, np.broadcast_to(outward * FLUKE_HALF_SPAN, x.shape), height], axis=-1).reshape(-1, 3)
    return Surface(vertices, grid_faces(FLUKE_STEPS, len(along), wrap=True), np.where(lift > 0, 1.0, 0.7).ravel(), np.zeros(x.size))


def flipper_plan(side):
    return FinPlan(
        root=(0.335, side * 0.058, -0.058),
        direction=(0.45, side * 0.62, -0.55),
        root_chord=0.046,
        span=0.086,
        sweep=0.020,
        tip_chord=0.026,
        thickness=0.15,
        droop=0.10,
    )


def eye_position(side):
    half, height = cross_section(np.array(EYE_X), np.array(np.arcsin(EYE_SINE)))
    return np.array([EYE_X, side * float(half) * 0.985, float(height)])


def build_sperm_whale():
    """Returns the animal, nose at x = 0 and fluke tips near x = 1, and how pale each vertex is."""
    trunk, lip = build_trunk()
    jaw, pale_jaw = build_jaw()
    fins = merge_surfaces([build_flukes(), *(build_fin(flipper_plan(side)) for side in (-1, 1))])
    return merge_surfaces([trunk, jaw, fins]), np.concatenate([lip, pale_jaw, np.zeros(len(fins.vertices))])


def build_drawn_whale(waterline):
    """The part of the animal above a waterline fixed to its body, to be drawn over the sea.

    waterline gives the height of the cut, in body lengths, at a distance x behind the nose and y to the side.
    The shade is the height above the cut, from 0 to 1. Dashes cannot follow small shapes, so the knuckles are
    softer, the head is squarer, and the flukes are narrow: spread out, their far side stands up like a bump.
    The drawing ends where the back goes under, as the measured whale does for the eye.
    """
    trunk, _ = build_trunk(DRAWN_KNUCKLES, DRAWN_SNOUT)
    flukes = build_flukes()
    whole = merge_surfaces([trunk, replace(flukes, vertices=flukes.vertices * (1, DRAWN_FLUKES, 1))])
    x, side, height = whole.vertices.T
    x = np.minimum(x, x[height > waterline(x, side)].max())
    cut = waterline(x, side)
    above = np.maximum(height - cut, 0)
    return replace(whole, vertices=np.stack([x, side, cut + above], axis=1), shade=np.clip(above / HAZE_DEPTH, 0, 1))
