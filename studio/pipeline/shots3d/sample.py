import argparse
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from approval import BLENDER, SAMPLES, Request, approve, code_fingerprint, objection, record_file, write_record
from look_check import LEAST_BACKGROUND_MOTION, WINDOW, background_motion
from scene_props import FPS, STUDIO

sys.path.insert(0, str(BLENDER))

from look import IN_OPEN_WATER, LOOKS, usual_look

CLIP_FRAMES = 60
CLIP_PERCENT = 34


@dataclass(frozen=True)
class Take:
    start: int
    stop: int
    step: int
    percent: int


def stills_of(frames):
    first, spacing = frames // 8, max(1, frames * 3 // 8)
    return Take(first, first + 2 * spacing + 1, spacing, 100)


def clip_of(frames):
    start = max(0, frames // 2 - CLIP_FRAMES // 2)
    return Take(start, min(frames, start + CLIP_FRAMES), 1, CLIP_PERCENT)


def render(request, folder, take):
    script = ["--python", str(BLENDER / "render_shot.py")]
    span = ["--start", str(take.start), "--frames", str(take.stop), "--step", str(take.step), "--percent", str(take.percent)]
    blender = ["blender", "--background", "--factory-startup", "--python-exit-code", "1"]
    subprocess.run([*blender, *script, "--", "--shot", request.shot, "--look", request.look, *span, "--out", str(folder)], stdout=subprocess.DEVNULL, check=True)


def encode(folder, start, target):
    source = ["-framerate", str(FPS), "-start_number", str(start), "-i", str(folder / "%05d.png")]
    codec = ["-vf", "crop=trunc(iw/2)*2:trunc(ih/2)*2", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p"]
    subprocess.run(["npx", "remotion", "ffmpeg", "-y", "-loglevel", "error", *source, *codec, str(target)], cwd=STUDIO, check=True)


def stack_stills(stills, target):
    sheet = Image.new("RGB", (960, 540 * len(stills)))
    for number, path in enumerate(stills):
        with Image.open(path) as picture:
            sheet.paste(picture.convert("RGB").resize((960, 540)), (0, 540 * number))
    sheet.save(target, quality=92)


def make_sample(request):
    shot, frames = request.shot, request.frames
    if shot in IN_OPEN_WATER and frames < WINDOW:
        raise SystemExit(f"{shot}: the look check needs at least {WINDOW} frames")
    target = SAMPLES / shot
    target.mkdir(parents=True, exist_ok=True)
    record_file(shot).unlink(missing_ok=True)
    fingerprint = code_fingerprint()
    with tempfile.TemporaryDirectory(dir=SAMPLES) as scratch:
        stills, clip = Path(scratch) / "stills", Path(scratch) / "clip"
        render(request, stills, stills_of(frames))
        render(request, clip, clip_of(frames))
        stack_stills(sorted(stills.glob("[0-9]*.png")), target / "stills.jpg")
        encode(clip, clip_of(frames).start, target / "clip.mp4")
        motion = background_motion(clip) if shot in IN_OPEN_WATER else None
    passed = motion is None or motion >= LEAST_BACKGROUND_MOTION
    write_record(shot, {"look": request.look, "frames": frames, "code": fingerprint, "background_motion": motion, "passed": passed, "approved": False})
    sys.stdout.write(f"{shot}: background motion {motion}, {'PASS' if passed else 'FAIL'}\nLook at {target}/stills.jpg and clip.mp4\n")
    return passed


def parse_arguments():
    parser = argparse.ArgumentParser(description="Make a cheap sample of a 3D shot, or approve it for the full render.")
    parser.add_argument("shot")
    parser.add_argument("--frames", type=int, required=True, help="length of the full shot")
    parser.add_argument("--look", choices=sorted(LOOKS), help="default: natural in open water, classic for fossils")
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--make", action="store_true", help="three stills and a two-second clip")
    action.add_argument("--approve", action="store_true", help="only after two independent reviewers chose the sample")
    action.add_argument("--may-render", action="store_true", help="exit 0 when the full render is allowed")
    return parser.parse_args()


def main():
    arguments = parse_arguments()
    request = Request(arguments.shot, arguments.look or usual_look(arguments.shot), arguments.frames)
    if arguments.make:
        return 0 if make_sample(request) else 1
    reason = approve(arguments.shot) if arguments.approve else objection(request)
    sys.stdout.write(f"{arguments.shot}: {reason or 'approved'}\n")
    return 1 if reason else 0


if __name__ == "__main__":
    sys.exit(main())
