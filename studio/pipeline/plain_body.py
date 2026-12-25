import argparse
import json

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from rights import ASSETS, OWN_WORK, record_rights
from scene_props import STUDIO

CANVAS = (2400, 1040)
SMOOTH_STEPS = 8
LIGHT_BACK, DARK_BELLY = 158, 104


def smooth_outline(points):
    current, following = points, np.roll(points, -1, axis=0)
    before, after = np.roll(points, 1, axis=0), np.roll(points, -2, axis=0)
    curves = [0.5 * (2 * current + (following - before) * t + (2 * before - 5 * current + 4 * following - after) * t**2 + (3 * current - before - 3 * following + after) * t**3) for t in np.arange(SMOOTH_STEPS) / SMOOTH_STEPS]
    return np.stack(curves, axis=1).reshape(-1, 2)


def silhouette(points):
    left, right = points[:, 0].min(), points[:, 0].max()
    snout_y = points[points[:, 0].argmin(), 1]
    scale = CANVAS[0] / (right - left)
    placed = (points - [left, snout_y]) * scale + [0, CANVAS[1] / 2]
    mask = Image.new("L", CANVAS)
    ImageDraw.Draw(mask).polygon([tuple(point) for point in placed], fill=255)
    return mask


def shaded(mask):
    shade = np.linspace(LIGHT_BACK, DARK_BELLY, CANVAS[1])[:, None] * np.ones(CANVAS[0])
    grey = Image.fromarray(shade.astype(np.uint8))
    return Image.merge("RGBA", (grey, grey, grey, mask.filter(ImageFilter.GaussianBlur(1))))


def main():
    parser = argparse.ArgumentParser(description="Fill a hand-drawn outline with plain grey so it reads as a body without inventing skin detail.")
    parser.add_argument("shape")
    name = parser.parse_args().shape
    source = json.loads((STUDIO / "src" / "shapes" / "hand-drawn.json").read_text(encoding="utf-8"))[name]
    points = np.array(source["polygons"][0], dtype=float)
    body = shaded(silhouette(smooth_outline(points) if source.get("smooth") else points))
    file = f"body-{name}.png"
    body.save(ASSETS / file)
    record_rights(file, {**OWN_WORK, "source": "Drawn in this project", "changes": "Plain grey fill of the project's own outline, no skin detail shown"})


if __name__ == "__main__":
    main()
