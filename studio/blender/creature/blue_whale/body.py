import numpy as np

from creature.fins import FinPlan, build_fin
from creature.surface import Surface, grid_faces, merge_surfaces, smoothstep
from look import chosen_look

BODY_ROWS, BODY_POINTS = 420, 160
BALEEN_COLUMNS, BALEEN_ROWS = 700, 10
BODY_END, CHIN_X = 0.948, -0.004
EYE_POSITION = np.array([0.205, 0.0565, -0.011])
FLIPPER_ROOT_Y, FLIPPER_REACH = 0.055, 0.085

STATIONS = np.array([-0.004, 0.02, 0.05, 0.10, 0.16, 0.21, 0.30, 0.45, 0.60, 0.75, 0.88, 0.948])
BACK = np.array([0.002, 0.008, 0.014, 0.024, 0.035, 0.042, 0.054, 0.060, 0.051, 0.036, 0.022, 0.0035])
WAIST = np.array([-0.003, -0.004, -0.005, -0.007, -0.013, -0.030, -0.022, -0.012, -0.005, 0.0, 0.001, 0.001])
BELLY = np.array([-0.007, -0.022, -0.035, -0.050, -0.061, -0.067, -0.072, -0.070, -0.053, -0.033, -0.017, -0.0030])
HALF_WIDTH = np.array([0.030, 0.036, 0.043, 0.051, 0.057, 0.061, 0.066, 0.066, 0.051, 0.030, 0.014, 0.006])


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


def half_width(x):
    return profile(HALF_WIDTH, x) * np.sqrt(np.clip((x - CHIN_X) / 0.035, 0, 1))


def rounded(value, power):
    return np.sign(value) * np.abs(value) ** power


def build_body():
    x_line = CHIN_X + (BODY_END - CHIN_X) * np.linspace(0, 1, BODY_ROWS) ** 1.25
    angles = np.linspace(0, 2 * np.pi, BODY_POINTS, endpoint=False)
    x, angle = np.meshgrid(x_line, angles, indexing="ij")
    waist = profile(WAIST, x)
    behind_jaw = smoothstep(0.19, 0.37, x)
    underside = (waist + 0.004) * (1 - behind_jaw) + profile(BELLY, x) * behind_jaw
    sine = np.sin(angle)
    ridge = 0.004 * np.exp(-((np.cos(angle) / 0.16) ** 2)) * (sine > 0) * smoothstep(0.02, 0.08, x) * (1 - smoothstep(0.17, 0.22, x))
    reach = np.where(sine > 0, profile(BACK, x) - waist, waist - underside)
    height = waist + rounded(sine, 0.94) * reach + ridge
    vertices = np.stack([x, half_width(x) * rounded(np.cos(angle), 0.9), height], axis=-1).reshape(-1, 3)
    lining = (sine < -0.15) * (1 - smoothstep(0.30, 0.34, x))
    return Surface(vertices, grid_faces(BODY_ROWS, BODY_POINTS, wrap=True), smoothstep(-0.6, 0.5, sine).ravel(), np.zeros(x.size)), lining.ravel()


def notched(fluke):
    x, y, _ = fluke.vertices.T
    notch = 0.020 * np.exp(-((y / 0.020) ** 2)) * smoothstep(0.935, 0.977, x)
    fluke.vertices[:, 0] -= notch
    return fluke


def flipper_plan(side):
    if chosen_look().natural:
        return FinPlan(root=(0.285, side * 0.050, -0.022), direction=(0.42, side * 0.75, -0.30), root_chord=0.038, span=0.118, sweep=0.050, tip_chord=0.007, thickness=0.17, droop=0.32)
    return FinPlan(root=(0.285, side * 0.055, -0.016), direction=(0.25, side * 0.75, -0.42), root_chord=0.036, span=0.105, sweep=0.060, tip_chord=0.008)


def scull(fins, seconds):
    x, y, _ = fins.T
    reach = np.clip((np.abs(y) - FLIPPER_ROOT_Y) / FLIPPER_REACH, 0, 1) * (x < 0.5)
    lift = 0.016 * np.sin(0.8 * seconds) + 0.006 * np.sin(1.7 * seconds + 1.0)
    return fins + np.outer(reach**1.5 * lift, (0.0, 0.0, 1.0))


def build_fins():
    flukes = [FinPlan(root=(0.915, 0, 0), direction=(0, side, 0.03), root_chord=0.062, span=0.125, sweep=0.060, tip_chord=0.010, thickness=0.10) for side in (-1, 1)]
    flippers = [flipper_plan(side) for side in (-1, 1)]
    dorsal = FinPlan(root=(0.745, 0, 0.034), direction=(0, 0, 1), root_chord=0.022, span=0.014, sweep=0.016, tip_chord=0.005)
    return merge_surfaces([*(notched(build_fin(plan)) for plan in flukes), *(build_fin(plan) for plan in (*flippers, dorsal))])


def build_baleen():
    x_line = np.linspace(0.008, 0.192, BALEEN_COLUMNS)
    x, down = np.meshgrid(x_line, np.linspace(0, 1, BALEEN_ROWS), indexing="ij")
    reach = 0.046 * np.sin(np.pi * np.clip((x + 0.03) / 0.235, 0, 1)) ** 0.8
    reach = np.minimum(reach, 0.72 * (profile(WAIST, x) - profile(BELLY, x)))
    plate_edge = np.sin(np.arange(BALEEN_COLUMNS) * np.pi / 5)[:, None]
    plates = 0.0022 * plate_edge * (0.4 + down)
    ragged = 1 - 0.10 * np.random.default_rng(3).random(BALEEN_COLUMNS)[:, None] * down
    height = profile(WAIST, x) + 0.004 - reach * down * ragged
    racks = [Surface(np.stack([x, side * (half_width(x) * (0.88 - 0.40 * down) + plates), height], axis=-1).reshape(-1, 3), grid_faces(BALEEN_COLUMNS, BALEEN_ROWS, wrap=False), (0.45 * down + 0.55 * (plate_edge > 0.3)).ravel(), np.zeros(x.size)) for side in (-1, 1)]
    return merge_surfaces(racks)
