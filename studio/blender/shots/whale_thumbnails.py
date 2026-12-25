from dataclasses import replace

from creature.blue_whale.krill import ahead_or_swallowed, girth_at, swarm_surface
from ocean.scene import Placement, place, surface_to_object
from ocean.whale_skin import krill_material
from shots.gulp import FPS, LENGTH, LungingWhale, gulp_at, light_whale, rehearse_swarm, undulate
from shots.harbor_crane import whale_on_crane
from shots.stage import CLEAR_WATER, CameraKey, Stage, add_sun

WIDEST_MOUTH_SECONDS = 2.35
KRILL_SIZE = 0.0015


def still_camera(position, aim):
    return [CameraKey(0, position, aim)]


def bright_stage(samples, lens, snow=True):
    stage = Stage(samples, lens=lens, snow=snow)
    light_whale(stage)
    add_sun((48, 0, -62), 3.2, (0.85, 0.97, 1.0))
    return stage


def whale_alone(samples):
    stage = bright_stage(samples, lens=34, snow=False)
    LungingWhale(Placement(LENGTH, (-7.0, 0, 0.3))).pose(0.0)
    stage.advance(0, still_camera((-14.0, -11.6, 1.4), (-1.0, 0, -0.5)))


def add_tidy_swarm(whale):
    body = whale.rests["body"]
    _, scenes = rehearse_swarm(body)
    krill = ahead_or_swallowed(scenes[round(WIDEST_MOUTH_SECONDS * FPS)], girth_at(body, gulp_at(WIDEST_MOUTH_SECONDS)))
    surface, _ = swarm_surface(undulate(krill, WIDEST_MOUTH_SECONDS), KRILL_SIZE)
    surface_to_object("swarm", replace(surface, vertices=place(surface.vertices, whale.placement)), krill_material(CLEAR_WATER))


def mouth_agape(samples):
    stage = bright_stage(samples, lens=36)
    whale = LungingWhale(Placement(LENGTH, (-6.4, 0, 0.9)))
    whale.pose(WIDEST_MOUTH_SECONDS)
    add_tidy_swarm(whale)
    add_sun((-62, 0, 25), 3.5, (0.70, 0.93, 1.0))
    stage.advance(WIDEST_MOUTH_SECONDS, still_camera((-12.2, -6.9, -1.9), (-4.35, 0, -1.2)))


PLATES = {"whale-alone": whale_alone, "mouth-agape": mouth_agape, "whale-on-crane": whale_on_crane}
