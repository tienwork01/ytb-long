import argparse
import json
import subprocess

from PIL import Image

from rights import ASSETS, record_rights
from scene_props import FPS, STUDIO

FOOTAGE = STUDIO / "sources" / "footage"
STILL_WIDTH = 2880
ENCODING = ["-an", "-r", str(FPS), "-c:v", "libx264", "-crf", "15", "-pix_fmt", "yuv420p", "-g", "15"]
FULL_FRAME = "scale=1920:1080"
VIDEO_OPTIONS = [*ENCODING, "-vf", FULL_FRAME]


def cut_clip(cut, source, target):
    window = ["-ss", str(cut["start"]), "-i", str(source), "-t", str(cut["seconds"])]
    subprocess.run(["npx", "remotion", "ffmpeg", "-y", "-loglevel", "error", *window, *VIDEO_OPTIONS, str(target)], cwd=STUDIO, check=True)
    return f"Trimmed to {cut['start']}-{round(cut['start'] + cut['seconds'], 2)} s, sound removed, re-encoded, colour adjusted, captions added"


def resize_still(source, target):
    picture = Image.open(source).convert("RGB")
    if picture.width > STILL_WIDTH:
        picture = picture.resize((STILL_WIDTH, round(picture.height * STILL_WIDTH / picture.width)), Image.LANCZOS)
    picture.save(target, quality=92)
    return "Resized, cropped by the frame, slow zoom, colour adjusted, captions added"


def main():
    parser = argparse.ArgumentParser(description="Cut the approved footage listed in sources/cuts.json into public/assets.")
    parser.add_argument("--only", action="append")
    arguments = parser.parse_args()
    plan = json.loads((STUDIO / "sources" / "cuts.json").read_text())
    for cut in plan["cuts"]:
        if arguments.only and cut["file"] not in arguments.only:
            continue
        origin = {**plan["origins"][cut["from"]], **cut.get("credit", {})}
        source, target = FOOTAGE / cut["from"], ASSETS / cut["file"]
        changes = cut_clip(cut, source, target) if "start" in cut else resize_still(source, target)
        record_rights(cut["file"], {**origin, "changes": changes})


if __name__ == "__main__":
    main()
