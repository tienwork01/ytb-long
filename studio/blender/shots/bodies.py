import math

import bpy
import numpy as np

from creature.shark import build_shark, eye_position
from creature.skeleton import build_cartilage, build_teeth
from creature.spine import build_spine
from creature.swim import swim
from creature.surface import smoothstep
from creature.swimmer import EYE_RADIUS, add_eye, add_swimmer
from look import chosen_look
from ocean.ghost import cartilage_material, enamel_material, fossil_material, ghost_material
from ocean.materials import eye_material, skin_material
from ocean.scene import Placement, move_vertices, place, surface_to_object
from shots.camera_path import around_whole_animal
from shots.cross_fade import CrossFade
from shots.stage import CLEAR_WATER, CameraKey, Stage, add_sun

STOUT, SLIM = 4.5, 6.08
LENGTH = 16.0
BEATS = 0.24


def light_water():
    add_sun((10, -14, 0), 5.0, (0.75, 0.95, 1.0))
    add_sun((75, 0, -20), 0.9, (0.45, 0.75, 0.9))


def see_through_anatomy(fineness):
    return {"ghost": build_shark(fineness, see_through=True), "teeth": build_teeth(fineness), "cartilage": build_cartilage(fineness)}


class XrayShark:
    def __init__(self, fineness, placement, opacity=0.40, with_spine=True):
        self.placement = placement
        surfaces = see_through_anatomy(fineness)
        if not with_spine:
            surfaces.pop("cartilage")
        self.rests = {name: surface.vertices for name, surface in surfaces.items()}
        materials = {"ghost": ghost_material(opacity), "teeth": enamel_material(), "cartilage": cartilage_material()}
        self.parts = {name: surface_to_object(name, surface, materials[name]) for name, surface in surfaces.items()}
        self.body = self.parts["ghost"]
        self.eyes = [add_eye(eye_material(CLEAR_WATER), EYE_RADIUS * placement.length) for _ in range(2)]
        self.eye_rests = [eye_position(fineness, side)[None] for side in (-1, 1)]
        self.body.visible_shadow = False
        self.spine_rest = build_spine()
        self.spine = surface_to_object("spine", self.spine_rest, fossil_material(0.35)) if with_spine else None

    def pose(self, seconds, rests=None):
        phase = seconds * BEATS + self.placement.phase_offset
        for name, rest in (rests or self.rests).items():
            move_vertices(self.parts[name], place(swim(rest, phase), self.placement))
        for eye, rest_position in zip(self.eyes, self.eye_rests):
            eye.location = place(swim(rest_position, phase), self.placement)[0]
        if self.spine:
            move_vertices(self.spine, place(swim(self.spine_rest.vertices, phase), self.placement))


def spine_reveal(samples):
    stage = Stage(samples, lens=45)
    light_water()
    add_sun((55, 0, -35), 2.4, (1.0, 0.82, 0.6))
    spine = surface_to_object("spine", build_spine(), fossil_material(0.10))
    rest = build_spine().vertices
    placement = Placement(LENGTH, (-8, 0, 0))
    keys = [CameraKey(0, (-6.9, -1.1, 0.35), (-6.0, 0, 0)), CameraKey(2.2, (-5.2, -1.9, 0.55), (-3.9, 0, 0)), CameraKey(8.6, (-1.6, -16.0, 1.4), (-0.9, 0, 0)), CameraKey(20, (-15.5, -8.5, 1.8), (-3.4, 0, 0))]

    def update(seconds):
        move_vertices(spine, place(swim(rest, 0.35 + 0.02 * seconds), placement))
        stage.advance(seconds, keys)

    return update


def xray_swim(samples):
    stage = Stage(samples, lens=40)
    light_water()
    shark = XrayShark(STOUT, Placement(LENGTH, (-7.4, 0, 0)))
    keys = [CameraKey(0, (-13.5, -13.0, 1.8), (-1.6, 0, 0)), CameraKey(13, (-3.0, -17.5, 0.8), (-1.6, 0, 0)), CameraKey(26, (8.5, -15.0, 2.4), (-1.6, 0, 0.2))]
    keys = around_whole_animal(keys, 2.0)

    def update(seconds):
        shark.pose(seconds)
        stage.advance(seconds, keys)

    return update


def xray_close(samples):
    stage = Stage(samples, lens=35)
    light_water()
    shark = XrayShark(STOUT, Placement(LENGTH, (-8, 0, 0)))
    keys = [CameraKey(0, (-11.5, -6.2, -0.6), (-6.0, 0, 0.2)), CameraKey(16, (4.0, -8.0, 0.6), (2.6, 0, 0))]

    def update(seconds):
        shark.pose(seconds)
        stage.advance(seconds, keys)

    return update


def body_fades(samples):
    stage = Stage(samples, lens=40)
    light_water()
    placement = Placement(LENGTH, (-7.6, 0, 0))
    skin = skin_material(CLEAR_WATER)
    swimmer = add_swimmer("skin", STOUT, placement, {"skin": skin, "eye": eye_material(CLEAR_WATER)})
    ghost = XrayShark(STOUT, placement)
    output = next(node for node in skin.node_tree.nodes if node.type == "OUTPUT_MATERIAL")
    covered = output.inputs["Surface"].links[0].from_socket
    clear = skin.node_tree.nodes.new("ShaderNodeBsdfTransparent")
    mixed = skin.node_tree.nodes.new("ShaderNodeMixShader")
    skin.node_tree.links.new(covered, mixed.inputs[1])
    skin.node_tree.links.new(clear.outputs[0], mixed.inputs[2])
    skin.node_tree.links.new(mixed.outputs[0], output.inputs["Surface"])
    keys = [CameraKey(0, (-11.5, -14.0, 0.6), (-1.6, 0, 0)), CameraKey(18, (2.0, -16.5, 1.4), (-1.6, 0, 0))]
    keys = around_whole_animal(keys, 1.7)
    cross_fade = CrossFade(skin, mixed.inputs[0], ghost.body.active_material) if chosen_look().natural else None

    def update(seconds):
        gone = float(smoothstep(4.0, 9.0, seconds))
        if cross_fade:
            cross_fade.show(gone)
        else:
            mixed.inputs[0].default_value = gone
            skin.surface_render_method = "BLENDED" if gone > 0 else "DITHERED"
        swimmer.pose(seconds, BEATS)
        ghost.pose(seconds)
        for part in ghost.parts.values():
            part.hide_render = gone == 0
        for eye in swimmer.eyes:
            eye.hide_render = gone > 0.6
        stage.advance(seconds, keys)

    return update


def stout_to_slim(samples):
    stage = Stage(samples, lens=40)
    light_water()
    shark = XrayShark(STOUT, Placement(LENGTH, (-7.6, 0, 0)), opacity=0.5)
    slim = {name: surface.vertices for name, surface in see_through_anatomy(SLIM).items()}
    stout_eyes, slim_eyes = shark.eye_rests, [eye_position(SLIM, side)[None] for side in (-1, 1)]
    keys = [CameraKey(0, (-8.0, -16.0, 0.8), (-1.6, 0, 0)), CameraKey(24, (1.0, -17.0, 1.2), (-1.6, 0, 0))]

    def update(seconds):
        share = float(smoothstep(14.7, 16.7, seconds))
        shark.eye_rests = [stout * (1 - share) + thin * share for stout, thin in zip(stout_eyes, slim_eyes)]
        shark.pose(seconds, {name: rest * (1 - share) + slim[name] * share for name, rest in shark.rests.items()})
        stage.advance(seconds, keys)

    return update


def slim_swim(samples):
    stage = Stage(samples, lens=40)
    light_water()
    shark = XrayShark(SLIM, Placement(LENGTH, (-7.6, 0, 0)), opacity=0.5)
    keys = [CameraKey(0, (-14.5, -10.0, 2.6), (-2.6, 0, 0)), CameraKey(16, (0.5, -16.5, 0.6), (-1.2, 0, 0))]

    def update(seconds):
        shark.pose(seconds)
        stage.advance(seconds, keys)

    return update


def rare_giant(samples):
    stage = Stage(samples, lens=32)
    light_water()
    school = [XrayShark(STOUT, Placement(length, origin, phase), 0.55, False) for length, origin, phase in ((6.4, (-9, 1, -3.4), 0.1), (5.6, (0.5, -2, -4.6), 0.45), (6.9, (3.0, 3, 0.4), 0.7), (5.9, (-6.0, -1, 3.6), 0.3))]
    giant = XrayShark(STOUT, Placement(17.0, (26, 13, 1.5), 0.2), 0.42, False)
    keys = [CameraKey(0, (-2, -19, 0.4), (-1, 0, 0)), CameraKey(16, (1, -18, 0.8), (-1, 0, 0))]

    def update(seconds):
        for shark in (*school, giant):
            shark.pose(seconds)
        for shark, speed in ((giant, 2.6), *((shark, 0.35) for shark in school)):
            for part in shark.parts.values():
                part.location.x = -speed * seconds
            for eye in shark.eyes:
                eye.location.x -= speed * seconds
        stage.advance(seconds, keys)

    return update
