"""Second round of AV01 thumbnail plates: real CID film frames, cropped to 16:9, sharpened and graded.

c-tailfire: the tail camera looking down the fuselage as the fireball rises from the wing (film clip V09).
d-cockpit: the dummy pilot in the cockpit with fire outside the windshield (film clip V12b).
Frames come from studio/sources/footage/av01 (NASA film, public domain); pick the sharpest of a few candidates.
Run: uv run python pipeline/av01_thumb_plates2.py
"""
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

STUDIO = Path(__file__).resolve().parents[1]
FFMPEG = STUDIO / "node_modules" / "@remotion" / "compositor-win32-x64-msvc" / "ffmpeg.exe"
FOOTAGE = STUDIO / "sources" / "footage" / "av01"
OUT = STUDIO / "public" / "build" / "thumbnails" / "av01"
W, H = 1920, 1080
PICTURE = (240, 0, 1680, 1080)  # the 4:3 film inside the 1920x1080 clip

PLATES = {
    # name: clip, candidate times, crop top as a share of the spare height (0 = top, 1 = bottom)
    "c-tailfire": ("V09_902-932.mp4", [20.6, 20.8, 21.0], 0.45),
    "d-cockpit": ("V12b_1340-1400.mp4", [10.0, 10.5, 11.0], 0.30),
    # ground camera, fire moving fast: fewer frames in the stack
    "e-wingfire": ("V07_620-646.mp4", [13.8, 14.0, 14.2], 0.0),
}
STACKS = {"e-wingfire": 3, "f-tailfire-early": 5, "g-wingimpact": 3}
# round 3 (blind click test): frames where the aircraft still reads, explicit crop boxes in clip pixels
CROPS = {
    "f-tailfire-early": ("V09_902-932.mp4", [20.2, 20.25, 20.3], (240, 135, 1680, 945)),
    "g-wingimpact": ("V07_620-646.mp4", [12.9, 13.0, 13.1], (420, 0, 1680, 709)),
}
# where the words sit: a dark bed so amber and white words read over the fire
TEXT_BED = {"c-tailfire": (0.0, 1.0), "e-wingfire": (0.0, 1.0), "d-cockpit": (1.0, 1.0), "f-tailfire-early": (0.0, 1.0), "g-wingimpact": (1.0, 0.0)}
# red pointer (tail, tip) in output pixels: the spot where the fire starts
ARROWS = {"g-wingimpact": ((1580, 470), (1250, 610))}
# lift the shadows so the fuselage and wing root read at phone size
LIFT = {"f-tailfire-early": 0.78}
RED = (232, 28, 28)


STACK = 7  # consecutive frames averaged: film grain changes every frame, the camera rides on the aircraft


def frame(clip, seconds, folder, count=STACK):
    """Median of `count` consecutive frames centred on `seconds`; this removes most of the film grain."""
    pattern = folder / f"{clip}_{seconds}_%02d.png"
    start = max(0.0, seconds - (count // 2) / 30)
    subprocess.run([str(FFMPEG), "-nostdin", "-loglevel", "error", "-y", "-ss", f"{start:.3f}", "-i", str(FOOTAGE / clip), "-frames:v", str(count), str(pattern)], check=True)
    stack = [np.asarray(Image.open(path).convert("RGB"), dtype=float) for path in sorted(folder.glob(f"{clip}_{seconds}_*.png"))]
    return Image.fromarray(np.clip(np.median(stack, axis=0), 0, 255).astype(np.uint8))


def sharpness(image):
    grey = np.asarray(image.convert("L"), dtype=float)
    laplace = grey[1:-1, 1:-1] * 4 - grey[:-2, 1:-1] - grey[2:, 1:-1] - grey[1:-1, :-2] - grey[1:-1, 2:]
    return float(laplace.var())


def to_16_9(image, top_share):
    picture = image.crop(PICTURE)
    height = round(picture.width * 9 / 16)
    top = round((picture.height - height) * top_share)
    return picture.crop((0, top, picture.width, top + height)).resize((W, H), Image.LANCZOS)


def text_bed(image, corner):
    """Darken an ellipse around one corner (x, y as shares of the frame) where the words go."""
    yy, xx = np.mgrid[0:H, 0:W]
    cx, cy = corner[0] * W, corner[1] * H
    reach = np.sqrt(((xx - cx) / (W * 0.62)) ** 2 + ((yy - cy) / (H * 0.78)) ** 2)
    shade = 1.0 - 0.72 * np.clip(1.0 - reach, 0, 1) ** 0.8
    pixels = np.asarray(image, dtype=float) * shade[..., None]
    return Image.fromarray(np.clip(pixels, 0, 255).astype(np.uint8))


def arrow(image, tail, tip, width=38):
    """A thick red arrow with a thin dark edge, drawn at 2x and scaled down for clean edges."""
    from PIL import ImageDraw
    big = image.resize((W * 2, H * 2), Image.LANCZOS)
    draw = ImageDraw.Draw(big)
    (x0, y0), (x1, y1) = [(2 * x, 2 * y) for x, y in (tail, tip)]
    length = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    ux, uy = (x1 - x0) / length, (y1 - y0) / length
    head = 2 * width * 2.6
    base = (x1 - ux * head, y1 - uy * head)
    wing = (-uy * head * 0.62, ux * head * 0.62)
    for colour, grow in (((4, 8, 14), 10), (RED, 0)):
        draw.line([(x0, y0), base], fill=colour, width=2 * width + grow)
        tipx, tipy = x1 + ux * grow, y1 + uy * grow
        draw.polygon([(tipx, tipy), (base[0] + wing[0] * (1 + grow / 60), base[1] + wing[1] * (1 + grow / 60)), (base[0] - wing[0] * (1 + grow / 60), base[1] - wing[1] * (1 + grow / 60))], fill=colour)
    return big.resize((W, H), Image.LANCZOS)


def grade(image):
    # film grain and softness from the 1984 transfer: denoise lightly, then sharpen edges
    image = image.filter(ImageFilter.UnsharpMask(radius=3.0, percent=90, threshold=4))
    image = image.filter(ImageFilter.UnsharpMask(radius=1.2, percent=45, threshold=3))
    image = ImageEnhance.Contrast(image).enhance(1.18)
    image = ImageEnhance.Color(image).enhance(1.22)
    # vignette keeps the eye on the centre and gives the words a darker bed
    yy, xx = np.mgrid[0:H, 0:W]
    distance = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    shade = np.clip(1.0 - 0.38 * np.clip(distance - 0.45, 0, None), 0.55, 1.0)
    pixels = np.asarray(image, dtype=float) * shade[..., None]
    return Image.fromarray(np.clip(pixels, 0, 255).astype(np.uint8))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as scratch:
        for name, (clip, times, top_share) in PLATES.items():
            candidates = [(sharpness(to_16_9(image, top_share)), seconds, image) for seconds in times for image in [frame(clip, seconds, Path(scratch), STACKS.get(name, STACK))]]
            score, seconds, image = max(candidates, key=lambda item: item[0])
            text_bed(grade(to_16_9(image, top_share)), TEXT_BED[name]).save(OUT / f"{name}.png")
            print(f"{name}: {clip} t={seconds} sharpness {score:.0f} (of {', '.join(f'{c[1]}:{c[0]:.0f}' for c in candidates)})")


def main_crops():
    with tempfile.TemporaryDirectory() as scratch:
        for name, (clip, times, box) in CROPS.items():
            fit = lambda image: image.crop(box).resize((W, H), Image.LANCZOS)
            candidates = [(sharpness(fit(image)), seconds, image) for seconds in times for image in [frame(clip, seconds, Path(scratch), STACKS.get(name, STACK))]]
            score, seconds, image = max(candidates, key=lambda item: item[0])
            graded = grade(fit(image))
            if name in LIFT:
                pixels = np.asarray(graded, dtype=float) / 255
                graded = Image.fromarray((np.clip(pixels ** LIFT[name], 0, 1) * 255).astype(np.uint8))
            plate = text_bed(graded, TEXT_BED[name])
            if name in ARROWS:
                plate = arrow(plate, *ARROWS[name])
            plate.save(OUT / f"{name}.png")
            print(f"{name}: {clip} t={seconds} sharpness {score:.0f}")


if __name__ == "__main__":
    import sys
    main_crops() if "--round3" in sys.argv else main()
