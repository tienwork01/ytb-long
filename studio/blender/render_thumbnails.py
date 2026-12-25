import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import bpy
import numpy as np

from contour import smooth_closed, trace_boundary
from shots.whale_thumbnails import PLATES

SAMPLES = 48
CONTOUR_SMOOTHING, CONTOUR_STEP = 6, 6


def render_to(path, see_through):
    render = bpy.context.scene.render
    render.film_transparent = see_through
    render.image_settings.color_mode = "RGBA" if see_through else "RGB"
    render.filepath = str(path)
    bpy.ops.render.render(write_still=True)


def silhouette(path):
    image = bpy.data.images.load(str(path))
    width, height = image.size
    pixels = np.empty(width * height * 4, np.float32)
    image.pixels.foreach_get(pixels)
    solid = pixels.reshape(height, width, 4)[::-1, :, 3] > 0.5
    return smooth_closed(trace_boundary(solid).astype(float), CONTOUR_SMOOTHING)[::CONTOUR_STEP]


def main():
    parser = argparse.ArgumentParser(description="Render the text-free background plates of an episode's thumbnails.")
    parser.add_argument("--plate", choices=sorted(PLATES), action="append", required=True)
    parser.add_argument("--traced", action="append", default=[], help="plates that also need their silhouette as JSON")
    parser.add_argument("--out", type=Path, required=True)
    arguments = parser.parse_args(sys.argv[sys.argv.index("--") + 1 :])
    arguments.out.mkdir(parents=True, exist_ok=True)
    for name in arguments.plate:
        PLATES[name](SAMPLES)
        render_to(arguments.out / f"{name}.png", see_through=False)
        if name in arguments.traced:
            cutout = arguments.out / f"{name}-cutout.png"
            render_to(cutout, see_through=True)
            (arguments.out / f"{name}.json").write_text(json.dumps(np.round(silhouette(cutout), 1).tolist()), encoding="utf-8")


main()
