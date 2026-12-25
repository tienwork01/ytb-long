import argparse
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from PIL import Image

THUMBNAIL = (160, 90)
REACH = 6
ALLOWANCE = 2.0


def thumbnail(path):
    try:
        with Image.open(path) as image:
            return np.asarray(image.convert("RGB").resize(THUMBNAIL), dtype=np.float32)
    except OSError:
        return np.full((THUMBNAIL[1], THUMBNAIL[0], 3), -255, dtype=np.float32)


def find_broken_frames(pictures):
    distances = []
    for index in range(len(pictures)):
        nearby = pictures[max(0, index - REACH) : index + REACH + 1]
        distances.append(float(np.abs(pictures[index] - np.median(nearby, axis=0)).mean()))
    usual = [float(np.median(distances[max(0, index - 2 * REACH) : index + 2 * REACH + 1])) for index in range(len(distances))]
    return [index for index, distance in enumerate(distances) if distance > 3 * usual[index] + ALLOWANCE]


def parse_arguments():
    parser = argparse.ArgumentParser(description="List frames of a 3D shot in which an object vanished; --discard renames them so they are rendered again.")
    parser.add_argument("folder", type=Path)
    parser.add_argument("--frames", type=int, required=True)
    parser.add_argument("--discard", action="store_true")
    return parser.parse_args()


def check_frames(folder, count, discard):
    paths = [folder / f"{number:05d}.png" for number in range(count)]
    absent = [path.name for path in paths if not path.exists()]
    present = [path for path in paths if path.exists()]
    with Pool(3) as pool:
        broken = find_broken_frames(pool.map(thumbnail, present))
    for index in broken if discard else []:
        present[index].replace(present[index].with_suffix(".broken"))
    sys.stdout.write(f"{folder.name}: {len(present)} frames, {len(absent)} absent, broken {[present[index].stem for index in broken]}\n")
    sys.stdout.flush()
    return not broken and not absent


def main():
    arguments = parse_arguments()
    return 0 if check_frames(arguments.folder, arguments.frames, arguments.discard) else 1


if __name__ == "__main__":
    sys.exit(main())
