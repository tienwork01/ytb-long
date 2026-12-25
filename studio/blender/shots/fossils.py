import math

import numpy as np

from creature.tooth import build_tooth
from creature.vertebra import build_fragment, build_vertebra_model, ripple
from creature.surface import Surface, grid_faces, smoothstep
from ocean.scene import surface_to_object
from ocean.stone import clay_rock, fossil_stone, tooth_enamel
from shots.stage import CLEAR_WATER, CameraKey, Panel, Stage, add_area, add_sun

WARM, COOL = (1.0, 0.84, 0.62), (0.45, 0.78, 1.0)
CM = 0.1


def light_fossil(aim=(0, 0, 0), strength=1.0):
    add_area(Panel((-4.6, -2.6, 4.2), 780 * strength, 1.5, WARM), aim)
    add_area(Panel((5.0, 1.5, 2.5), 420 * strength, 2.0, COOL), aim)
    add_sun((60, 0, 25), 0.35 * strength, (0.5, 0.8, 1.0))


def standing(surface, material, radius, location=(0, 0, 0)):
    model = surface_to_object("fossil", surface, material)
    model.scale, model.location = (radius, radius, radius), location
    model.rotation_euler = (math.radians(90), 0, 0)
    return model


def vertebra_pair(samples):
    stage = Stage(samples, lens=55, snow=False)
    stone = fossil_stone(CLEAR_WATER)
    small = standing(build_vertebra_model(3), stone, 7.75 * CM, (-1.0, 0, -0.375))
    large = standing(build_vertebra_model(11), stone, 11.5 * CM, (1.0, 0, 0))
    light_fossil()
    keys = [CameraKey(0, (-0.9, -8.4, 0.7), (-0.25, 0, 0.1)), CameraKey(20, (1.3, -7.0, 0.3), (-0.25, 0, 0.1))]

    def update(seconds):
        small.rotation_euler[2] = 0.30 * math.sin(seconds * 0.35)
        large.rotation_euler[2] = 0.26 * math.sin(seconds * 0.35 + 0.7)
        stage.advance(seconds, keys)

    return update


def lone_vertebra(samples):
    stage = Stage(samples, lens=60, snow=False)
    hero = standing(build_vertebra_model(3), fossil_stone(CLEAR_WATER), 1.15, (0, 0, 0))
    light_fossil()
    keys = [CameraKey(0, (0.6, -4.3, 0.5), (-0.5, 0, 0)), CameraKey(20, (-0.9, -5.6, 0.2), (-0.9, 0, 0))]

    def update(seconds):
        hero.rotation_euler[2] = -0.55 + 0.085 * seconds
        stage.advance(seconds, keys)

    return update


def fragments(samples):
    stage = Stage(samples, lens=60, snow=False)
    stone = fossil_stone(CLEAR_WATER)
    pieces = [standing(build_fragment(start, end, 11), stone, 0.92) for number, (start, end) in enumerate(((20, 138), (142, 232), (236, 377)))]
    headings = [math.radians(angle) for angle in (79, 187, 306)]
    light_fossil()
    keys = [CameraKey(0, (0.4, -6.6, 0.2), (-0.35, 0, 0)), CameraKey(20, (-0.5, -6.2, 0.6), (-0.35, 0, 0.1))]

    def update(seconds):
        apart = 0.62 * float(smoothstep(1.2, 9.0, seconds)) + 0.012 * seconds
        for number, (piece, heading) in enumerate(zip(pieces, headings)):
            piece.location = (apart * math.cos(heading), 0.25 * apart * (number - 1), apart * math.sin(heading) * 0.8)
            piece.rotation_euler = (math.radians(90) + 0.35 * apart * (number - 1), 0.4 * apart * (1 - number), 0.3 * apart)
        stage.advance(seconds, keys)

    return update


def lone_fragment(samples):
    stage = Stage(samples, lens=60, snow=False)
    piece = standing(build_fragment(35, 150, 11), fossil_stone(CLEAR_WATER), 1.5, (0, 0, -0.75))
    light_fossil(strength=1.1)
    keys = [CameraKey(0, (1.2, -5.8, 1.1), (-0.5, 0, 0)), CameraKey(20, (-0.7, -4.6, 0.3), (-0.5, 0, 0))]

    def update(seconds):
        piece.rotation_euler[2] = 0.45 - 0.05 * seconds
        stage.advance(seconds, keys)

    return update


def teeth(samples):
    stage = Stage(samples, lens=60, snow=False)
    enamel = tooth_enamel(CLEAR_WATER)
    giant, white = (surface_to_object(name, build_tooth(), enamel) for name in ("giant", "white"))
    giant.rotation_euler[0] = white.rotation_euler[0] = math.radians(180)
    giant.scale, giant.location = (1.65,) * 3, (0.85, 0, -0.80)
    white.scale, white.location = (0.60,) * 3, (-0.75, 0, -0.80)
    light_fossil(strength=1.25)
    add_area(Panel((0.0, -6.5, 1.5), 260, 2.6, WARM), (0.2, 0, 0))
    keys = [CameraKey(0, (-0.7, -7.2, 0.6), (-0.1, 0, 0.1)), CameraKey(22, (1.0, -6.0, 0.2), (-0.1, 0, 0.1))]

    def update(seconds):
        giant.rotation_euler[2] = 0.45 * math.sin(seconds * 0.3)
        white.rotation_euler[2] = 0.45 * math.sin(seconds * 0.3 + 0.5)
        stage.advance(seconds, keys)

    return update


def lone_tooth(samples):
    stage = Stage(samples, lens=60, snow=False)
    tooth = surface_to_object("tooth", build_tooth(), tooth_enamel(CLEAR_WATER))
    tooth.rotation_euler[0], tooth.scale, tooth.location = math.radians(180), (1.95,) * 3, (0.75, 0, -1.0)
    light_fossil(strength=1.25)
    add_area(Panel((0.5, -6.5, 1.5), 260, 2.6, WARM), (0.75, 0, 0))
    keys = [CameraKey(0, (-0.6, -7.4, 0.5), (0, 0, 0)), CameraKey(15, (0.8, -6.0, 0.2), (0, 0, 0))]

    def update(seconds):
        tooth.rotation_euler[2] = 0.6 * math.sin(seconds * 0.3 - 0.8)
        stage.advance(seconds, keys)

    return update


def rock_wall():
    x, z = np.meshgrid(np.linspace(-9, 9, 420), np.linspace(-6, 6, 300), indexing="ij")
    beds = z * 1.5 + 0.35 * ripple(x * 0.4, 5)
    strata = 0.34 * (beds - np.floor(beds)) ** 3 + 0.30 * ripple(x * 0.7 + 0.4 * z, 6) + 0.10 * ripple(x * 3.1 - z * 1.9, 8, 7) + 0.05 * ripple(x * 7.3 + z * 9.1, 9, 7)
    flat = 1 - np.exp(-(((x - 0.9) ** 2 + z**2) / 1.9) ** 3)
    strata = strata * flat + 0.25 * (1 - flat)
    socket = -0.55 * np.exp(-((x - 0.9) ** 2 + z**2) / 1.1)
    vertices = np.stack([x, -strata - socket + 0.45, z], axis=-1).reshape(-1, 3)
    return Surface(vertices, grid_faces(420, 300, wrap=False), np.ones(len(vertices)), np.zeros(len(vertices)))


def in_the_rock(samples):
    stage = Stage(samples, lens=45, snow=False, dry=True)
    surface_to_object("wall", rock_wall(), clay_rock(0))
    bone = standing(build_vertebra_model(11), fossil_stone(0), 0.95, (0.9, 0.42, 0))
    bone.rotation_euler = (math.radians(74), 0.12, 0.35)
    add_area(Panel((-4.5, -3.0, 4.0), 520, 1.4, WARM), (0.7, 0, 0))
    add_area(Panel((5.0, -3.5, 1.0), 120, 2.0, COOL), (0.9, 0, 0))
    keys = [CameraKey(0, (-1.6, -6.8, 0.9), (-0.2, 0, 0)), CameraKey(20, (0.8, -4.6, 0.1), (0.1, 0, 0))]
    return lambda seconds: stage.advance(seconds, keys)
