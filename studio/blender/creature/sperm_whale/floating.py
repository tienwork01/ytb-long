from dataclasses import dataclass

import numpy as np

from creature.sperm_whale.body import build_drawn_whale, build_sperm_whale, eye_position
from creature.surface import smoothstep
from creature.swimmer import add_eye
from ocean.materials import eye_material
from ocean.scene import move_vertices, surface_to_object

EYE_RADIUS = 0.0030
TAIL_BEATS, TAIL_SWING = 0.16, 0.003
DIVE_BEGINS = 0.86


@dataclass(frozen=True)
class Rest:
    """How the animal lies in the water, in body lengths and radians."""

    tail_lift: float = 0.0
    tail_dive: float = 0.0  # bends the end of the tail stock down, taking the flukes under
    tail_turn: float = 0.0  # turns the flukes about the spine, near side down
    roll: float = 0.0


def lifted(x):
    """How far each part of the body follows the tail: not at all at the hump, wholly at the flukes."""
    return smoothstep(0.66, 1.0, x)


def tail_height(x, rest):
    """How far the resting pose raises or sinks each part of the body."""
    return rest.tail_lift * lifted(x) - rest.tail_dive * smoothstep(DIVE_BEGINS, 1.0, x)


def bent_tail(vertices, rest, phase, tail_rise):
    x, y, z = vertices.T
    share = lifted(x)
    beat = TAIL_SWING * share * np.sin(2 * np.pi * phase - 2.2 * (x - 0.66))
    turn = rest.roll + rest.tail_turn * share
    height = y * np.sin(turn) + z * np.cos(turn) + tail_height(x, rest) + tail_rise * share + beat
    return np.stack([x, y * np.cos(turn) - z * np.sin(turn), height], axis=1)


class FloatingBody:
    def __init__(self, name, surface, length, skin, rest):
        self.length, self.rest, self.shape = length, rest, surface.vertices
        self.body = surface_to_object(name, surface, skin)

    def points(self, vertices, seconds, origin, pitch=0.0, tail_rise=0.0):
        """Where points of the resting shape are in the world, the nose at the origin and the head towards -X.

        tail_rise lifts the tail, in body lengths, on top of its resting pose.
        """
        bent = bent_tail(vertices, self.rest, seconds * TAIL_BEATS, tail_rise)
        bent[:, 2] += (bent[:, 0] - 0.5) * pitch
        return bent * self.length + np.asarray(origin)


class SpermWhale(FloatingBody):
    def __init__(self, name, length, skin, rest=Rest()):
        surface, pale = build_sperm_whale()
        super().__init__(name, surface, length, skin, rest)
        self.body.data.attributes.new("pale", "FLOAT", "POINT").data.foreach_set("value", pale.astype(np.float32))
        self.body.data.attributes.new("lapped", "FLOAT", "POINT")
        self.eyes = [add_eye(eye_material(0.0), EYE_RADIUS * length) for _ in range(2)]

    def pose(self, seconds, origin, pitch=0.0, tail_rise=0.0):
        """Moves the animal and returns every vertex in the world."""
        placed = self.points(self.shape, seconds, origin, pitch, tail_rise)
        move_vertices(self.body, placed)
        for eye, side in zip(self.eyes, (-1, 1)):
            eye.location = self.points(eye_position(side)[None], seconds, origin, pitch, tail_rise)[0]
        return placed

    def wet(self, lapped):
        """Sets how near the water each vertex is: 1 at the waterline and below, 0 a metre above."""
        self.body.data.attributes["lapped"].data.foreach_set("value", lapped.astype(np.float32))
        self.body.data.update()


class DrawnWhale(FloatingBody):
    """An animal nobody measured, laid over the picture like a drawing: the swell never covers it.

    It is shrunk towards the eye, which leaves its place in the picture alone but brings it in front of the water.
    """

    def __init__(self, name, length, skin, rest, waterline, eye, nearness):
        super().__init__(name, build_drawn_whale(waterline), length, skin, rest)
        self.eye, self.nearness = np.asarray(eye), nearness
        self.body.visible_shadow = False

    def pose(self, seconds, origin, pitch=0.0, tail_rise=0.0):
        placed = self.eye + (self.points(self.shape, seconds, origin, pitch, tail_rise) - self.eye) * self.nearness
        move_vertices(self.body, placed)
        return placed
