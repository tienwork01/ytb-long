import argparse
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import bpy
import numpy as np

from episode_file import cue_seconds, find_scene, load_episode, load_words
from ocean.materials import eye_material, set_clock, skin_material, snow_material
from ocean.measure import add_depth_bar, bar_material, grow_depth_bar
from ocean.scene import Placement, add_marine_snow, blend, drift_marine_snow, link_object, reset_scene
from creature.swimmer import add_swimmer
from ocean.water import water_world

FPS = 30
WATER_DENSITY = 0.026
SNOW_BOUNDS = ((-22, -24, -13), (24, 14, 13))


def parse_arguments():
    parser = argparse.ArgumentParser()
    parser.add_argument("--episode", required=True)
    parser.add_argument("--scene", required=True)
    parser.add_argument("--frames", type=int, required=True)
    parser.add_argument("--step", type=int, default=1)
    parser.add_argument("--samples", type=int, default=24)
    parser.add_argument("--out", type=Path, required=True)
    return parser.parse_args(sys.argv[sys.argv.index("--") + 1 :])


def add_sun(rotation_degrees, strength, colour):
    lamp = bpy.data.lights.new("sun", "SUN")
    lamp.energy, lamp.color, lamp.angle = strength, colour, 0.15
    link_object("sun", lamp).rotation_euler = [math.radians(angle) for angle in rotation_degrees]


def add_camera(scene):
    camera = link_object("camera", bpy.data.cameras.new("camera"))
    target = link_object("target", None)
    camera.data.lens = 40
    camera.constraints.new("TRACK_TO").target = target
    scene.camera = camera
    return camera, target


def camera_state(keys, seconds):
    for before, after in zip(keys, keys[1:]):
        if seconds < after["seconds"]:
            fraction = np.clip((seconds - before["seconds"]) / (after["seconds"] - before["seconds"]), 0, 1)
            return blend(before["position"], after["position"], fraction), blend(before["aim"], after["aim"], fraction)
    return np.array(keys[-1]["position"]), np.array(keys[-1]["aim"])


def timed_camera_keys(episode, scene, words):
    return [{**key, "seconds": key["delay"] + (cue_seconds(episode, scene, words, key["cue"]) if "cue" in key else 0)} for key in scene["film"]["camera"]]


def add_swimmers(episode, scene):
    materials = {"skin": skin_material(WATER_DENSITY), "eye": eye_material(WATER_DENSITY)}
    film = scene["film"]
    return [
        add_swimmer(body["id"], episode["facts"][body["finenessFact"]]["value"], Placement(film["bodyLength"], tuple(body["origin"]), body["phase"]), materials)
        for body in scene["bodies"]
    ]


def add_depth_bars(episode, scene):
    film, material = scene["film"], bar_material()
    bar = film["depthBars"]
    towards_camera = 1 + bar["y"] / abs(film["camera"][-1]["position"][1])
    bars = []
    for body in scene["bodies"]:
        height = film["bodyLength"] / episode["facts"][body["finenessFact"]]["value"]
        origin = body["origin"]
        bars.append(add_depth_bar(material, height * towards_camera, (origin[0] + bar["x"], bar["y"], origin[2] * towards_camera)))
    return bars


def main():
    arguments = parse_arguments()
    episode = load_episode(arguments.episode)
    spec = find_scene(episode, arguments.scene)
    words = load_words(arguments.episode, arguments.scene)
    keys = timed_camera_keys(episode, spec, words)
    scene = reset_scene(1920, 1080, arguments.samples)
    scene.world = water_world()
    swimmers = add_swimmers(episode, spec)
    flakes = add_marine_snow(snow_material(WATER_DENSITY), SNOW_BOUNDS)
    flake_starts = [np.array(flake.location) for flake in flakes]
    add_sun((8, -10, 0), 5.2, (0.75, 0.95, 1.0))
    add_sun((75, 0, -20), 0.45, (0.35, 0.7, 0.85))
    camera, target = add_camera(scene)
    bars = add_depth_bars(episode, spec)
    bars_start = cue_seconds(episode, spec, words, spec["film"]["depthBars"]["cue"])
    for frame in range(0, arguments.frames, arguments.step):
        path = arguments.out / f"{frame:05d}.png"
        if path.exists():
            continue
        seconds = frame / FPS
        for swimmer in swimmers:
            swimmer.pose(seconds, spec["film"]["beatsPerSecond"])
        for material in bpy.data.materials:
            if material.node_tree:
                set_clock(material.node_tree, seconds)
        for bar in bars:
            grow_depth_bar(bar, min(1, (seconds - bars_start) / 0.6))
        drift_marine_snow(flakes, flake_starts, seconds)
        camera.location, target.location = camera_state(keys, seconds)
        scene.render.filepath = str(path)
        bpy.ops.render.render(write_still=True)


main()
