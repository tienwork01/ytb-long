import argparse
import json
import subprocess

from PIL import Image, ImageOps

from cut_footage import ENCODING, FULL_FRAME, STILL_WIDTH
from rights import ASSETS, record_rights
from scene_props import STUDIO

FRAME = (1920, 1080)
CANVAS_COLOUR = (10, 16, 22)


def enlarged_part(crop):
    left, top, width, height = crop
    return f"crop={width}:{height}:{left}:{top}"


def cut_video(entry, source, target):
    window = ["-ss", str(entry.get("start", 0)), "-i", str(source), "-t", str(entry["seconds"])]
    picture = f"{enlarged_part(entry['crop'])},{FULL_FRAME}:flags=lanczos" if "crop" in entry else FULL_FRAME
    subprocess.run(["npx", "remotion", "ffmpeg", "-y", "-loglevel", "error", *window, *ENCODING, "-vf", picture, str(target)], cwd=STUDIO, check=True)


def cropped(entry, source):
    picture = Image.open(source).convert("RGB")
    left, top, width, height = entry.get("crop", (0, 0, *picture.size))
    return picture.crop((left, top, left + width, top + height))


def save_still(entry, source, target):
    picture = cropped(entry, source)
    width = min(STILL_WIDTH, max(FRAME[0], picture.width))
    ImageOps.fit(picture, (width, round(width * FRAME[1] / FRAME[0])), Image.LANCZOS).save(target, quality=93)


def save_canvas(entry, source, target):
    picture = cropped(entry, source)
    left, top, width = entry["place"]
    canvas = Image.new("RGB", FRAME, CANVAS_COLOUR)
    canvas.paste(picture.resize((width, round(picture.height * width / picture.width)), Image.LANCZOS), (left, top))
    canvas.save(target, quality=94)


MAKERS = {"video": cut_video, "still": save_still, "canvas": save_canvas}


def main():
    parser = argparse.ArgumentParser(description="Make the pictures listed in sources/<episode>.json into public/assets, each with a rights entry.")
    parser.add_argument("--episode", required=True)
    parser.add_argument("--only", action="append")
    arguments = parser.parse_args()
    plan = json.loads((STUDIO / "sources" / f"{arguments.episode}.json").read_text())
    for entry in plan["files"]:
        if arguments.only and entry["file"] not in arguments.only:
            continue
        origin = plan["origins"][entry["origin"]]
        MAKERS[entry["make"]](entry, STUDIO / origin.get("folder", "") / entry["from"], ASSETS / entry["file"])
        record_rights(entry["file"], {**origin, "changes": entry.get("changes", origin.get("changes"))})
        print(entry["file"], flush=True)


if __name__ == "__main__":
    main()
