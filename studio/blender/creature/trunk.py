import numpy as np

from creature.surface import Surface, grid_faces, smoothstep

RING_COUNT = 520
RING_POINTS = 144
TRUNK_END = 0.93

STATION_X = np.array([0, 0.012, 0.03, 0.06, 0.10, 0.16, 0.23, 0.31, 0.40, 0.50, 0.60, 0.70, 0.78, 0.84, 0.875, TRUNK_END])
STATION_TOP = np.array([0.012, 0.085, 0.145, 0.215, 0.29, 0.375, 0.445, 0.49, 0.50, 0.465, 0.38, 0.26, 0.16, 0.10, 0.075, 0.012])
STATION_BOTTOM = np.array([0.012, 0.055, 0.095, 0.165, 0.27, 0.38, 0.45, 0.49, 0.50, 0.47, 0.385, 0.26, 0.155, 0.095, 0.072, 0.012])
STATION_WIDTH = np.array([0.012, 0.075, 0.135, 0.215, 0.30, 0.375, 0.42, 0.44, 0.43, 0.385, 0.30, 0.20, 0.125, 0.105, 0.095, 0.008])

MOUTH_FRONT_X = 0.047
MOUTH_REACH = 0.058
MOUTH_HALF_ANGLE = np.radians(66)
MOUTH_LIP = 0.0024
MOUTH_GAPE = 0.0060
EYE_X = 0.068
EYE_HEIGHT = 0.30
GILL_FIRST_X = 0.182
GILL_SPACING = 0.0135
GILL_COUNT = 5


def interpolate_station(values, x):
    slopes = np.gradient(values, STATION_X)
    index = np.clip(np.searchsorted(STATION_X, x) - 1, 0, len(STATION_X) - 2)
    width = STATION_X[index + 1] - STATION_X[index]
    t = (x - STATION_X[index]) / width
    return (
        (2 * t**3 - 3 * t**2 + 1) * values[index]
        + (t**3 - 2 * t**2 + t) * width * slopes[index]
        + (-2 * t**3 + 3 * t**2) * values[index + 1]
        + (t**3 - t**2) * width * slopes[index + 1]
    )


def mouth_line(belly_angle):
    return MOUTH_FRONT_X + MOUTH_REACH * (belly_angle / MOUTH_HALF_ANGLE) ** 2.8


def mouth_mask(x, belly_angle):
    gap = x - mouth_line(belly_angle)
    width = np.where(gap > 0, MOUTH_LIP + MOUTH_GAPE * (1 - (belly_angle / MOUTH_HALF_ANGLE) ** 2).clip(0), MOUTH_LIP)
    inside = 1 - smoothstep(MOUTH_HALF_ANGLE * 0.93, MOUTH_HALF_ANGLE, belly_angle)
    return np.exp(-((gap / width) ** 4)) * inside


def gill_mask(x, height):
    mask = np.zeros_like(x)
    fade_above = 1 - smoothstep(0.10, 0.30, height)
    for number in range(GILL_COUNT):
        vertical = smoothstep(-0.70 + 0.05 * number, -0.50 + 0.05 * number, height) * fade_above
        line = GILL_FIRST_X + GILL_SPACING * number + 0.016 * height**2 - (0.004 + 0.0025 * number) * height
        mask = np.maximum(mask, np.exp(-(((x - line) / 0.0016) ** 2)) * vertical)
    return mask


def countershade(x, height):
    wobble = 0.030 * np.sin(x * 17 + 0.6) + 0.014 * np.sin(x * 41 + 1.3)
    boundary = -0.12 - 0.25 * smoothstep(0.05, 0.0, x) + 0.12 * smoothstep(0.6, 0.85, x) + wobble
    return smoothstep(boundary - 0.20, boundary + 0.20, height)


def eye_socket_mask(x, angle):
    lid = np.minimum(np.abs(angle - np.arcsin(EYE_HEIGHT)), np.abs(angle - (np.pi - np.arcsin(EYE_HEIGHT))))
    return np.exp(-((((x - EYE_X) / 0.0062) ** 2 + (lid / 0.17) ** 2) ** 2))


def cross_section(x, angle, depth):
    top, bottom, width = (interpolate_station(values, x) * depth for values in (STATION_TOP, STATION_BOTTOM, STATION_WIDTH))
    nose_tip = np.sqrt(np.clip(x / STATION_X[1], 0, 1))
    sine, cosine = np.sin(angle), np.cos(angle)
    height = np.sign(sine) * np.abs(sine) ** 0.94
    side = np.sign(cosine) * np.abs(cosine) ** 0.90
    return side * width * nose_tip, height * np.where(sine > 0, top, bottom) * nose_tip, height


def build_trunk(depth, has_gills=True):
    x_line = TRUNK_END * np.linspace(0, 1, RING_COUNT) ** 1.35
    angle_line = np.linspace(0, 2 * np.pi, RING_POINTS, endpoint=False)
    x, angle = np.meshgrid(x_line, angle_line, indexing="ij")
    lateral, vertical, height = cross_section(x, angle, depth)
    belly_angle = np.abs(np.angle(np.exp(1j * (angle + np.pi / 2))))
    mouth, gills = mouth_mask(x, belly_angle), gill_mask(x, height) * has_gills
    inset = 1 - 0.022 * mouth - 0.014 * gills
    vertices = np.stack([x, lateral * inset, vertical * inset], axis=-1).reshape(-1, 3)
    dark = np.maximum.reduce([0.92 * mouth, 0.55 * gills, 0.55 * eye_socket_mask(x, angle) * has_gills])
    return Surface(vertices, grid_faces(RING_COUNT, RING_POINTS, wrap=True), countershade(x, height).ravel(), dark.ravel())
