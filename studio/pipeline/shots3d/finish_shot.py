import argparse
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from approval import BLENDER, FRAMES, Request, objection
from broken_frames import check_frames
from encode_shot import publish_shot
from file_lock import is_held
from machine import beside_other_shots
from tools import run_blender

sys.path.insert(0, str(BLENDER))

from look import LOOKS, usual_look

ROUNDS = 8
FREE_GPU_MIB = 1800
MEMORY_QUERY = ["nvidia-smi", "--query-gpu=memory.free", "--format=csv,noheader,nounits"]


def gpu_busy():
    try:
        answer = subprocess.run(MEMORY_QUERY, capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return False
    free = [int(line) for line in answer.split() if line.isdigit()]
    return bool(free) and max(free) < FREE_GPU_MIB


def wait_for_other_renders(folder, last_frame):
    while is_held(folder / "rendering.lock") or (last_frame and not last_frame.exists()):
        time.sleep(10)


def render_missing_frames(request, folder):
    while gpu_busy():
        time.sleep(7)
    order = ["--shot", request.shot, "--frames", str(request.frames), "--look", request.look, "--out", str(folder)]
    with folder.with_name(f"{folder.name}.log").open("ab") as log:
        run_blender("render_shot.py", *order, stdout=log, stderr=subprocess.STDOUT)


def finish(request, folder):
    for _ in range(ROUNDS):
        if check_frames(folder, request.frames, discard=True):
            return True
        render_missing_frames(request, folder)
    return check_frames(folder, request.frames, discard=True)


def parse_arguments():
    parser = argparse.ArgumentParser(description="Render every frame of an approved 3D shot, repair broken ones and encode it.")
    parser.add_argument("shot")
    parser.add_argument("frames", type=int)
    parser.add_argument("--look", choices=sorted(LOOKS), help="default: natural in open water, classic for fossils")
    parser.add_argument("--queued", action="store_true", help="wait until another process has rendered the last frame")
    return parser.parse_args()


def main():
    arguments = parse_arguments()
    request = Request(arguments.shot, arguments.look or usual_look(arguments.shot), arguments.frames)
    reason = objection(request)
    if reason:
        raise SystemExit(f"FAIL {request.shot}: {reason}; make a sample with pipeline/shots3d/sample.py and have it approved first")
    folder = FRAMES / request.shot
    folder.mkdir(parents=True, exist_ok=True)
    with beside_other_shots():
        wait_for_other_renders(folder, folder / f"{request.frames - 1:05d}.png" if arguments.queued else None)
        if not finish(request, folder):
            raise SystemExit(f"FAIL {request.shot}")
        publish_shot(folder, request.frames)


if __name__ == "__main__":
    main()
