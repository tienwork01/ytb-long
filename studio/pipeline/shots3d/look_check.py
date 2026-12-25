import argparse
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

SMALL = (160, 90)
TILES = (9, 16)
WINDOW = 45
# Measured 2026-12-24: old water shots 0.02-0.09, natural look 0.46-0.58, real footage from 0.80.
LEAST_BACKGROUND_MOTION = 0.30


def small_frame(path):
    with Image.open(path) as image:
        return np.asarray(image.convert("L").resize(SMALL, Image.Resampling.BOX).filter(ImageFilter.GaussianBlur(1.5)), dtype=np.float32)


def background_motion(folder):
    """How much the calmest quarter of the picture changes within one window, in grey levels."""
    paths = sorted(folder.glob("[0-9]*.png"))
    numbers = [int(path.stem) for path in paths]
    if len(paths) < WINDOW or numbers != list(range(numbers[0], numbers[0] + len(paths))):
        raise ValueError(f"{folder}: {len(paths)} frames, at least {WINDOW} consecutive ones are needed")
    pictures = np.stack([small_frame(path) for path in paths])
    changes = []
    for start in range(0, len(pictures) - WINDOW + 1, WINDOW):
        spread = pictures[start : start + WINDOW].std(axis=0)
        tiles = spread.reshape(TILES[0], SMALL[1] // TILES[0], TILES[1], SMALL[0] // TILES[1]).mean(axis=(1, 3))
        changes.append(np.percentile(tiles, 25))
    return float(np.median(changes))


def main():
    parser = argparse.ArgumentParser(description="Fail when the water behind a 3D shot stands still, as if painted on the screen.")
    parser.add_argument("folders", type=Path, nargs="+")
    motions = [(folder, background_motion(folder)) for folder in parser.parse_args().folders]
    for folder, motion in motions:
        verdict = "PASS" if motion >= LEAST_BACKGROUND_MOTION else "FAIL: the background stands still"
        sys.stdout.write(f"{folder}: background motion {motion:.2f}, {verdict}\n")
    return 0 if min(motion for _, motion in motions) >= LEAST_BACKGROUND_MOTION else 1


if __name__ == "__main__":
    sys.exit(main())
