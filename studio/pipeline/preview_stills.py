import argparse
import subprocess
from concurrent.futures import ThreadPoolExecutor

from cue_times import cue_seconds
from machine import whole_machine
from remotion_site import bundled_site
from scene_props import FPS, STUDIO, frame_count, load_episode, write_props

WORKERS = 3
BEFORE_CHANGE_SECONDS = 0.1


def moments(episode, scene):
    changes = {shot["cue"] for shot in scene.get("shots", []) if "cue" in shot} | {text["until"] for text in scene["texts"] if "until" in text}
    ends = sorted(cue_seconds(episode, scene, name) - BEFORE_CHANGE_SECONDS for name in changes)
    frames = [round(second * FPS) for second in ends] + [frame_count(episode, scene) - 2]
    return [frame for index, frame in enumerate(frames) if frame > FPS and (index == 0 or frame - frames[index - 1] > FPS / 3)]


def take_still(site, props, target, frame):
    subprocess.run(["npx", "remotion", "still", site, "Scene", str(target), f"--props={props}", f"--frame={frame}", "--scale=0.5", "--log=error"], cwd=STUDIO, check=True)


def main():
    parser = argparse.ArgumentParser(description="One still just before every picture or caption change, for review before rendering.")
    parser.add_argument("--episode", required=True)
    parser.add_argument("--scene", action="append")
    arguments = parser.parse_args()
    episode = load_episode(arguments.episode)
    scenes = [scene for scene in episode["scenes"] if arguments.scene is None or scene["id"] in arguments.scene]
    folder = STUDIO / "build" / episode["id"] / "stills"
    folder.mkdir(parents=True, exist_ok=True)
    jobs = [(write_props(episode, scene, None), folder / f"{scene['id']}-{frame:04d}.png", frame) for scene in scenes for frame in moments(episode, scene)]
    with whole_machine(), bundled_site() as site, ThreadPoolExecutor(WORKERS) as pool:
        for _ in pool.map(lambda job: take_still(site, *job), jobs):
            pass


if __name__ == "__main__":
    main()
