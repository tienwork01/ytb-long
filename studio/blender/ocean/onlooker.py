import math
from dataclasses import dataclass

import bpy
import numpy as np

from ocean.scene import link_object

SHOULDER, HIP = 0.098, 0.048
RINGS, SEGMENTS = 9, 14
ARMS = {
    "down": ((-0.015, 0.125, 0.635), (0.035, 0.125, 0.485)),
    "pocket": ((-0.065, 0.150, 0.640), (0.035, 0.105, 0.520)),
    "hip": ((-0.045, 0.205, 0.665), (0.030, 0.105, 0.560)),
    "pointing": ((0.135, 0.115, 0.775), (0.275, 0.095, 0.815)),
    "shading": ((0.120, 0.150, 0.790), (0.095, 0.050, 0.925)),
    "folded": ((0.035, 0.140, 0.660), (0.115, -0.030, 0.690)),
}


@dataclass(frozen=True)
class Onlooker:
    position: tuple
    height: float
    heading: float
    arms: tuple
    stride: float
    coat: str
    hat: str
    skirt: bool = False


def ellipsoids(centres, radii):
    polar, around = np.meshgrid(np.linspace(0.02, np.pi - 0.02, RINGS), np.linspace(0, 2 * np.pi, SEGMENTS, endpoint=False), indexing="ij")
    ball = np.stack([np.sin(polar) * np.cos(around), np.sin(polar) * np.sin(around), np.cos(polar)], axis=-1).reshape(-1, 3)
    vertices = (centres[:, None] + ball[None] * radii[:, None]).reshape(-1, 3)
    faces = [[ring * SEGMENTS + side, (ring + 1) * SEGMENTS + side, (ring + 1) * SEGMENTS + (side + 1) % SEGMENTS, ring * SEGMENTS + (side + 1) % SEGMENTS] for ring in range(RINGS - 1) for side in range(SEGMENTS)]
    faces += [list(range(SEGMENTS)), [(RINGS - 1) * SEGMENTS + side for side in reversed(range(SEGMENTS))]]
    return vertices, [[corner + number * len(ball) for corner in face] for number in range(len(centres)) for face in faces]


def swept(joints, steps=14):
    joints = np.array([(*centre, *(radius if isinstance(radius, tuple) else (radius,) * 3)) for centre, radius in joints])
    along = np.linspace(0, len(joints) - 1, steps * (len(joints) - 1) + 1)
    return np.stack([np.interp(along, np.arange(len(joints)), column) for column in joints.T], axis=-1)


def add_soft_shape(parent, sweeps, material, voxel=0.004):
    balls = np.concatenate(sweeps)
    vertices, faces = ellipsoids(balls[:, :3], balls[:, 3:])
    mesh = bpy.data.meshes.new("onlooker_part")
    mesh.from_pydata(vertices.tolist(), [], faces)
    mesh.materials.append(material)
    shape = link_object("onlooker_part", mesh)
    remesh = shape.modifiers.new("fuse", "REMESH")
    remesh.mode, remesh.voxel_size, remesh.use_smooth_shade = "VOXEL", voxel, True
    smooth = shape.modifiers.new("soften", "SMOOTH")
    smooth.factor, smooth.iterations = 0.5, 4
    shape.parent = parent


def leg_sweeps(stride):
    legs, shoes = [], []
    for side, step in ((-1, stride), (1, -stride)):
        legs.append(swept([((0, side * HIP, 0.50), 0.062), ((step * 0.55 + 0.012, side * 0.052, 0.275), 0.043), ((step, side * 0.055, 0.045), 0.032)]))
        shoes.append(swept([((step - 0.012, side * 0.056, 0.022), 0.024), ((step + 0.062, side * 0.066, 0.016), 0.019)]))
    return legs, shoes


def arm_sweeps(arms):
    sleeves, hands = [], []
    for side, arm in zip((-1, 1), arms):
        elbow, wrist = (np.array(joint) * (1, side, 1) for joint in ARMS[arm])
        sleeves.append(swept([((0, side * SHOULDER, 0.800), 0.040), (elbow, 0.032), (wrist, 0.025)]))
        reach = (wrist - elbow) / np.linalg.norm(wrist - elbow)
        hands.append(swept([(wrist + reach * 0.015, 0.018), (wrist + reach * 0.055, 0.013)]))
    return sleeves, hands


def add_onlooker(person, dyed):
    """Stands a clothed person facing their heading, in degrees from +X."""
    root = link_object("onlooker", None)
    root.location, root.scale, root.rotation_euler = person.position, (person.height,) * 3, (0, 0, math.radians(person.heading))
    legs, shoes = leg_sweeps(person.stride)
    sleeves, hands = arm_sweeps(person.arms)
    torso = swept([((0, 0, 0.795), (0.050, 0.092, 0.036)), ((0.008, 0, 0.72), (0.064, 0.098, 0.05)), ((0.004, 0, 0.60), (0.056, 0.080, 0.05)), ((0, 0, 0.47), (0.066, 0.092, 0.03))])
    head = swept([((0.004, 0, 0.850), 0.030), ((0.012, 0, 0.900), (0.045, 0.038, 0.045)), ((0.010, 0, 0.935), (0.052, 0.043, 0.045))])
    nose = swept([((0.058, 0, 0.918), 0.009), ((0.066, 0, 0.908), 0.008)])
    crown = swept([((0.004, 0, 0.962), (0.058, 0.050, 0.014)), ((0.002, 0, 0.998), (0.048, 0.040, 0.016))])
    brim = swept([((0.008, 0, 0.960), (0.098, 0.084, 0.007)), ((0.008, 0, 0.962), (0.098, 0.084, 0.007))])
    if person.skirt:
        legs.append(swept([((0, 0, 0.50), (0.070, 0.090, 0.04)), ((0, 0, 0.21), (0.092, 0.108, 0.03))]))
    add_soft_shape(root, [torso, *sleeves], dyed[person.coat], voxel=0.006)
    add_soft_shape(root, legs, dyed[person.coat if person.skirt else "charcoal"], voxel=0.006)
    add_soft_shape(root, shoes, dyed["charcoal"])
    add_soft_shape(root, [head, nose, *hands], dyed["skin"])
    add_soft_shape(root, [crown, brim], dyed[person.hat])
