import numpy as np

from creature.blue_whale.body import EYE_POSITION, build_baleen, build_body, build_fins, scull
from creature.blue_whale.krill import Swarm, girth_at, swarm_surface
from creature.blue_whale.throat_pouch import Gulp, build_pouch, pose_pouch
from creature.surface import smoothstep
from creature.swim import undulate_body
from creature.swimmer import add_eye
from look import chosen_look
from ocean.materials import eye_material
from ocean.scene import Placement, move_vertices, place, surface_to_object
from ocean.whale_skin import baleen_material, krill_material, whale_skin_material
from shots.bodies import light_water
from shots.rehearsal import between_frames
from shots.stage import CLEAR_WATER, SNOW_BOUNDS, CameraKey, Stage, add_sun

FPS = 30
SHOT_FRAMES = 180
LENGTH = 16.0
KRILL_SIZE = 0.0012
NEAREST_FLAKE_Y = -7.0
TAIL_BEATS = 0.30
STROKE = 0.55


def gulp_at(seconds):
    gape = smoothstep(1.1, 2.1, seconds) - smoothstep(2.7, 3.9, seconds)
    return Gulp(float(gape), float(smoothstep(1.5, 3.3, seconds)))


def body_lengths_per_second(seconds):
    return float(0.105 + 0.030 * smoothstep(0.0, 1.2, seconds) - 0.095 * smoothstep(1.7, 3.6, seconds))


def add_lining(target, lining):
    target.data.attributes.new("lining", "FLOAT", "POINT").data.foreach_set("value", lining.astype(np.float32))


def undulate(vertices, seconds):
    swum = undulate_body(vertices[:, (0, 2, 1)], seconds * TAIL_BEATS)[:, (0, 2, 1)]
    return vertices + (swum - vertices) * STROKE


def rehearse_swarm(body_rest):
    swarm = Swarm(centre=(-0.15, 0, -0.105), spread=(0.14, 0.055, 0.095))
    travelled, streams, scenes = 0.0, [], []
    for frame in range(SHOT_FRAMES):
        seconds = frame / FPS
        gulp = gulp_at(seconds)
        stream = body_lengths_per_second(seconds) / FPS
        travelled += stream
        streams.append(travelled)
        scenes.append(swarm.step(seconds, stream, gulp, girth_at(body_rest, gulp)))
    return streams, scenes


class LungingWhale:
    def __init__(self, placement, haze=CLEAR_WATER):
        self.placement = placement
        skin = whale_skin_material(haze)
        body, body_lining = build_body()
        pouch, pouch_lining = build_pouch()
        fins, baleen = build_fins(), build_baleen()
        self.rests = {"body": body.vertices, "fins": fins.vertices, "baleen": baleen.vertices}
        self.parts = {"body": surface_to_object("body", body, skin), "fins": surface_to_object("fins", fins, skin), "baleen": surface_to_object("baleen", baleen, baleen_material(haze))}
        self.pouch = surface_to_object("pouch", pouch, skin)
        add_lining(self.parts["body"], body_lining)
        add_lining(self.pouch, pouch_lining)
        self.eyes = [add_eye(eye_material(haze), 0.0034 * placement.length) for _ in range(2)]

    def pose(self, seconds, gulp=None):
        rests = {**self.rests, "fins": scull(self.rests["fins"], seconds)} if chosen_look().natural else self.rests
        for name, rest in rests.items():
            move_vertices(self.parts[name], place(undulate(rest, seconds), self.placement))
        vertices, dark = pose_pouch(gulp or gulp_at(seconds))
        move_vertices(self.pouch, place(undulate(vertices, seconds), self.placement))
        self.pouch.data.attributes["dark"].data.foreach_set("value", dark.astype(np.float32))
        for eye, side in zip(self.eyes, (-1, 1)):
            eye.location = place(undulate((EYE_POSITION * (1, side, 1))[None], seconds), self.placement)[0]


def stream_snow(stage, distance):
    low, high = SNOW_BOUNDS[0][0], SNOW_BOUNDS[1][0]
    for flake in stage.flakes:
        flake.location.x = low + (flake.location.x + distance - low) % (high - low)


def light_whale(stage):
    light_water()
    add_sun((62, 0, -28), 2.2, (0.60, 0.85, 0.95))
    for flake in stage.flakes:
        flake.hide_render = flake.location.y < NEAREST_FLAKE_Y


def add_swarm(whale):
    streams, scenes = rehearse_swarm(whale.rests["body"])
    surface, offsets = swarm_surface(scenes[0], KRILL_SIZE)
    swarm = surface_to_object("swarm", surface, krill_material(CLEAR_WATER))

    def pose(seconds):
        krill = undulate(between_frames(scenes, seconds * FPS), seconds)[:, None] + offsets
        move_vertices(swarm, place(krill.reshape(-1, 3), whale.placement))
        return between_frames(streams, seconds * FPS) * whale.placement.length

    return pose


def the_gulp(samples):
    stage = Stage(samples, lens=36, current=0.0)
    light_whale(stage)
    whale = LungingWhale(Placement(LENGTH, (-6.4, 0, 0.9)))
    pose_swarm = add_swarm(whale)
    keys = [CameraKey(0, (-3.0, -20.5, 1.2), (0.4, 0, 0.2)), CameraKey(2.3, (-9.0, -13.5, -0.2), (-2.4, 0, -0.5)), CameraKey(5.2, (-6.0, -16.5, 0.4), (-0.9, 0, -0.3))]

    def update(seconds):
        whale.pose(seconds)
        stage.advance(seconds, keys)
        stream_snow(stage, pose_swarm(seconds))

    return update
