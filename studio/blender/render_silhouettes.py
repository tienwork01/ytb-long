import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import bpy
import numpy as np

from contour import smooth_closed, trace_boundary
from episode_file import STUDIO, load_episode
from ocean.materials import silhouette_material
from ocean.scene import link_object, reset_scene, surface_to_object
from creature.shark import build_shark
from creature.trunk import build_trunk

IMAGE_WIDTH = 2400
IMAGE_HEIGHT = 1000
CONTOUR_SMOOTHING = 3
CONTOUR_STEP = 5


def aim_side_camera(scene):
    camera = link_object("camera", bpy.data.cameras.new("camera"))
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = 1.0
    camera.location = (0.5, -3, 0)
    camera.rotation_euler = (np.pi / 2, 0, 0)
    scene.camera = camera


def render_mask(surface, path):
    scene = reset_scene(IMAGE_WIDTH, IMAGE_HEIGHT, 16)
    scene.view_settings.view_transform = "Standard"
    scene.world = bpy.data.worlds.new("black")
    surface_to_object("body", surface, silhouette_material())
    aim_side_camera(scene)
    scene.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)
    image = bpy.data.images.load(str(path))
    pixels = np.empty(IMAGE_WIDTH * IMAGE_HEIGHT * 4, np.float32)
    image.pixels.foreach_get(pixels)
    return pixels.reshape(IMAGE_HEIGHT, IMAGE_WIDTH, 4)[::-1, :, 0] > 0.5


def export_body(body_id, fineness):
    bodies = STUDIO / "build" / "bodies"
    bodies.mkdir(parents=True, exist_ok=True)
    render_mask(build_trunk(1 / fineness), bodies / f"{body_id}.png")
    outline = trace_boundary(render_mask(build_shark(fineness), bodies / f"{body_id}-with-fins.png"))
    points = smooth_closed(outline.astype(float), CONTOUR_SMOOTHING)[::CONTOUR_STEP] / IMAGE_WIDTH
    shape_file = STUDIO / "src" / "shapes" / f"shark-{body_id}.json"
    shape_file.write_text(json.dumps({"polygons": [np.round(points, 5).tolist()]}) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--episode", required=True)
    arguments = parser.parse_args(sys.argv[sys.argv.index("--") + 1 :])
    episode = load_episode(arguments.episode)
    for scene in episode["scenes"]:
        for body in scene.get("bodies", []):
            export_body(body["id"], episode["facts"][body["finenessFact"]]["value"])


main()
