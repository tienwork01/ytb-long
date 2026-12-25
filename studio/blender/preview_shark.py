import argparse
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import bpy

from ocean.materials import eye_material, skin_material
from ocean.scene import Placement, link_object, move_vertices, place, reset_scene, surface_to_object
from creature.shark import build_shark, eye_position
from creature.swim import swim
from ocean.water import water_world

WATER_DENSITY = 0.018


def parse_arguments():
    parser = argparse.ArgumentParser()
    parser.add_argument("--fineness", type=float, required=True)
    parser.add_argument("--angle", type=float, default=0.0)
    parser.add_argument("--distance", type=float, default=24.0)
    parser.add_argument("--aim", type=float, default=8.0)
    parser.add_argument("--out", required=True)
    return parser.parse_args(sys.argv[sys.argv.index("--") + 1 :])


def add_sun(rotation, strength, colour):
    lamp = bpy.data.lights.new("sun", "SUN")
    lamp.energy, lamp.color, lamp.angle = strength, colour, 0.15
    link_object("sun", lamp).rotation_euler = rotation


def main():
    arguments = parse_arguments()
    scene = reset_scene(1280, 720, 32)
    scene.world = water_world()
    placement = Placement(length=16, origin=(0, 0, 0))
    surface = build_shark(arguments.fineness)
    body = surface_to_object("shark", surface, skin_material(WATER_DENSITY))
    move_vertices(body, place(swim(surface.vertices, 0.2), placement))
    for side in (-1, 1):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.085, location=place(swim(eye_position(arguments.fineness, side)[None], 0.2), placement)[0])
        bpy.context.object.data.materials.append(eye_material(WATER_DENSITY))
    add_sun((math.radians(18), math.radians(-14), 0), 6.5, (0.75, 0.95, 1.0))
    add_sun((math.radians(75), 0, math.radians(-20)), 0.7, (0.35, 0.7, 0.85))
    camera = link_object("camera", bpy.data.cameras.new("camera"))
    camera.data.lens = 40
    turn = math.radians(arguments.angle)
    camera.location = (arguments.aim - arguments.distance * math.sin(turn), -arguments.distance * math.cos(turn), 1.0)
    target = link_object("target", None)
    target.location = (arguments.aim, 0, 0)
    camera.constraints.new("TRACK_TO").target = target
    scene.camera = camera
    scene.render.filepath = arguments.out
    bpy.ops.render.render(write_still=True)


main()
