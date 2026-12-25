import os

import bpy
import numpy as np

from look import chosen_look

FPS = 30
SHUTTER = 0.5
GRAIN = 0.005
VIGNETTE = 0.20


def render_to(path):
    bpy.context.scene.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)


def read_pixels(path):
    image = bpy.data.images.load(str(path))
    pixels = np.empty(len(image.pixels), dtype=np.float32)
    image.pixels.foreach_get(pixels)
    width, height = image.size
    bpy.data.images.remove(image)
    return pixels.reshape(height, width, 4)


def save_pixels(pixels, path):
    height, width = pixels.shape[:2]
    image = bpy.data.images.new("frame", width, height)
    image.pixels.foreach_set(pixels.astype(np.float32).ravel())
    image.filepath_raw, image.file_format = str(path), "PNG"
    image.save()
    bpy.data.images.remove(image)


def through_a_lens(pixels, frame):
    height, width = pixels.shape[:2]
    y, x = np.ogrid[-1 : 1 : height * 1j, -1 : 1 : width * 1j]
    falloff = 1 - VIGNETTE * ((x**2 + y**2) / 2) ** 1.5
    grain = np.random.default_rng(frame).normal(0, GRAIN, (height, width))
    pixels[..., :3] = np.clip(pixels[..., :3] * falloff[..., None] + grain[..., None], 0, 1)
    return pixels


def expose(update, frame, path):
    exposures = chosen_look().exposures
    if exposures == 1:
        update(frame / FPS)
        render_to(path)
        return
    scratch = path.with_name(f"exposure-{os.getpid()}.bmp")
    settings = bpy.context.scene.render.image_settings
    settings.file_format = "BMP"
    total = 0
    for number in range(exposures):
        update((frame + SHUTTER * number / exposures) / FPS)
        render_to(scratch)
        total = total + read_pixels(scratch)
    scratch.unlink()
    save_pixels(through_a_lens(total / exposures, frame), path)
