import math

import bpy
import numpy as np

from creature.sperm_whale.floating import Rest, SpermWhale
from creature.sperm_whale.outline import Silhouette, dash_count, dash_faces, dash_vertices
from creature.surface import smoothstep
from ocean.open_sea import OpenSea, Waves, daylight_world
from ocean.scene import link_object, move_vertices
from ocean.sperm_skin import dash_material, set_presence, sperm_skin_material, supposed_skin_material
from shots.camera_path import CameraKey
from shots.ship_rail import ShipRail
from shots.stage import Stage, add_sun

FOOT = 0.3048
EYE_HEIGHT = 20 * FOOT
MEASURED_WHALE, CLAIMED_WHALE = 52 * FOOT, 85 * FOOT
CLAIMED_DISTANCE = 330 * FOOT
MEASURED_DISTANCE = CLAIMED_DISTANCE * MEASURED_WHALE / CLAIMED_WHALE
LENS, APERTURE = 85, 13.0
SEA_HALF_ANGLE = math.radians(15.5)
AIM_AHEAD, AIM_DROP = 12.0, math.radians(4.3)
CLAIM_APPEARS, DASHES_COMPLETE, CLAIM_COMPLETE = 1.8, 2.1, 2.8
SUPPOSED_OPACITY = 0.66
LOGGING = Rest(tail_lift=0.058, roll=0.03)
FLOAT_LEVEL, HEAD_UP = -0.057, 0.016
HEAVE_SHARE, PITCH_SHARE = 0.70, 0.55
BOB_HEIGHT, BOB_SECONDS = 0.0065, 5.6
FLUKES_PLACE, FLUKES_REACH = 0.45, 0.06
OUTLINE_AHEAD = 10.0
OUTLINE_POINTS, FLANK, FINEST_AT_FLANK = 60, 0.07, 0.8
SUNLIGHT = {"rotation_degrees": (52, 0, -38), "strength": 3.6, "colour": (1.0, 0.95, 0.87), "softness": 0.02}


class LoggingWhale:
    """A sperm whale resting side-on at the surface, centred on the line of sight."""

    def __init__(self, name, length, distance, skin):
        self.length, self.distance = length, distance
        self.whale = SpermWhale(name, length, skin, LOGGING)
        along = np.linspace(-0.4, 0.4, 9) * length
        self.water = Waves(along, np.full(9, distance), finest=np.full(9, 0.1 * length))
        reach = np.linspace(-FLUKES_REACH, FLUKES_REACH, 5) * length
        self.water_at_flukes = Waves(np.full(5, FLUKES_PLACE * length), distance + reach, finest=np.full(5, 0.05 * length))
        self.lever = along / np.sum(along**2)

    def ride(self, seconds):
        rise = self.water.shift(seconds)[:, 2]
        bob = BOB_HEIGHT * self.length * math.sin(2 * math.pi * seconds / BOB_SECONDS)
        heave, pitch = HEAVE_SHARE * rise.mean() + bob, PITCH_SHARE * float(self.lever @ rise) - HEAD_UP
        tail_rise = (self.water_at_flukes.shift(seconds)[:, 2].mean() - heave) / self.length - FLUKES_PLACE * pitch
        origin = (-0.5 * self.length, self.distance, heave + FLOAT_LEVEL * self.length)
        return self.whale.pose(seconds, origin, pitch, tail_rise)


class DashedOutline:
    """A dashed line around what shows of the animal above the water, laid flat just in front of it."""

    def __init__(self, claimed):
        self.along = np.linspace(-0.5, 0.5, OUTLINE_POINTS) * claimed.length
        flank = np.full(OUTLINE_POINTS, claimed.distance - FLANK * claimed.length)
        self.water = Waves(self.along, flank, finest=np.full(OUTLINE_POINTS, FINEST_AT_FLANK))
        placed = claimed.ride(0.0)
        self.silhouette = Silhouette(placed, np.array([0.0, 0.0, EYE_HEIGHT]), claimed.distance - OUTLINE_AHEAD)
        path = self.path(placed, 0.0)
        self.count, self.material = dash_count(path), dash_material()
        mesh = bpy.data.meshes.new("dashes")
        mesh.from_pydata(dash_vertices(path, self.count).tolist(), [], dash_faces(self.count).tolist())
        mesh.materials.append(self.material)
        self.dashes = link_object("dashes", mesh)
        self.dashes.visible_shadow = False

    def path(self, placed, seconds):
        return self.silhouette.outline(placed, np.interp(placed[:, 0], self.along, self.water.shift(seconds)[:, 2]))

    def follow(self, placed, seconds):
        move_vertices(self.dashes, dash_vertices(self.path(placed, seconds), self.count))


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
    focus = link_object("focus", None)
    focus.location = (0.0, MEASURED_DISTANCE, 0.0)
    stage.focus(focus, APERTURE)
    add_sun(**SUNLIGHT)
    return stage


def measured_view(samples):
    """The sea and the measured whale, which both versions of the shot share."""
    stage, keys = deck_stage(samples), deck_view()
    near = LoggingWhale("measured_whale", MEASURED_WHALE, MEASURED_DISTANCE, sperm_skin_material())
    rail = ShipRail()
    sea = OpenSea(EYE_HEIGHT, SEA_HALF_ANGLE)

    def update(seconds):
        stage.advance(seconds, keys)
        rail.follow(stage.camera.location)
        sea.move(seconds, near.ride(seconds))

    return update


def sperm_perspective_near(samples):
    """A clean plate for compositing: the same view without the claimed whale."""
    return measured_view(samples)


def sperm_perspective(samples):
    move_measured, skin = measured_view(samples), supposed_skin_material(SUPPOSED_OPACITY)
    claimed = LoggingWhale("claimed_whale", CLAIMED_WHALE, CLAIMED_DISTANCE, skin)
    claimed.whale.body.visible_shadow = False
    outline = DashedOutline(claimed)

    def update(seconds):
        move_measured(seconds)
        outline.follow(claimed.ride(seconds), seconds)
        presence = float(smoothstep(CLAIM_APPEARS, CLAIM_COMPLETE, seconds))
        for part in (*claimed.whale.parts(), outline.dashes):
            part.hide_render = presence == 0
        set_presence(skin, presence)
        set_presence(outline.material, float(smoothstep(CLAIM_APPEARS, DASHES_COMPLETE, seconds)))

    return update
