import math
from dataclasses import fields

import bpy
import numpy as np

from creature.sperm_whale.body import JAW_HINGE, JAW_TIP
from creature.sperm_whale.head_section import BODY_SHOWN, SECTION_END, CutWall, SkinShell, build_head_face, build_jaw_face, jaw_ring, trunk_ring, without_partitions
from creature.surface import smoothstep
from ocean.scene import link_object, move_vertices
from ocean.sperm_skin import sperm_skin_material
from ocean.tissue import NECK_FADES, backdrop_material, plate_material, set_value, tissue_material
from shots.camera_path import CameraKey
from shots.stage import Panel, Stage, add_area

SIZE = 10.0  # Blender units to one body length
MIDDLE = (0.185, 0.0, 0.006)
WARM, COOL, NEUTRAL = (1.0, 0.90, 0.78), (0.70, 0.84, 1.0), (1.0, 0.97, 0.93)
UNCUT, SLANT = -0.030, 0.34
JAW_LEFT_BEHIND = 0.285  # past this place the jaw lies inside the head and shows no cut of its own
CUT_BEGINS, CUT_ENDS = 0.5, 2.6

GAP = 0.470  # from one head to the other in body lengths
PLATE_FOOT, PLATE_HEAD, PLATE_DEPTH, PLATE_THICKNESS = -0.036, 0.020, 0.052, 0.009
PLATE_LEAN = 0.15  # the front of the head falls back towards the chin, and the plate lies along it
PLATE_MIDDLE = 0.5 * (PLATE_FOOT + PLATE_HEAD)
PLATE_AWAY, PLATE_PRESSED = -0.036, 0.0150
PUSH_BEGINS, PUSH_ENDS = 0.8, 3.4
STRESS_BEGINS, STRESS_COMPLETE = 2.7, 4.6
GIVE = 0.050  # how far behind the plate the tissue still moves, in body lengths
STRESS_WITH, STRESS_WITHOUT = 0.36, 1.0


def shown(points):
    return (np.asarray(points) - MIDDLE) * SIZE


class Part:
    """One surface of the model, given in body lengths and placed on the stage."""

    def __init__(self, name, points, faces, material, along=0.0, **marks):
        self.along = np.array([along, 0.0, 0.0])
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata(shown(points.reshape(-1, 3) + self.along).tolist(), [], faces.tolist())
        mesh.shade_smooth()
        mesh.attributes.new("rest", "FLOAT_VECTOR", "POINT")
        for mark in marks:
            mesh.attributes.new(mark, "FLOAT", "POINT")
        mesh.materials.append(material)
        self.object = link_object(name, mesh)
        self.mark(points, **marks)

    def mark(self, points, **marks):
        self.object.data.attributes["rest"].data.foreach_set("vector", points.astype(np.float32).ravel())
        for name, values in marks.items():
            self.object.data.attributes[name].data.foreach_set("value", values.astype(np.float32).ravel())

    def move(self, points):
        move_vertices(self.object, shown(points.reshape(-1, 3) + self.along))


def depths(tissue):
    return {field.name: getattr(tissue, field.name) for field in fields(tissue)}


def skin_part(name, shell, points, material, along=0.0):
    shade, dark = shell.marks(points)
    return Part(name, points, shell.faces, material, along, shade=shade, dark=dark)


class LiftedSide:
    """The near side of the head, cut away from the nose backward."""

    def __init__(self, ring, starts, ends, skin, tissue):
        self.shell = SkinShell(ring, starts, ends, far_side=False)
        self.wall = CutWall(self.shell)
        outside, inside = self.shell.points(UNCUT, SLANT), self.wall.points(UNCUT, SLANT)
        self.outside = skin_part("near_skin", self.shell, outside, skin)
        self.inside = Part("cut_wall", inside, self.wall.faces, tissue, **depths(self.wall.tissue(inside)))

    def cut_at(self, cut):
        outside, inside = self.shell.points(cut, SLANT), self.wall.points(cut, SLANT)
        shade, dark = self.shell.marks(outside)
        self.outside.mark(outside, shade=shade, dark=dark)
        self.inside.mark(inside, **depths(self.wall.tissue(inside)))
        self.outside.move(outside)
        self.inside.move(inside)


def far_side(ring, starts, ends, skin, along=0.0):
    shell = SkinShell(ring, starts, ends, far_side=True)
    points = shell.points(starts, 0.0)
    return skin_part("far_skin", shell, points, skin, along), points


def studio(samples, reach, glow):
    """A dark room, a broad key light from the upper left and a rim light behind the animal."""
    stage = Stage(samples, lens=85, snow=False, dry=True)
    stage.scene.view_settings.look = "AgX - Medium High Contrast"
    wall = bpy.data.meshes.new("backdrop")
    wall.from_pydata([(-3, 0, -3), (3, 0, -3), (3, 0, 3), (-3, 0, 3)], [], [(0, 1, 2, 3)])
    wall.materials.append(backdrop_material(glow))
    placed = link_object("backdrop", wall)
    placed.location, placed.scale = (0.0, 7.0, 0.0), (1.05 * reach, 1.0, 0.62 * reach)
    for panel in (
        Panel((-0.95 * reach, -1.30 * reach, 1.15 * reach), 45.0 * reach**2, 0.75 * reach, WARM),
        Panel((1.10 * reach, -1.50 * reach, 0.10 * reach), 10.0 * reach**2, 1.10 * reach, COOL),
        Panel((-0.40 * reach, 0.75 * reach, 1.00 * reach), 40.0 * reach**2, 0.60 * reach, NEUTRAL),
    ):
        add_area(panel, (0.0, 0.0, 0.0))
    return stage


def sperm_head_section(samples):
    """The near side of the head is cut away from nose to neck; the parts inside then hold still for their labels."""
    stage = studio(samples, 5.4, (0.030, 0.038, 0.050, 1))
    skin, tissue = sperm_skin_material(), tissue_material()
    face, jaw = build_head_face(), build_jaw_face()
    for name, cut in (("head_face", face), ("jaw_face", jaw)):
        Part(name, cut.points, cut.faces, tissue, **depths(cut.tissue))
    far_side(trunk_ring, 0.0, BODY_SHOWN, skin)
    far_side(jaw_ring, JAW_TIP, JAW_HINGE, skin)
    jaw_side = LiftedSide(jaw_ring, JAW_TIP, JAW_HINGE, skin, tissue)
    sides = [LiftedSide(trunk_ring, 0.0, BODY_SHOWN, skin, tissue), jaw_side]
    keys = [CameraKey(0.0, (-5.6, -12.6, 1.5), (0.10, 0.0, 0.0)), CameraKey(3.2, (-1.7, -13.4, 0.75), (0.10, 0.0, 0.0)), CameraKey(9.8, (-1.3, -13.0, 0.65), (0.10, 0.0, 0.0))]

    def update(seconds):
        cut = UNCUT + (SECTION_END - UNCUT) * float(smoothstep(CUT_BEGINS, CUT_ENDS, seconds))
        for side in sides:
            side.cut_at(cut)
        for part in (jaw_side.outside, jaw_side.inside):
            part.object.hide_render = cut > JAW_LEFT_BEHIND
        stage.advance(seconds, keys)

    return update


class PressedHead:
    """A cut head whose front gives way where a flat plate leans on the junk."""

    def __init__(self, along, faces, skin):
        self.tissue = tissue_material(quiet=True, stressed=True)
        self.parts = []
        for name, cut, material in zip(("head_face", "jaw_face"), faces, (self.tissue, tissue_material(quiet=True))):
            self.parts.append((Part(name, cut.points, cut.faces, material, along, **depths(cut.tissue)), cut.points))
        self.parts.append(far_side(trunk_ring, 0.0, NECK_FADES[0], skin, along))
        self.parts.append(far_side(jaw_ring, JAW_TIP, JAW_HINGE, skin, along))
        self.plate, self.along = plate(), along
        front = self.parts[0][1]
        height = np.linspace(-0.040, 0.080, 60)
        ahead = [front[np.abs(front[:, 2] - level) < 0.0015, 0].min() for level in height]
        self.front = lambda level: np.interp(level, height, ahead)

    def press(self, plate_at):
        for part, points in self.parts:
            x, _, height = points.reshape(-1, 3).T
            front = self.front(height)
            faced = smoothstep(PLATE_FOOT - 0.012, PLATE_FOOT + 0.004, height) * (1 - smoothstep(PLATE_HEAD - 0.002, PLATE_HEAD + 0.022, height))
            against = plate_at + PLATE_LEAN * (PLATE_MIDDLE - height)
            pushed = np.maximum(against - front, 0) * faced * np.exp(-np.maximum(x - front, 0) / GIVE)
            part.move(np.stack([x + pushed, *points.reshape(-1, 3).T[1:]], axis=1))
        self.plate.location = shown((self.along + plate_at - 0.5 * PLATE_THICKNESS, 0.5 * PLATE_DEPTH, PLATE_MIDDLE))


def plate():
    """A flat block, cut through its middle like the head it leans on."""
    bpy.ops.mesh.primitive_cube_add(size=1)
    block = bpy.context.object
    block.scale = [SIZE * size for size in (PLATE_THICKNESS, PLATE_DEPTH, PLATE_HEAD - PLATE_FOOT)]
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    block.rotation_euler[1] = -math.atan(PLATE_LEAN)
    rounding = block.modifiers.new("rounding", "BEVEL")
    rounding.width, rounding.segments = 0.014, 3
    block.data.materials.append(plate_material())
    return block


def sperm_head_impact(samples):
    """The same cut head twice under the same push: with the junk's partitions on the left, without them on the right."""
    stage = studio(samples, 9.6, (0.022, 0.027, 0.035, 1))
    skin = sperm_skin_material()
    face, jaw = build_head_face(), build_jaw_face()
    heads = [PressedHead(-0.5 * GAP, (face, jaw), skin), PressedHead(0.5 * GAP, (without_partitions(face), jaw), skin)]
    keys = [CameraKey(0.0, (-1.2, -23.6, 1.3), (-0.16, 0.0, 0.0)), CameraKey(9.0, (-0.6, -22.9, 1.0), (-0.16, 0.0, 0.0))]

    def update(seconds):
        plate_at = PLATE_AWAY + (PLATE_PRESSED - PLATE_AWAY) * float(smoothstep(PUSH_BEGINS, PUSH_ENDS, seconds))
        loaded = float(smoothstep(STRESS_BEGINS, STRESS_COMPLETE, seconds))
        for head, stress in zip(heads, (STRESS_WITH, STRESS_WITHOUT)):
            head.press(plate_at)
            set_value(head.tissue, "stress at the front", stress * loaded)
        stage.advance(seconds, keys)

    return update
