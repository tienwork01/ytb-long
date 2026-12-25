"""Remove the white page around a printed photo: flood from the border, keep the largest remaining piece."""
import argparse
import sys
from collections import deque
from pathlib import Path

import bpy
import numpy as np

STEPS = ((0, 1), (1, 0), (0, -1), (-1, 0))


def parse_arguments():
    parser = argparse.ArgumentParser()
    parser.add_argument("--photo", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--crop", type=int, nargs=4, metavar=("LEFT", "TOP", "RIGHT", "BOTTOM"), required=True)
    parser.add_argument("--white", type=float, default=0.80)
    return parser.parse_args(sys.argv[sys.argv.index("--") + 1 :])


def read_pixels(path):
    image = bpy.data.images.load(str(path))
    width, height = image.size
    pixels = np.empty(width * height * 4, np.float32)
    image.pixels.foreach_get(pixels)
    return pixels.reshape(height, width, 4)[::-1].copy()


def write_pixels(path, pixels):
    height, width = pixels.shape[:2]
    image = bpy.data.images.new("cutout", width, height, alpha=True)
    image.alpha_mode = "STRAIGHT"
    image.pixels.foreach_set(pixels[::-1].ravel())
    image.filepath_raw, image.file_format = str(path), "PNG"
    image.save()


def flood(mask, seeds):
    reached = np.zeros_like(mask)
    queue = deque(seed for seed in seeds if mask[seed])
    for seed in queue:
        reached[seed] = True
    while queue:
        row, column = queue.popleft()
        for down, right in STEPS:
            spot = (row + down, column + right)
            if 0 <= spot[0] < mask.shape[0] and 0 <= spot[1] < mask.shape[1] and mask[spot] and not reached[spot]:
                reached[spot] = True
                queue.append(spot)
    return reached


def border_spots(shape):
    rows, columns = shape
    return [(row, column) for row in range(rows) for column in range(columns) if row in (0, rows - 1) or column in (0, columns - 1)]


def largest_piece(mask):
    remaining, best = mask.copy(), np.zeros_like(mask)
    while remaining.any():
        piece = flood(remaining, [tuple(np.argwhere(remaining)[0])])
        remaining &= ~piece
        if piece.sum() > best.sum():
            best = piece
    return best


def soften(mask):
    padded = np.pad(mask.astype(np.float32), 1, mode="edge")
    return sum(padded[1 + down : padded.shape[0] - 1 + down, 1 + right : padded.shape[1] - 1 + right] for down in (-1, 0, 1) for right in (-1, 0, 1)) / 9


def main():
    arguments = parse_arguments()
    left, top, right, bottom = arguments.crop
    photo = read_pixels(arguments.photo)[top:bottom, left:right]
    page = flood(photo[:, :, :3].min(axis=2) > arguments.white, border_spots(photo.shape[:2]))
    photo[:, :, 3] = np.clip(2 * soften(largest_piece(~page)) - 1, 0, 1)
    arguments.out.parent.mkdir(parents=True, exist_ok=True)
    write_pixels(arguments.out, photo)


main()
