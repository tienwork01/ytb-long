import argparse
import time

from film import render_film
from machine import whole_machine
from remotion_site import bundled_site, render_video
from scene_props import STUDIO, load_episode, write_props


def prepare_scene(episode, scene):
    film = render_film(episode, scene) if scene["kind"] == "film" else None
    return write_props(episode, scene, film)


def render_scenes(episode, scenes):
    prepared = [(scene["id"], prepare_scene(episode, scene)) for scene in scenes]
    with bundled_site() as site:
        for name, props in prepared:
            started = time.monotonic()
            render_video(site, props, STUDIO / "out" / episode["id"] / f"{name}.mp4")
            print(f"{name}: rendered in {time.monotonic() - started:.0f} s", flush=True)


def main():
    parser = argparse.ArgumentParser(description="Render the scenes of an episode to out/<episode>/<scene>.mp4.")
    parser.add_argument("--episode", required=True)
    parser.add_argument("--scene", action="append")
    arguments = parser.parse_args()
    episode = load_episode(arguments.episode)
    unknown = set(arguments.scene or []) - {scene["id"] for scene in episode["scenes"]}
    if unknown:
        parser.error(f"no such scene: {', '.join(sorted(unknown))}")
    with whole_machine():
        render_scenes(episode, [scene for scene in episode["scenes"] if arguments.scene is None or scene["id"] in arguments.scene])


if __name__ == "__main__":
    main()
