import argparse
import json
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

from tools import STUDIO, run_blender, run_remotion

PHONE_WIDTH = 168
PLATE_SIZE = (1920, 1080)


def render_plates(entries, folder):
    entries = [entry for entry in entries if not entry.get("generated")]
    plates = sorted({entry["plate"] for entry in entries})
    traced = sorted({entry["plate"] for entry in entries if entry["outline"]})
    flags = [flag for name in plates for flag in ("--plate", name)] + [flag for name in traced for flag in ("--traced", name)]
    run_blender("render_thumbnails.py", *flags, "--out", str(folder), check=True, stdout=subprocess.DEVNULL)


def crop_plate(entry, folder):
    left, top, width = entry["crop"]
    scale = PLATE_SIZE[0] / width
    source = Image.open(STUDIO.parent / entry["source"]).convert("RGB")
    plate = source.resize(PLATE_SIZE, Image.LANCZOS, box=(left, top, left + width, top + PLATE_SIZE[1] / scale))
    flip = entry.get("flip", False)
    (ImageOps.mirror(plate) if flip else plate).save(folder / f"{entry['plate']}.png")
    if entry["outline"]:
        points = [[(x - left) * scale, (y - top) * scale] for x, y in entry["outline"]["points"]]
        points = [[PLATE_SIZE[0] - x if flip else x, y] for x, y in points]
        (folder / f"{entry['plate']}.json").write_text(json.dumps(points), encoding="utf-8")
        if entry.get("pop"):
            pop(folder / f"{entry['plate']}.png", points)


def pop(path, points):
    """Make the outlined animal read at phone size: darken the sea around it, lift and sharpen the animal itself."""
    plate = Image.open(path).convert("RGB")
    inside = Image.new("L", PLATE_SIZE, 0)
    ImageDraw.Draw(inside).polygon([tuple(point) for point in points], fill=255)
    inside = inside.filter(ImageFilter.GaussianBlur(6))
    waterline = min(y for _, y in points) - 40
    sea = Image.new("L", PLATE_SIZE, 0)
    ImageDraw.Draw(sea).rectangle([0, waterline, PLATE_SIZE[0], PLATE_SIZE[1]], fill=255)
    sea = sea.filter(ImageFilter.GaussianBlur(40))
    darker = ImageEnhance.Brightness(ImageEnhance.Contrast(plate).enhance(1.12)).enhance(0.78)
    plate = Image.composite(darker, plate, sea)
    lifted = ImageEnhance.Brightness(ImageEnhance.Contrast(plate.filter(ImageFilter.UnsharpMask(radius=2, percent=80, threshold=2))).enhance(1.15)).enhance(1.22)
    Image.composite(lifted, plate, inside).save(path)


def compose(entry, folder, target):
    outline = entry["outline"] and {**entry["outline"], "points": json.loads((folder / f"{entry['plate']}.json").read_text(encoding="utf-8"))}
    props = {**{key: entry[key] for key in ("words", "place", "size")}, "plate": (folder / f"{entry['plate']}.png").relative_to(STUDIO / "public").as_posix(), "outline": outline, "graded": not entry.get("generated", False)}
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
    folder.mkdir(parents=True, exist_ok=True)
    for entry in entries:
        if "crop" in entry:
            crop_plate(entry, folder)
    targets = [output / f"{entry['name']}.jpg" for entry in entries]
    for entry, target in zip(entries, targets):
        compose(entry, folder, target)
    phone_sheet(targets, output / "phone-size.png")


if __name__ == "__main__":
    main()
