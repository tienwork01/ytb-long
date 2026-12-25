import numpy as np

from creature.fins import build_fin, fade_at_root, fin_plans
from creature.surface import merge_surfaces
from creature.trunk import EYE_HEIGHT, EYE_X, STATION_TOP, STATION_WIDTH, build_trunk, interpolate_station


def build_shark(fineness, see_through=False):
    depth = 1 / fineness
    plans = fade_at_root(fin_plans(depth)) if see_through else fin_plans(depth)
    return merge_surfaces([build_trunk(depth), *(build_fin(plan) for plan in plans)])


def eye_position(fineness, side):
    depth = 1 / fineness
    station = np.array([EYE_X])
    half_width = interpolate_station(STATION_WIDTH, station)[0] * depth
    top = interpolate_station(STATION_TOP, station)[0] * depth
    return np.array([EYE_X, side * half_width * 0.955, top * EYE_HEIGHT])
