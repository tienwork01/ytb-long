from dataclasses import dataclass

import bpy
import numpy as np

from ocean.scene import Placement, move_vertices, place, surface_to_object
from creature.shark import build_shark, eye_position
from creature.swim import swim

EYE_RADIUS = 0.0038


@dataclass
class Swimmer:
    body: bpy.types.Object
    eyes: list
    rest: np.ndarray
    rest_eyes: list
    placement: Placement

    def pose(self, seconds, beats_per_second):
        phase = seconds * beats_per_second + self.placement.phase_offset
        move_vertices(self.body, place(swim(self.rest, phase), self.placement))
        for eye, rest in zip(self.eyes, self.rest_eyes):
            eye.location = place(swim(rest[None], phase), self.placement)[0]


def add_eye(material, radius):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=radius, segments=24, ring_count=16)
    eye = bpy.context.object
    eye.data.materials.append(material)
    return eye


def add_swimmer(name, fineness, placement, materials):
    surface = build_shark(fineness)
    body = surface_to_object(name, surface, materials["skin"])
    body.visible_shadow = False
    eyes = [add_eye(materials["eye"], EYE_RADIUS * placement.length) for _ in range(2)]
    rest_eyes = [eye_position(fineness, side) for side in (-1, 1)]
    return Swimmer(body, eyes, surface.vertices, rest_eyes, placement)
