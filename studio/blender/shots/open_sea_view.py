import math

import bpy
import numpy as np

from creature.sperm_whale.floating import Rest, SpermWhale
from creature.sperm_whale.outline import closed_outline, dash_count, dash_faces, dash_vertices, seen_on_plane, upper_edge
from creature.surface import smoothstep
from ocean.open_sea import OpenSea, Waves, daylight_world
from ocean.scene import link_object, move_vertices
from ocean.sperm_skin import dash_material, set_presence, sperm_skin_material, supposed_skin_material
from shots.camera_path import CameraKey
from shots.stage import Stage, add_sun

FOOT = 0.3048
EYE_HEIGHT = 20 * FOOT
MEASURED_WHALE, CLAIMED_WHALE = 52 * FOOT, 85 * FOOT
CLAIMED_DISTANCE = 330 * FOOT
MEASURED_DISTANCE = CLAIMED_DISTANCE * MEASURED_WHALE / CLAIMED_WHALE
LENS = 85
SEA_HALF_ANGLE = math.radians(15.5)
AIM_AHEAD, AIM_DROP = 12.0, math.radians(4.3)
CLAIM_APPEARS, CLAIM_COMPLETE = 1.8, 2.8
SUPPOSED_OPACITY = 0.74
LOGGING = Rest(tail_lift=0.046, tail_turn=0.13, roll=0.05)
FLOAT_LEVEL = -0.014
HEAVE_SHARE, PITCH_SHARE = 0.55, 0.45
OUTLINE_FLOOR = 0.012
PLANE_REACH, OUTLINE_FOOT = 0.080, 0.30
SUNLIGHT = {"rotation_degrees": (52, 0, -38), "strength": 3.6, "colour": (1.0, 0.95, 0.87), "softness": 0.02}


class LoggingWhale:
    """A sperm whale resting side-on at the surface, centred on the line of sight."""

    def __init__(self, name, length, distance, skin):
        self.length, self.distance = length, distance
        self.whale = SpermWhale(name, length, skin, LOGGING)
        along = np.linspace(-0.4, 0.4, 9) * length
        self.water = Waves(along, np.full(9, distance), finest=np.full(9, 0.1 * length))
        self.lever = along / np.sum(along**2)

    def ride(self, seconds):
        rise = self.water.shift(seconds)[:, 2]
        origin = (-0.5 * self.length, self.distance, HEAVE_SHARE * rise.mean() + FLOAT_LEVEL * self.length)
        return self.whale.pose(seconds, origin, PITCH_SHARE * float(self.lever @ rise))

    def wash(self, x, y):
        """How much foam clings to the skin at the waterline."""
        share = x / self.length + 0.5
        half_width = 0.074 * self.length * np.sqrt(np.clip(1 - np.abs(2 * share - 0.86) ** 3.2, 0, 1))
        gap = np.hypot(np.clip(np.abs(y - self.distance) - half_width, 0, None), self.length * np.clip(np.abs(share - 0.48) - 0.48, 0, None))
        return np.exp(-gap / 0.65)


class DashedOutline:
    def __init__(self, placed, length):
        self.edge, self.length = upper_edge(placed, OUTLINE_FLOOR * length), length
        self.plane = placed[:, 1].mean() - PLANE_REACH * length
        path = self.path(placed)
        self.count, self.material = dash_count(path), dash_material()
        mesh = bpy.data.meshes.new("dashes")
        mesh.from_pydata(dash_vertices(path, self.count).tolist(), [], dash_faces(self.count).tolist())
        mesh.materials.append(self.material)
        self.dashes = link_object("dashes", mesh)
        self.dashes.visible_shadow = False

    def path(self, placed):
        seen = seen_on_plane(placed, np.array([0.0, 0.0, EYE_HEIGHT]), self.plane)
        return closed_outline(seen[self.edge], seen[:, 0].max(), OUTLINE_FOOT)

    def follow(self, placed):
        move_vertices(self.dashes, dash_vertices(self.path(placed), self.count))


def deck_view():
    aim = (0.0, AIM_AHEAD, EYE_HEIGHT - AIM_AHEAD * math.tan(AIM_DROP))
    settled = (0.0, AIM_AHEAD, aim[2] + 0.02)
    return [CameraKey(0.0, (0.0, 0.0, EYE_HEIGHT), aim), CameraKey(6.0, (0.0, 0.0, EYE_HEIGHT), settled)]


def deck_stage(samples):
    stage = Stage(samples, lens=LENS, snow=False, dry=True)
    stage.scene.world = daylight_world()
    stage.scene.view_settings.look = "AgX - Medium High Contrast"
    stage.scene.view_settings.exposure = 0.3
    stage.scene.eevee.use_raytracing = True
    stage.scene.eevee.ray_tracing_options.resolution_scale = "1"
    stage.camera.data.clip_start, stage.camera.data.clip_end = 1.0, 60000.0
    add_sun(**SUNLIGHT)
    return stage


def measured_view(samples):
    """The sea and the measured whale, which both versions of the shot share."""
    stage, keys = deck_stage(samples), deck_view()
    near = LoggingWhale("measured_whale", MEASURED_WHALE, MEASURED_DISTANCE, sperm_skin_material())
    sea = OpenSea(EYE_HEIGHT, SEA_HALF_ANGLE, near.wash)

    def update(seconds):
        stage.advance(seconds, keys)
        sea.move(seconds)
        near.ride(seconds)

    return update


def sperm_perspective_near(samples):
    """A clean plate for compositing: the same view without the claimed whale."""
    return measured_view(samples)


def sperm_perspective(samples):
    move_measured, skin = measured_view(samples), supposed_skin_material(SUPPOSED_OPACITY)
    claimed = LoggingWhale("claimed_whale", CLAIMED_WHALE, CLAIMED_DISTANCE, skin)
    claimed.whale.body.visible_shadow = False
    outline = DashedOutline(claimed.ride(0.0), CLAIMED_WHALE)

    def update(seconds):
        move_measured(seconds)
        outline.follow(claimed.ride(seconds))
        presence = float(smoothstep(CLAIM_APPEARS, CLAIM_COMPLETE, seconds))
        for part in (*claimed.whale.parts(), outline.dashes):
            part.hide_render = presence == 0
        set_presence(skin, presence)
        set_presence(outline.material, presence)

    return update
