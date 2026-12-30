import argparse
import json
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

from tools import STUDIO, run_blender, run_remotion

PHONE_WIDTH = 168


def render_plates(entries, folder):
    entries = [entry for entry in entries if not entry.get("generated")]
    plates = sorted({entry["plate"] for entry in entries})
    traced = sorted({entry["plate"] for entry in entries if entry["outline"]})
    flags = [flag for name in plates for flag in ("--plate", name)] + [flag for name in traced for flag in ("--traced", name)]
    run_blender("render_thumbnails.py", *flags, "--out", str(folder), check=True, stdout=subprocess.DEVNULL)


def compose(entry, folder, target):
    outline = entry["outline"] and {**entry["outline"], "points": json.loads((folder / f"{entry['plate']}.json").read_text(encoding="utf-8"))}
    props = {**{key: entry[key] for key in ("words", "place", "size")}, "plate": (folder / f"{entry['plate']}.png").relative_to(STUDIO / "public").as_posix(), "outline": outline, "graded": not entry.get("generated", False), **({"stroke": entry["stroke"]} if "stroke" in entry else {})}
    with tempfile.TemporaryDirectory() as scratch:
        props_file = Path(scratch) / "props.json"
        props_file.write_text(json.dumps(props), encoding="utf-8")
        run_remotion("still", "src/index.ts", "Thumbnail", str(target), f"--props={props_file}", "--image-format=jpeg", "--jpeg-quality=92", "--log=error")


def phone_sheet(paths, target):
    height = PHONE_WIDTH * 9 // 16
    sheet = Image.new("RGB", ((PHONE_WIDTH + 12) * len(paths) + 12, height + 24), "white")
    for number, path in enumerate(paths):
        sheet.paste(Image.open(path).resize((PHONE_WIDTH, height), Image.LANCZOS), (12 + number * (PHONE_WIDTH + 12), 12))
    sheet.save(target)


def main():
    parser = argparse.ArgumentParser(description="Render every thumbnail option of an episode plus a phone-size check sheet.")
    parser.add_argument("--episode", required=True)
    parser.add_argument("--keep-plates", action="store_true")
    arguments = parser.parse_args()
    entries = json.loads((STUDIO / "episodes" / f"{arguments.episode}-thumbnails.json").read_text(encoding="utf-8"))
    folder = STUDIO / "public" / "build" / "thumbnails" / arguments.episode
    output = STUDIO / "out" / "thumbnails" / arguments.episode
    output.mkdir(parents=True, exist_ok=True)
    if not arguments.keep_plates:
        render_plates(entries, folder)
    targets = [output / f"{entry['name']}.jpg" for entry in entries]
    for entry, target in zip(entries, targets):
        compose(entry, folder, target)
    phone_sheet(targets, output / "phone-size.png")


if __name__ == "__main__":
    main()
