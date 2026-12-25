import argparse
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from functools import partial

from machine import whole_machine
from ready_scenes import problem_with
from scene_props import STUDIO, load_episode
from verdicts import evidence, record_verdict, verdict_problem

WORKERS = 4
VERDICTS = {0: "PASS", 1: "FAIL", 2: "INCONCLUSIVE"}


def verify_scene(episode_id, scene):
    seen = evidence(episode_id, scene["id"])
    command = [sys.executable, "-m", "verify.verify", "--episode", f"episodes/{episode_id}.json", "--scene", scene["id"]]
    checked = subprocess.run(command, cwd=STUDIO, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8", env={**os.environ, "PYTHONUTF8": "1"})
    report = STUDIO / "out" / "reports" / episode_id / f"{scene['id']}.txt"
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text(checked.stdout, encoding="utf-8")
    record_verdict(episode_id, scene["id"], {**seen, "exit": checked.returncode})
    faults = [line for line in checked.stdout.splitlines() if line.startswith(("FAIL", "INCONCLUSIVE"))]
    summary = "\n    ".join([f"{VERDICTS.get(checked.returncode, 'CRASHED')} {scene['id']}", *faults])
    sys.stdout.write(summary + "\n")
    sys.stdout.flush()
    return checked.returncode


def chosen_scenes(episode, names):
    if names:
        return [scene for scene in episode["scenes"] if scene["id"] in names]
    ready = [scene for scene in episode["scenes"] if problem_with(episode, scene) is None]
    return [scene for scene in ready if verdict_problem(episode["id"], scene["id"])]


def main():
    parser = argparse.ArgumentParser(description="Verify several scenes at once; without --scene, every rendered scene that has not passed yet.")
    parser.add_argument("--episode", required=True)
    parser.add_argument("--scene", action="append")
    arguments = parser.parse_args()
    episode = load_episode(arguments.episode)
    unknown = set(arguments.scene or []) - {scene["id"] for scene in episode["scenes"]}
    if unknown:
        parser.error(f"no such scene: {', '.join(sorted(unknown))}")
    with whole_machine(), ThreadPoolExecutor(WORKERS) as pool:
        codes = list(pool.map(partial(verify_scene, arguments.episode), chosen_scenes(episode, arguments.scene)))
    return 1 if any(codes) else 0


if __name__ == "__main__":
    sys.exit(main())
