import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import bpy

from creature.sperm_whale.floating import SpermWhale
from look import choose_look
from ocean.scene import link_object, reset_scene
from ocean.sperm_skin import sperm_skin_material
from shots.stage import add_sun

LENGTH = 16.0
VIEWS = {
    "side": ((8.0, -40, 0.4), (8.0, 0, 0), 17.4),
    "head": ((-9, -17, 3.0), (2.6, 0, 0), 7.5),
    "front": ((-30, 0, 1.0), (0, 0, 0), 6.5),
    "above": ((8.0, -0.01, 40), (8.0, 0, 0), 17.4),
    "tail": ((27, -16, 9), (13.0, 0, 0.3), 8.5),
}


def parse_arguments():
    parser = argparse.ArgumentParser(description="The sperm whale model alone in plain light, to check its shape.")
    parser.add_argument("--view", choices=sorted(VIEWS), required=True)
    parser.add_argument("--out", required=True)
    return parser.parse_args(sys.argv[sys.argv.index("--") + 1 :])


def plain_world():
    world = bpy.data.worlds.new("plain")
    world.use_nodes = True
    background = next(node for node in world.node_tree.nodes if node.type == "BACKGROUND")
    background.inputs[0].default_value = (0.42, 0.50, 0.56, 1)
    return world


def main():
    arguments = parse_arguments()
    choose_look("natural")
    scene = reset_scene(1600, 760, 32)
    scene.world = plain_world()
    SpermWhale("sperm_whale", LENGTH, sperm_skin_material()).pose(0.0, (0, 0, 0))
    add_sun((48, 0, -30), 3.5, (1.0, 0.96, 0.90))
    position, aim, width = VIEWS[arguments.view]
    camera, target = link_object("camera", bpy.data.cameras.new("camera")), link_object("target", None)
    camera.data.type, camera.data.ortho_scale = "ORTHO", width
    camera.location, target.location = position, aim
    camera.constraints.new("TRACK_TO").target = target
    scene.camera = camera
    scene.render.filepath = arguments.out
    bpy.ops.render.render(write_still=True)


main()
