import math
from dataclasses import dataclass

import bpy
import numpy as np

from look import chosen_look
from ocean.deep_water import CURRENT, add_beams
from ocean.materials import set_clock, snow_material
from ocean.scene import add_marine_snow, drift_marine_snow, link_object, reset_scene
from ocean.water import water_world
from shots.camera_path import CameraKey, gliding_camera, stepped_camera

CLEAR_WATER = 0.02
SNOW_BOUNDS = ((-22, -20, -12), (22, 16, 12))
OVERHEAD_SUN = {"rotation_degrees": (18, 14, 0), "strength": 3.2, "colour": (0.72, 0.95, 1.0), "softness": 0.35}
SEA_GLOW = {"rotation_degrees": (105, 0, -12), "strength": 1.0, "colour": (0.80, 0.95, 1.0), "softness": 0.6}
FLAKE_SIZE, FLAKE_SPREAD = 0.0035, 0.55
FOCUS_DEPTH = 6.6
FOCUS_LENS = 30


@dataclass(frozen=True)
class Panel:
    location: tuple
    strength: float
    size: float
    colour: tuple


def dry_world():
    world = bpy.data.worlds.new("dry")
    world.use_nodes = True
    background = next(node for node in world.node_tree.nodes if node.type == "BACKGROUND")
    background.inputs[0].default_value = (0.010, 0.011, 0.013, 1)
    return world


def add_sun(rotation_degrees, strength, colour, softness=0.15):
    lamp = bpy.data.lights.new("sun", "SUN")
    lamp.energy, lamp.color, lamp.angle = strength * chosen_look().side_light, colour, softness
    link_object("sun", lamp).rotation_euler = [math.radians(angle) for angle in rotation_degrees]


def add_area(spec, aim):
    lamp = bpy.data.lights.new("panel", "AREA")
    lamp.energy, lamp.size, lamp.color = spec.strength, spec.size, spec.colour
    panel, target = link_object("panel", lamp), link_object("panel_aim", None)
    panel.location, target.location = spec.location, aim
    panel.constraints.new("TRACK_TO").target = target
    return panel


def vary_flakes(flakes):
    generator = np.random.default_rng(11)
    for flake in flakes:
        flake.scale = [float(FLAKE_SIZE * generator.lognormal(0.0, FLAKE_SPREAD))] * 3


def carry_flakes(flakes, distance):
    low, high = SNOW_BOUNDS[0][0], SNOW_BOUNDS[1][0]
    for flake in flakes:
        flake.location.x = low + (flake.location.x + distance - low) % (high - low)


class Stage:
    def __init__(self, samples, lens=40, snow=True, dry=False, current=CURRENT):
        self.scene = reset_scene(1920, 1080, samples)
        self.scene.world = dry_world() if dry else water_world()
        self.camera = link_object("camera", bpy.data.cameras.new("camera"))
        self.camera.data.lens = lens
        self.target = link_object("target", None)
        self.camera.constraints.new("TRACK_TO").target = self.target
        self.scene.camera = self.camera
        self.flakes = add_marine_snow(snow_material(CLEAR_WATER), SNOW_BOUNDS) if snow else []
        self.starts = [np.array(flake.location) for flake in self.flakes]
        self.current = current
        self.in_natural_water = chosen_look().natural and not dry
        if self.in_natural_water:
            self.fill_with_natural_water()

    def fill_with_natural_water(self):
        self.scene.view_settings.look = "AgX - Medium High Contrast"
        add_sun(**{**OVERHEAD_SUN, "strength": OVERHEAD_SUN["strength"] / chosen_look().side_light})
        add_sun(**SEA_GLOW)
        add_beams(self.current)
        vary_flakes(self.flakes)
        self.focus(self.target, FOCUS_DEPTH)

    def focus(self, distance_object, aperture):
        self.camera.data.dof.use_dof = True
        self.camera.data.dof.focus_object = distance_object
        self.camera.data.dof.aperture_fstop = aperture

    def advance(self, seconds, keys):
        drift_marine_snow(self.flakes, self.starts, seconds)
        for material in bpy.data.materials:
            if material.node_tree:
                set_clock(material.node_tree, seconds)
        move_camera = gliding_camera if chosen_look().natural else stepped_camera
        self.camera.location, self.target.location = move_camera(keys, seconds)
        if self.in_natural_water:
            carry_flakes(self.flakes, self.current * seconds)
            distance = (self.camera.location - self.target.location).length
            self.camera.data.dof.aperture_fstop = FOCUS_DEPTH / distance * (self.camera.data.lens / FOCUS_LENS) ** 2
