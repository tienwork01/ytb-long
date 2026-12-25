import math
from dataclasses import fields

import bpy
import numpy as np

from creature.sperm_whale.body import JAW_HINGE, JAW_TIP
from creature.sperm_whale.head_section import (
    BODY_SHOWN,
    NOWHERE,
    SECTION_END,
    CutWall,
    SkinShell,
    build_head_face,
    build_jaw_face,
    head_tissue,
    jaw_ring,
    jaw_tissue,
    trunk_ring,
    with_partitions,
)
from creature.surface import smoothstep
from ocean.scene import link_object, move_vertices
from ocean.sperm_skin import sperm_skin_material
from ocean.tissue import LOAD, Fade, backdrop_material, fading_skin_material, plate_material, set_value, tissue_material
from shots.camera_path import CameraKey
from shots.stage import Panel, Stage, add_area

SIZE = 10.0  # Blender units to one body length
MIDDLE = (0.185, 0.0, 0.006)
WARM, COOL, NEUTRAL = (1.0, 0.90, 0.78), (0.70, 0.84, 1.0), (1.0, 0.97, 0.93)
UNCUT, SLANT = -0.030, 0.34
JAW_LEFT_BEHIND = 0.285  # past this place the jaw lies inside the head and shows no cut of its own
JAW_LEADS = 0.026  # the jaw is cut this much further back, or its skin would stand in front of the cut through the head
CUT_BEGINS, CUT_ENDS = 0.5, 2.6
GLOW = (0.030, 0.038, 0.050, 1)
BACKDROP_AWAY, BACKDROP_SIZE = 7.0, (1.05, 1.0, 0.62)
EDGE_LIGHTS = (  # from behind, above and below: they draw the outline of the dark head and jaw
    Panel((-1.5, 4.6, 5.2), 1100.0, 3.4, NEUTRAL),
    Panel((-3.2, 3.6, -5.0), 900.0, 3.4, COOL),
)

HEAD_ENDS, FADE_BEGINS, FADE_ENDS = 0.386, 0.336, 0.381  # the neck sinks into the dark behind the skull
THICKER = 0.0008  # the sheets across the junk are drawn heavier here than in the large view, to be seen at half its size
GAP = 0.458  # from one head to the other in body lengths
PLATE_FOOT, PLATE_HEAD, PLATE_DEPTH, PLATE_THICKNESS = -0.038, 0.073, 0.075, 0.013
PLATE_TOUCHES = 0.0022  # it covers the dark line of the cut skin, which would look like a gap between plate and head
PLATE_LEAN = 0.12  # the front of the head falls back towards the chin, and the plate lies along it
PLATE_MIDDLE = 0.5 * (PLATE_FOOT + PLATE_HEAD)
PLATE_AWAY, PLATE_PRESSED = -0.016, 0.0125  # it starts nearer to its own head than to the end of the other one
PUSH_BEGINS, PUSH_ENDS = 0.8, 3.4
GIVE = 0.080  # how far behind the plate the tissue still moves, in body lengths
BULGE = 0.04  # how much taller the pressed front becomes
STRESS_WITH, STRESS_WITHOUT = 0.28, 1.0
FAR_LENS, FAR_AWAY, FROM_THE_FRONT = 200, 52.5, math.radians(12)
NEARER, LOWER, AIM_LOWER = 0.40, 0.04, 0.024  # each second, up to the last frame: the picture must still move when the push is over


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

    def __init__(self, ring, starts, ends, tissue_at, skin, tissue):
        self.shell = SkinShell(ring, starts, ends, far_side=False)
        self.wall, self.cut = CutWall(self.shell, tissue_at), None
        inside, parts = self.wall.cut_at(UNCUT, SLANT)
        self.outside = skin_part("near_skin", self.shell, self.shell.points(UNCUT, SLANT), skin)
        self.inside = Part("cut_wall", inside, self.wall.faces, tissue, **depths(parts))

    def cut_at(self, cut):
        if cut == self.cut:
            return
        self.cut = cut
        outside, (inside, parts) = self.shell.points(cut, SLANT), self.wall.cut_at(cut, SLANT)
        shade, dark = self.shell.marks(outside)
        self.outside.mark(outside, shade=shade, dark=dark)
        self.inside.mark(inside, **depths(parts))
        self.outside.move(outside)
        self.inside.move(inside)


def far_side(ring, starts, ends, skin, along=0.0):
    shell = SkinShell(ring, starts, ends, far_side=True)
    points = shell.points(starts, 0.0)
    return skin_part("far_skin", shell, points, skin, along), points


class EdgeLights:
    """Rim lights that fall on some of the skin and leave the cut to its own light."""

    def __init__(self, skins):
        lit = bpy.data.collections.new("edge_lit")
        for part in skins:
            lit.objects.link(part.object)
        self.lamps = [add_area(panel, (0.0, 0.0, 0.0)) for panel in EDGE_LIGHTS]
        for lamp in self.lamps:
            lamp.light_linking.receiver_collection = lit

    def dim(self, share):
        for lamp, panel in zip(self.lamps, EDGE_LIGHTS):
            lamp.data.energy = panel.strength * share


def studio(samples, reach, lens=85, lamps_away=1.0):
    """A dark room, a broad key light from the upper left and a rim light behind the animal.

    Lamps moved further away look as large and as bright from the middle, but light the whole stage more evenly.
    """
    stage = Stage(samples, lens=lens, snow=False, dry=True)
    stage.scene.view_settings.look = "AgX - Medium High Contrast"
    wall = bpy.data.meshes.new("backdrop")
    wall.from_pydata([(-3, 0, -3), (3, 0, -3), (3, 0, 3), (-3, 0, 3)], [], [(0, 1, 2, 3)])
    wall.materials.append(backdrop_material(GLOW))
    placed = link_object("backdrop", wall)
    placed.location, placed.scale = (0.0, BACKDROP_AWAY, 0.0), [reach * size for size in BACKDROP_SIZE]
    for panel in (
        Panel((-0.95 * reach, -1.30 * reach, 1.15 * reach), 45.0 * reach**2, 0.75 * reach, WARM),
        Panel((1.10 * reach, -1.50 * reach, 0.10 * reach), 10.0 * reach**2, 1.10 * reach, COOL),
        Panel((-0.40 * reach, 0.75 * reach, 1.00 * reach), 40.0 * reach**2, 0.60 * reach, NEUTRAL),
    ):
        place = tuple(lamps_away * step for step in panel.location)
        add_area(Panel(place, panel.strength * lamps_away**2, panel.size * lamps_away, panel.colour), (0.0, 0.0, 0.0))
    return stage


def sperm_head_section(samples):
    """The near side of the head is cut away from nose to neck; the parts inside then hold still for their labels."""
    stage = studio(samples, 5.4)
    skin, tissue = sperm_skin_material(), tissue_material()
    face, jaw = build_head_face(), build_jaw_face()
    for name, cut in (("head_face", face), ("jaw_face", jaw)):
        Part(name, cut.points, cut.faces, tissue, **depths(cut.tissue))
    far_skins = [far_side(ring, starts, ends, skin)[0] for ring, starts, ends in ((trunk_ring, 0.0, BODY_SHOWN), (jaw_ring, JAW_TIP, JAW_HINGE))]
    jaw_side = LiftedSide(jaw_ring, JAW_TIP, JAW_HINGE, jaw_tissue, skin, tissue)
    head_side = LiftedSide(trunk_ring, 0.0, BODY_SHOWN, head_tissue, skin, tissue)
    EdgeLights([jaw_side.outside, head_side.outside])
    behind_the_cut = EdgeLights(far_skins)
    keys = [CameraKey(0.0, (-5.6, -12.6, 1.5), (0.10, 0.0, 0.0)), CameraKey(3.2, (-1.7, -13.4, 0.75), (0.10, 0.0, 0.0)), CameraKey(9.8, (-1.3, -13.0, 0.65), (0.10, 0.0, 0.0))]

    def update(seconds):
        opened = float(smoothstep(CUT_BEGINS, CUT_ENDS, seconds))
        cut = UNCUT + (SECTION_END - UNCUT) * opened
        behind_the_cut.dim(1 - opened)  # all that is left of the far skin is a thin line, and it would glitter
        head_side.cut_at(cut)
        jaw_side.cut_at(cut + JAW_LEADS)
        for part in (jaw_side.outside, jaw_side.inside):
            part.object.hide_render = cut + JAW_LEADS > JAW_LEFT_BEHIND
        stage.advance(seconds, keys)

    return update


class PressedHead:
    """A cut head whose front gives way where a flat plate leans on it."""

    def __init__(self, along, faces, skin, stress, fade):
        self.tissue = tissue_material(stress, fade)
        self.parts = []
        for name, cut, material in zip(("head_face", "jaw_face"), faces, (self.tissue, tissue_material())):
            self.parts.append((Part(name, cut.points, cut.faces, material, along, **depths(cut.tissue)), cut.points))
        self.parts.append(far_side(trunk_ring, 0.0, HEAD_ENDS, skin, along))
        self.parts.append(far_side(jaw_ring, JAW_TIP, JAW_HINGE, skin, along))
        self.plate, self.along = plate(), along
        front = self.parts[0][1]
        height = np.linspace(-0.040, 0.080, 60)
        ahead = [front[np.abs(front[:, 2] - level) < 0.0015, 0].min() for level in height]
        self.front = lambda level: np.interp(level, height, ahead)

    def press(self, plate_at):
        load = max(plate_at, 0.0) / PLATE_PRESSED
        for part, points in self.parts:
            x, side, height = points.reshape(-1, 3).T
            front, above = self.front(height), height - PLATE_MIDDLE
            pushed = np.maximum(plate_at - PLATE_LEAN * above - front, 0) * (1 - smoothstep(0.0, GIVE, x - front))
            swollen = BULGE * load * np.exp(-(((x - 0.034) / 0.026) ** 2))
            part.move(np.stack([x + pushed, side, height + swollen * above], axis=1))
        self.plate.location = shown((self.along + plate_at + PLATE_TOUCHES - 0.5 * PLATE_THICKNESS, 0.5 * PLATE_DEPTH, PLATE_MIDDLE))
        set_value(self.tissue, LOAD, load)


def plate():
    """A flat block, cut through its middle like the head it leans on."""
    bpy.ops.mesh.primitive_cube_add(size=1)
    block = bpy.context.object
    block.scale = [SIZE * size for size in (PLATE_THICKNESS, PLATE_DEPTH, PLATE_HEAD - PLATE_FOOT)]
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    block.rotation_euler[1] = -math.atan(PLATE_LEAN)
    rounding = block.modifiers.new("rounding", "BEVEL")
    rounding.width, rounding.segments = 0.005, 3
    block.data.materials.append(plate_material())
    return block


def from_the_front(distance, rise):
    return (-distance * math.sin(FROM_THE_FRONT), -distance * math.cos(FROM_THE_FRONT), rise)


def sperm_head_impact(samples):
    """The same cut head twice under the same push: with the junk's partitions on the left, without them on the right."""
    reach = 13.0
    stage = studio(samples, reach, FAR_LENS, lamps_away=4.0)
    fade = Fade(FADE_BEGINS, FADE_ENDS, GLOW, [reach * size for size in BACKDROP_SIZE], BACKDROP_AWAY * math.tan(FROM_THE_FRONT))
    skin = fading_skin_material(fade)
    face, jaw = build_head_face(HEAD_ENDS), build_jaw_face()
    divided, whole = (with_partitions(face, sheets) for sheets in (face.tissue.partition + THICKER, np.full(len(face.points), NOWHERE)))
    heads = [PressedHead(-0.5 * GAP, (divided, jaw), skin, STRESS_WITH, fade), PressedHead(0.5 * GAP, (whole, jaw), skin, STRESS_WITHOUT, fade)]

    def update(seconds):
        plate_at = PLATE_AWAY + (PLATE_PRESSED - PLATE_AWAY) * float(smoothstep(PUSH_BEGINS, PUSH_ENDS, seconds))
        for head in heads:
            head.press(plate_at)
        place, aim = from_the_front(FAR_AWAY - NEARER * seconds, 1.6 - LOWER * seconds), (-0.18, 0.0, 0.12 - AIM_LOWER * seconds)
        stage.advance(seconds, [CameraKey(seconds, place, aim)])

    return update
