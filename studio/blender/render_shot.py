import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
sys.path.append(str(Path(__file__).resolve().parent.parent / "pipeline"))

import bpy

from exposure import expose
from file_lock import held
from look import IN_OPEN_WATER, LOOKS, chosen_look, choose_look, usual_look
from shots import bodies, fossils, gulp, meal, open_sea_empty, open_sea_view, sperm_head, whales

SHOTS = {
    "vertebra-pair": fossils.vertebra_pair,
    "lone-vertebra": fossils.lone_vertebra,
    "fragments": fossils.fragments,
    "lone-fragment": fossils.lone_fragment,
    "teeth": fossils.teeth,
    "lone-tooth": fossils.lone_tooth,
    "in-the-rock": fossils.in_the_rock,
    "spine-reveal": bodies.spine_reveal,
    "xray-swim": bodies.xray_swim,
    "body-fades": bodies.body_fades,
    "stout-to-slim": bodies.stout_to_slim,
    "slim-swim": bodies.slim_swim,
    "rare-giant": bodies.rare_giant,
    "whale-tail": whales.whale_tail,
    "whale-pass": whales.whale_pass,
    "gill-rakers": meal.gill_rakers,
    "last-meal": meal.last_meal,
    "xray-close": bodies.xray_close,
    "the-gulp": gulp.the_gulp,
    "sperm-perspective": open_sea_view.sperm_perspective,
    "sperm-perspective-near": open_sea_view.sperm_perspective_near,
    "open-sea-empty": open_sea_empty.open_sea_empty,
    "sperm-head-section": sperm_head.sperm_head_section,
    "sperm-head-impact": sperm_head.sperm_head_impact,
}

SAMPLES_IN_WATER, SAMPLES_UP_CLOSE = 12, 20
SAMPLES_PER_EXPOSURE = {"water": 4, "close": 8}
LOOK_NOTE = "look.txt"


def parse_arguments():
    parser = argparse.ArgumentParser(description="Render one named 3D shot as numbered PNG frames.")
    parser.add_argument("--shot", choices=sorted(SHOTS), required=True)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--frames", type=int, required=True)
    parser.add_argument("--step", type=int, default=1)
    parser.add_argument("--samples", type=int, help="default: 12 in open water, 20 for close-up fossils")
    parser.add_argument("--look", choices=sorted(LOOKS), help="default: natural in open water, classic for fossils")
    parser.add_argument("--percent", type=int, default=100, help="picture size, for tests")
    parser.add_argument("--out", type=Path, required=True)
    return parser.parse_args(sys.argv[sys.argv.index("--") + 1 :])


def usual_samples(shot):
    if chosen_look().exposures > 1:
        return SAMPLES_PER_EXPOSURE["water" if shot in IN_OPEN_WATER else "close"]
    return SAMPLES_IN_WATER if shot in IN_OPEN_WATER else SAMPLES_UP_CLOSE


def keep_one_look(folder, name):
    note = folder / LOOK_NOTE
    with held(folder / "look.lock"):
        frames_without_a_note = "classic" if any(folder.glob("[0-9]*.png")) else name
        present = (note.read_text(encoding="utf-8").strip() if note.exists() else "") or frames_without_a_note
        if present != name:
            raise SystemExit(f"{folder} holds {present} frames: pass --look {present}, or move them away first")
        note.write_text(name, encoding="utf-8")


def render_frames(arguments):
    update = SHOTS[arguments.shot](arguments.samples or usual_samples(arguments.shot))
    bpy.context.scene.render.resolution_percentage = arguments.percent
    for frame in range(arguments.start, arguments.frames, arguments.step):
        path = arguments.out / f"{frame:05d}.png"
        if path.exists():
            continue
        expose(update, frame, path)


def main():
    arguments = parse_arguments()
    look = arguments.look or usual_look(arguments.shot)
    choose_look(look)
    arguments.out.mkdir(parents=True, exist_ok=True)
    keep_one_look(arguments.out, look)
    with held(arguments.out / "rendering.lock", shared=True):
        render_frames(arguments)


main()
