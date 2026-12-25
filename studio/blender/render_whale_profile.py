import argparse
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import bpy
import numpy as np

from contour import smooth_closed, trace_boundary
from creature.blue_whale.throat_pouch import Gulp
from episode_file import STUDIO
from look import choose_look
from ocean.scene import Placement, link_object, reset_scene
from shots.gulp import LungingWhale

SPRITE_WIDTH, SPRITE_HEIGHT = 2400, 1040
CONTOUR_SMOOTHING, CONTOUR_STEP = 3, 5
CAMERA_DISTANCE = 4
VIEWS = {"side": (math.radians(90), 2), "top": (0.0, 1)}


class StillWhale(LungingWhale):
    def rest(self):
        self.pose(0.0, Gulp(0.0, 0.0))
        self.pouch.data.update()
        return np.concatenate([self.corners(part) for part in (*self.parts.values(), self.pouch)])

    @staticmethod
    def corners(part):
        flat = np.empty(len(part.data.vertices) * 3, np.float32)
        part.data.vertices.foreach_get("co", flat)
        return flat.reshape(-1, 3)


def aim_at_region(camera, corners, region):
    left, length = corners[:, 0].min(), np.ptp(corners[:, 0])
    camera.data.ortho_scale = float((region[1] - region[0]) * length)
    camera.location.x = float(left + length * sum(region) / 2)


def aim_camera(scene, corners, view):
    tilt, up_axis = VIEWS[view]
    snout = corners[corners[:, 0].argmin()]
    middle = (corners[:, 0].min() + corners[:, 0].max()) / 2
    camera = link_object("camera", bpy.data.cameras.new("camera"))
    camera.data.type, camera.data.ortho_scale = "ORTHO", float(np.ptp(corners[:, 0]))
    camera.location = (middle, -CAMERA_DISTANCE, snout[up_axis]) if view == "side" else (middle, snout[up_axis], CAMERA_DISTANCE)
    camera.rotation_euler = (tilt, 0, 0)
    scene.camera = camera
    return camera


def add_sun(degrees, strength, colour):
    lamp = bpy.data.lights.new("sun", "SUN")
    lamp.energy, lamp.color, lamp.angle = strength, colour, 0.4
    link_object("sun", lamp).rotation_euler = [math.radians(angle) for angle in degrees]


def light_from_above(view):
    fill = (75, 0, 0) if view == "side" else (20, 30, 0)
    add_sun((18, -10, 0), 5.0, (0.86, 0.96, 1.0))
    add_sun(fill, 2.6, (0.60, 0.84, 0.96))


def save_outline(sprite, view):
    image = bpy.data.images.load(str(sprite))
    pixels = np.empty(SPRITE_WIDTH * SPRITE_HEIGHT * 4, np.float32)
    image.pixels.foreach_get(pixels)
    mask = pixels.reshape(SPRITE_HEIGHT, SPRITE_WIDTH, 4)[::-1, :, 3] > 0.5
    points = smooth_closed(trace_boundary(mask).astype(float), CONTOUR_SMOOTHING)[::CONTOUR_STEP] / SPRITE_WIDTH
    shape = STUDIO / "src" / "shapes" / f"whale-{view}.json"
    shape.write_text(json.dumps({"polygons": [np.round(points, 5).tolist()]}) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Orthographic blue whale, one body length wide, as a sprite and an outline.")
    parser.add_argument("--view", choices=sorted(VIEWS), required=True)
    parser.add_argument("--region", type=float, nargs=2, help="part of the body length to show in a close-up")
    parser.add_argument("--out", type=Path, help="where the close-up goes")
    arguments = parser.parse_args(sys.argv[sys.argv.index("--") + 1 :])
    view = arguments.view
    choose_look("natural")
    scene = reset_scene(SPRITE_WIDTH, SPRITE_HEIGHT, 96)
    scene.render.film_transparent = True
    scene.view_settings.view_transform = "Standard"
    corners = StillWhale(Placement(1.0, (0, 0, 0)), haze=0).rest()
    camera = aim_camera(scene, corners, view)
    light_from_above(view)
    if arguments.region:
        aim_at_region(camera, corners, arguments.region)
        scene.render.filepath = str(arguments.out)
        bpy.ops.render.render(write_still=True)
        return
    sprite = STUDIO / "public" / "assets" / f"body-whale-{view}.png"
    scene.render.filepath = str(sprite)
    bpy.ops.render.render(write_still=True)
    save_outline(sprite, view)


main()
