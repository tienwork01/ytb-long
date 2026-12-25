import math

import bpy
import numpy as np

from creature.sperm_whale.floating import DrawnWhale, Rest, SpermWhale, lifted, tail_height
from creature.sperm_whale.outline import Silhouette, dash_count, dash_faces, dash_vertices
from creature.surface import smoothstep
from ocean.open_sea import Lee, OpenSea, Waves, daylight_world
from ocean.scene import link_object, move_vertices
from ocean.sperm_skin import dash_material, set_presence, sperm_skin_material, supposed_skin_material
from shots.camera_path import CameraKey
from shots.ship_rail import ShipRail
from shots.stage import Stage, add_sun

FOOT = 0.3048
EYE_HEIGHT = 20 * FOOT
EYE = np.array([0.0, 0.0, EYE_HEIGHT])
MEASURED_WHALE, CLAIMED_WHALE = 52 * FOOT, 85 * FOOT
CLAIMED_DISTANCE = 330 * FOOT
MEASURED_DISTANCE = CLAIMED_DISTANCE * MEASURED_WHALE / CLAIMED_WHALE
LENS, APERTURE = 85, 13.0
SEA_HALF_ANGLE = math.radians(15.5)
AIM_AHEAD, AIM_DROP = 12.0, math.radians(4.3)
CLAIM_APPEARS, CLAIM_COMPLETE = 1.8, 2.3
SUPPOSED_OPACITY, NEARNESS, OUTLINE_AHEAD = 0.36, 0.90, 4.0
LOGGING = Rest(tail_lift=0.038, tail_dive=0.060, roll=0.03)
FLOAT_LEVEL, HEAD_UP = -0.031, 0.012
HEAVE_SHARE, PITCH_SHARE, TAIL_SHARE = 0.90, 1.0, 1.0
BOB_HEIGHT, BOB_SECONDS = 0.0035, 5.6
NOD, NOD_SECONDS, NOD_START = 0.005, 4.6, 0.6
FLUKES_PLACE, FLUKES_REACH, SMOOTHED = 0.42, 0.06, 0.20
FLANK, LEE_AHEAD, LEE_REACH = 1.1, 2.0, (4.5, 5.5)
SUNLIGHT = {"rotation_degrees": (52, 0, -38), "strength": 3.6, "colour": (1.0, 0.95, 0.87), "softness": 0.02}


def drawn_waterline(x, y):
    """Where still water meets the resting whale, as a height on its unbent body in body lengths."""
    turn = LOGGING.roll + LOGGING.tail_turn * lifted(x)
    tail = tail_height(x, LOGGING) + FLUKES_PLACE * HEAD_UP * lifted(x)
    return ((x - 0.5) * HEAD_UP - FLOAT_LEVEL - tail - y * np.sin(turn)) / np.cos(turn)


class LoggingWhale:
    """A sperm whale resting side-on at the surface, centred on the line of sight."""

    def __init__(self, whale, distance):
        length = whale.length
        self.whale, self.length, self.distance = whale, length, distance
        along = np.linspace(-0.4, 0.4, 9) * length
        self.water = Waves(along, np.full(9, distance), finest=np.full(9, 0.1 * length))
        reach = np.linspace(-FLUKES_REACH, FLUKES_REACH, 5) * length
        self.water_at_flukes = Waves(np.full(5, FLUKES_PLACE * length), distance + reach, finest=np.full(5, SMOOTHED * length))
        self.lever = along / np.sum(along**2)

    def ride(self, seconds):
        rise = self.water.shift(seconds)[:, 2]
        bob = BOB_HEIGHT * self.length * math.sin(2 * math.pi * seconds / BOB_SECONDS)
        nod = NOD * math.sin(2 * math.pi * seconds / NOD_SECONDS + NOD_START)
        heave, pitch = HEAVE_SHARE * rise.mean() + bob, PITCH_SHARE * float(self.lever @ rise) + nod - HEAD_UP
        tail_water = TAIL_SHARE * self.water_at_flukes.shift(seconds)[:, 2].mean()
        tail_rise = (tail_water - heave) / self.length - FLUKES_PLACE * pitch
        origin = (-0.5 * self.length, self.distance, heave + FLOAT_LEVEL * self.length)
        return self.whale.pose(seconds, origin, pitch, tail_rise)


class DashedOutline:
    """A dashed line that keeps to the profile of the drawn animal, laid flat just in front of it."""

    def __init__(self, claimed):
        placed = claimed.ride(0.0)
        self.silhouette = Silhouette(placed, EYE, NEARNESS * claimed.distance - OUTLINE_AHEAD)
        path = self.silhouette.outline(placed)
        self.count, self.material = dash_count(path), dash_material()
        mesh = bpy.data.meshes.new("dashes")
        mesh.from_pydata(dash_vertices(path, self.count).tolist(), [], dash_faces(self.count).tolist())
        mesh.materials.append(self.material)
        self.dashes = link_object("dashes", mesh)
        self.dashes.visible_shadow = False

    def follow(self, placed):
        move_vertices(self.dashes, dash_vertices(self.silhouette.outline(placed), self.count))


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
    near = LoggingWhale(SpermWhale("measured_whale", MEASURED_WHALE, sperm_skin_material(), LOGGING), MEASURED_DISTANCE)
    rail = ShipRail()
    along = np.linspace(-0.55, 0.55, 180) * MEASURED_WHALE
    lee = Lee((FLUKES_PLACE * MEASURED_WHALE, MEASURED_DISTANCE - LEE_AHEAD), LEE_REACH, SMOOTHED * MEASURED_WHALE)
    sea = OpenSea(EYE_HEIGHT, SEA_HALF_ANGLE, (along, np.full(180, MEASURED_DISTANCE - FLANK)), lee)

    def update(seconds):
        stage.advance(seconds, keys)
        rail.follow(stage.camera.location)
        placed = near.ride(seconds)
        near.whale.wet(sea.move(seconds, placed).lapped(placed))

    return update


def sperm_perspective_near(samples):
    """A clean plate for compositing: the same view without the claimed whale."""
    return measured_view(samples)


def sperm_perspective(samples):
    move_measured, skin = measured_view(samples), supposed_skin_material(SUPPOSED_OPACITY)
    drawn = DrawnWhale("claimed_whale", CLAIMED_WHALE, skin, LOGGING, drawn_waterline, EYE, NEARNESS)
    claimed = LoggingWhale(drawn, CLAIMED_DISTANCE)
    outline = DashedOutline(claimed)

    def update(seconds):
        move_measured(seconds)
        outline.follow(claimed.ride(seconds))
        presence = float(smoothstep(CLAIM_APPEARS, CLAIM_COMPLETE, seconds))
        for part in (drawn.body, outline.dashes):
            part.hide_render = presence == 0
        set_presence(skin, presence)
        set_presence(outline.material, math.sqrt(presence))

    return update
