import numpy as np

from creature.surface import Surface, grid_faces, merge_surfaces
from ocean.ghost import cartilage_material, fossil_material
from ocean.scene import Placement, surface_to_object
from ocean.stone import fossil_stone
from shots.bodies import LENGTH, STOUT, XrayShark, light_water
from shots.fossils import light_fossil
from shots.stage import CLEAR_WATER, CameraKey, Stage

RAKER_COUNT = 64
RAKER_ROWS, RAKER_SIDES = 36, 10
COMB_SITES = ((-1.3, 0.1, -0.75, 0.62), (-0.2, -0.3, -0.95, 0.75), (0.9, 0.2, -0.80, 0.55))


def build_raker(position, reach):
    along = np.linspace(0, 1, RAKER_ROWS)[:, None]
    turn = np.linspace(0, 2 * np.pi, RAKER_SIDES, endpoint=False)[None, :]
    girth = 0.011 * (1 - along) ** 0.6 + 0.0015
    lean = 0.32 * along**2.2
    vertices = np.stack([position + 0.75 * lean + girth * np.cos(turn), 1.8 * girth * np.sin(turn) - 0.10 * along, reach * along - 0.18 * lean + 0 * turn], axis=-1)
    shade = np.repeat(0.75 + 0.25 * along, RAKER_SIDES, axis=1)
    return Surface(vertices.reshape(-1, 3), grid_faces(RAKER_ROWS, RAKER_SIDES, wrap=True)[:, ::-1], shade.ravel(), np.zeros(shade.size))


def build_comb():
    spread = np.linspace(-1, 1, RAKER_COUNT)
    wobble = np.random.default_rng(4).uniform(0.93, 1.05, RAKER_COUNT)
    return merge_surfaces([build_raker(position, (1.05 - 0.45 * position**2) * factor) for position, factor in zip(spread, wobble)])


def gill_rakers(samples):
    stage = Stage(samples, lens=60, snow=False)
    comb = surface_to_object("comb", build_comb(), fossil_stone(CLEAR_WATER))
    comb.location, comb.scale = (0.45, 0, -0.75), (1.5,) * 3
    light_fossil(strength=1.2)
    keys = [CameraKey(0, (2.4, -5.2, 0.2), (0.1, 0, 0.1)), CameraKey(18, (-1.6, -6.2, 0.7), (-0.1, 0, 0.1))]
    return lambda seconds: stage.advance(seconds, keys)


def last_meal(samples):
    stage = Stage(samples, lens=38)
    light_water()
    placement = Placement(LENGTH, (-7.6, 0, 0))
    shark = XrayShark(STOUT, placement, opacity=0.24)
    shark.spine.data.materials[0] = cartilage_material()
    for x, y, z, size in COMB_SITES:
        surface = build_comb()
        comb = surface_to_object("meal", surface, fossil_material(0.5))
        comb.location, comb.scale = (x, y, z), (size,) * 3
        comb.rotation_euler = (0.5 * y, 0.6 * x, 0.4)
    keys = [CameraKey(0, (-8.0, -14.5, 0.8), (-1.2, 0, 0)), CameraKey(9, (-1.2, -7.4, -0.4), (-0.4, 0, -0.5)), CameraKey(18, (0.6, -6.6, -0.5), (-0.2, 0, -0.5))]

    def update(seconds):
        shark.pose(0.25 * seconds)
        stage.advance(seconds, keys)

    return update
