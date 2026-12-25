from concurrent.futures import ProcessPoolExecutor
from functools import partial

import numpy as np
from PIL import Image

WATER_TO_LAMPLIGHT = np.array([[0.70, 0.10, 0.425], [0.555, 0.35, 0.0875], [0.475, 0.25, 0.045]], dtype=np.float32)
WORKERS = 4


def relight_frame(target_folder, source):
    pixels = np.asarray(Image.open(source).convert("RGB"), dtype=np.float32)
    relit = np.clip(pixels @ WATER_TO_LAMPLIGHT.T, 0, 255).round().astype(np.uint8)
    Image.fromarray(relit).save(target_folder / source.name, compress_level=1)


def relight(frames, target_folder):
    with ProcessPoolExecutor(WORKERS) as pool:
        list(pool.map(partial(relight_frame, target_folder), sorted(frames.glob("*.png")), chunksize=8))
