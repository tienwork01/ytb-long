from dataclasses import dataclass

import numpy as np

from creature.sperm_whale.body import build_sperm_whale, eye_position
from creature.surface import smoothstep
from creature.swimmer import add_eye
from ocean.materials import eye_material
from ocean.scene import move_vertices, surface_to_object

EYE_RADIUS = 0.0030
TAIL_BEATS, TAIL_SWING = 0.16, 0.003


@dataclass(frozen=True)
class Rest:
    """How the animal lies in the water, in body lengths and radians."""

    tail_lift: float = 0.0
    tail_turn: float = 0.0
    roll: float = 0.0


def bent_tail(vertices, rest, phase, tail_rise):
    x, y, z = vertices.T
    share = smoothstep(0.66, 1.0, x)
    beat = TAIL_SWING * share * np.sin(2 * np.pi * phase - 2.2 * (x - 0.66))
    turn = rest.roll + rest.tail_turn * share
    height = y * np.sin(turn) + z * np.cos(turn) + (rest.tail_lift + tail_rise) * share + beat
    return np.stack([x, y * np.cos(turn) - z * np.sin(turn), height], axis=1)


class SpermWhale:
    def __init__(self, name, length, skin, rest=Rest()):
        surface, pale = build_sperm_whale()
        self.length, self.rest, self.shape = length, rest, surface.vertices
        self.body = surface_to_object(name, surface, skin)
        self.body.data.attributes.new("pale", "FLOAT", "POINT").data.foreach_set("value", pale.astype(np.float32))
        self.eyes = [add_eye(eye_material(0.0), EYE_RADIUS * length) for _ in range(2)]

    def parts(self):
        return [self.body, *self.eyes]

    def points(self, vertices, seconds, origin, pitch=0.0, tail_rise=0.0):
        bent = bent_tail(vertices, self.rest, seconds * TAIL_BEATS, tail_rise)
        bent[:, 2] += (bent[:, 0] - 0.5) * pitch
        return bent * self.length + np.asarray(origin)

    def pose(self, seconds, origin, pitch=0.0, tail_rise=0.0):
        """Puts the nose at the origin, head towards -X, and returns every vertex in the world.

        tail_rise lifts the tail, in body lengths, on top of its resting pose.
        """
        placed = self.points(self.shape, seconds, origin, pitch, tail_rise)
        move_vertices(self.body, placed)
        for eye, side in zip(self.eyes, (-1, 1)):
            eye.location = self.points(eye_position(side)[None], seconds, origin, pitch, tail_rise)[0]
        return placed
