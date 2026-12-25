import math

import bpy
import numpy as np
from mathutils import Vector

from ocean.harbor import add_beam, add_harbor_water, add_lattice_jib, plain_material, sunset_world
from ocean.onlooker import Onlooker, add_onlooker
from ocean.scene import Placement, link_object
from shots.gulp import LENGTH, LungingWhale, undulate
from shots.stage import CameraKey, Stage, add_sun

METRES_PER_UNIT = 32 / LENGTH
PERSON_HEIGHT = 1.75 / METRES_PER_UNIT
LIFT, ROLL, YAW = math.radians(-25), math.radians(44), math.radians(-12)
NOSE = (-7.3, 0.0, -4.45)
TAIL_STOCK = 0.85
CLOTH = {"charcoal": (0.030, 0.030, 0.036, 1), "brown": (0.075, 0.042, 0.024, 1), "navy": (0.022, 0.032, 0.065, 1), "linen": (0.42, 0.34, 0.23, 1), "skin": (0.40, 0.21, 0.13, 1)}
ONLOOKERS = (
    Onlooker((-3.5, 3.75, 0.75), PERSON_HEIGHT * 0.97, -22, ("folded", "folded"), 0.02, "brown", "linen"),
    Onlooker((-2.85, 3.95, 0.75), PERSON_HEIGHT * 0.92, -38, ("down", "shading"), 0.03, "linen", "brown", skirt=True),
    Onlooker((-1.15, 3.75, 0.75), PERSON_HEIGHT * 1.02, -12, ("hip", "pocket"), 0.05, "charcoal", "charcoal"),
    Onlooker((-0.2, 3.95, 0.75), PERSON_HEIGHT, -8, ("pointing", "down"), 0.08, "navy", "linen"),
)


def hang_whale():
    whale = LungingWhale(Placement(LENGTH, (0, 0, 0)), haze=0.0)
    whale.pose(0.0)
    pivot = link_object("pivot", None)
    pivot.location, pivot.rotation_euler = NOSE, (ROLL, LIFT, YAW)
    for part in (*whale.parts.values(), whale.pouch, *whale.eyes):
        part.parent = pivot
    rest = whale.rests["body"]
    ring = undulate(rest[np.abs(rest[:, 0] - TAIL_STOCK) < 0.006], 0.0) * LENGTH
    stock = ring.mean(axis=0)
    girth = np.abs(ring - stock)[:, 1:].max()
    bpy.context.view_layer.update()
    return pivot, stock, girth


def rig_crane(pivot, stock, girth):
    rope = plain_material("rope", (0.23, 0.16, 0.085, 1), 0.95)
    steel = plain_material("steel", (0.030, 0.028, 0.030, 1), 0.5)
    for offset in (-0.20, -0.10, 0.0, 0.10, 0.20):
        bpy.ops.mesh.primitive_torus_add(location=(stock[0] + offset, stock[1], stock[2]), rotation=(0, math.pi / 2, 0), major_radius=girth + 0.01, minor_radius=0.045)
        bpy.context.object.data.materials.append(rope)
        bpy.context.object.parent = pivot
    held = pivot.matrix_world @ Vector(stock)
    tip = held + Vector((0, 0, 3.75))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.30, depth=0.22, location=tip, rotation=(math.pi / 2, 0, 0))
    bpy.context.object.data.materials.append(steel)
    for side in (-0.24, 0.24):
        add_beam(held + Vector((side / 3, -0.1, 0.38)), tip + Vector((side, 0, 0)), 0.035, rope)
    head = tip + Vector((0.9, 0.35, -0.2))
    for lift, sideways in ((0.5, 0.45), (0.5, -0.45), (-0.5, 0.45), (-0.5, -0.45)):
        add_beam(tip, head + Vector((0.25 * lift, sideways, lift)), 0.07, steel)
    add_lattice_jib((20.0, 7.0, 1.0), head, steel)


def build_pier():
    timber = plain_material("timber", (0.045, 0.030, 0.022, 1))
    bpy.ops.mesh.primitive_cube_add(location=(7.0, 5.2, 0.62), scale=(13.0, 1.8, 0.13))
    bpy.context.object.data.materials.append(timber)
    for x in np.arange(-5.6, 20, 1.6):
        add_beam((x, 3.6, -1), (x, 3.6, 0.7), 0.14, timber)


def gather_onlookers():
    dyed = {name: plain_material(name, colour, 0.85) for name, colour in CLOTH.items()}
    for person in ONLOOKERS:
        add_onlooker(person, dyed)


def whale_on_crane(samples):
    stage = Stage(samples, lens=33, snow=False, dry=True)
    stage.scene.world = sunset_world()
    stage.scene.eevee.use_raytracing = True
    add_sun((68, 0, -30), 2.6, (0.74, 0.87, 1.0))
    add_sun((-80, 0, 25), 1.5, (1.0, 0.55, 0.25))
    add_harbor_water(foam_centre=(1.6, -1.9), foam_reach=(3.0, 1.5))
    rig_crane(*hang_whale())
    build_pier()
    gather_onlookers()
    stage.advance(0, [CameraKey(0, (2.6, -13.2, 1.5), (2.6, 0, 2.2))])
