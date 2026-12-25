import argparse
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import bpy

from creature.shark import build_shark, eye_position
from creature.skeleton import build_cartilage, build_teeth
from creature.spine import build_spine
from ocean.ghost import cartilage_material, enamel_material, fossil_material, ghost_material
from ocean.materials import eye_material
from ocean.scene import link_object, reset_scene, surface_to_object

SPRITE_WIDTH = 2400
SPRITE_HEIGHT = 1040


def parse_arguments():
    parser = argparse.ArgumentParser(description="Side view of a translucent body, one body length wide, on a transparent background.")
    parser.add_argument("--fineness", type=float, required=True)
    parser.add_argument("--opacity", type=float, default=0.42)
    parser.add_argument("--without-spine", action="store_true")
    parser.add_argument("--out", required=True)
    return parser.parse_args(sys.argv[sys.argv.index("--") + 1 :])


def add_sun(rotation_degrees, strength, colour):
    lamp = bpy.data.lights.new("sun", "SUN")
    lamp.energy, lamp.color = strength, colour
    link_object("sun", lamp).rotation_euler = [math.radians(angle) for angle in rotation_degrees]


def add_side_camera(scene):
    camera = link_object("camera", bpy.data.cameras.new("camera"))
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = 1.0
    camera.location, camera.rotation_euler = (0.5, -4, 0), (math.radians(90), 0, 0)
    scene.camera = camera


def main():
    arguments = parse_arguments()
    scene = reset_scene(SPRITE_WIDTH, SPRITE_HEIGHT, 64)
    scene.render.film_transparent = True
    scene.view_settings.view_transform = "Standard"
    surface_to_object("body", build_shark(arguments.fineness, see_through=True), ghost_material(arguments.opacity))
    surface_to_object("teeth", build_teeth(arguments.fineness), enamel_material())
    if not arguments.without_spine:
        surface_to_object("spine", build_spine(), fossil_material(0.75))
        surface_to_object("cartilage", build_cartilage(arguments.fineness), cartilage_material())
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.0042, location=eye_position(arguments.fineness, -1))
    bpy.context.object.data.materials.append(eye_material(0))
    add_sun((28, -12, 0), 4.0, (0.80, 0.95, 1.0))
    add_sun((80, 0, -20), 1.2, (0.55, 0.80, 0.95))
    add_side_camera(scene)
    scene.render.filepath = arguments.out
    bpy.ops.render.render(write_still=True)


main()
