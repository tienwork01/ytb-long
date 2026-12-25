"""A schematic head of a male sperm whale cut along its middle.

The order of the parts, the junk's partitions and how they thin out towards the rear follow the text of
Panagiotopoulou et al. 2016 (PeerJ 4:e1895). The outlines are drawn for this film, not measured.
Lengths are in body lengths, with the nose at x = 0 and the animal's left side at negative y.
"""

from dataclasses import dataclass, replace

import numpy as np

from creature.section import depth_inside, distance_to_line, reach_at, smooth_line, smooth_loop
from creature.sperm_whale.body import BELLY, EYE_SINE, EYE_X, JAW_HINGE, JAW_TIP, SNOUT_DEPTH, SNOUT_MIDDLE
from creature.sperm_whale.body import blowhole_marks, blunt_snout, cross_section, profile, rounded
from creature.surface import grid_faces, smoothstep

FACE_ROWS, FACE_COLUMNS, JAW_FACE_COLUMNS = 940, 340, 44
SHELL_ROWS, SHELL_POINTS, WALL_RINGS = 380, 111, 60
SECTION_END, BODY_SHOWN = 0.372, 0.62
QUARTER_TURN = 0.5 * np.pi
SPERMACETI_ORGAN = smooth_loop([
    (0.0235, 0.0460), (0.0290, 0.0590), (0.0500, 0.0665), (0.1000, 0.0690), (0.1600, 0.0710), (0.2100, 0.0700), (0.2500, 0.0650), (0.2770, 0.0555),
    (0.2870, 0.0440), (0.2800, 0.0320), (0.2580, 0.0235), (0.2200, 0.0200), (0.1600, 0.0195), (0.1000, 0.0215), (0.0500, 0.0250), (0.0300, 0.0330),
])
JUNK = smooth_loop([
    (0.0215, -0.0060), (0.0245, 0.0065), (0.0360, 0.0115), (0.1000, 0.0110), (0.1800, 0.0085), (0.2250, 0.0065), (0.2500, 0.0030),
    (0.2470, -0.0045), (0.2200, -0.0150), (0.1800, -0.0215), (0.1300, -0.0235), (0.0900, -0.0250), (0.0600, -0.0300), (0.0360, -0.0290), (0.0245, -0.0195),
])
SKULL = smooth_loop([
    (0.0795, -0.0360), (0.0920, -0.0290), (0.1300, -0.0268), (0.1800, -0.0250), (0.2230, -0.0185), (0.2560, -0.0040), (0.2810, 0.0170),
    (0.3010, 0.0420), (0.3160, 0.0630), (0.3260, 0.0660), (0.3320, 0.0520), (0.3360, 0.0300), (0.3450, 0.0120), (0.3520, -0.0020),
    (0.3450, -0.0160), (0.3250, -0.0260), (0.3000, -0.0340), (0.2600, -0.0410), (0.2000, -0.0440), (0.1400, -0.0435), (0.1000, -0.0420), (0.0850, -0.0400),
])
NASAL_PASSAGE = smooth_line([
    (0.0270, 0.0830), (0.0215, 0.0690), (0.0165, 0.0540), (0.0165, 0.0400), (0.0225, 0.0260), (0.0400, 0.0185), (0.0800, 0.0165),
    (0.1400, 0.0155), (0.2000, 0.0145), (0.2400, 0.0135), (0.2620, 0.0085), (0.2740, -0.0040), (0.2800, -0.0200), (0.2830, -0.0440),
])
JAW_BONE_FROM, JAW_BONE_TO, JAW_BONE_HALF = 0.077, 0.218, 0.0056
SKULL_FRONT, SKULL_LENGTH = 0.080, 0.270
PARTITIONS, PARTITIONS_FROM, PARTITIONS_TO = 12, 0.034, 0.205
BLUBBER, LINING = 0.0092, 0.0026
SAC_WIDTH, SKULL_WIDTH = 0.040, 0.046
NOWHERE = -1.0


@dataclass(frozen=True)
class Tissue:
    """How deep every point of a cut lies in each part, negative outside that part."""

    skin: np.ndarray
    blubber: np.ndarray
    organ: np.ndarray
    junk: np.ndarray
    partition: np.ndarray
    bone: np.ndarray
    passage: np.ndarray
    forward: np.ndarray  # place along the skull, 1 at its front end and 0 at its rear


@dataclass(frozen=True)
class CutFace:
    points: np.ndarray
    faces: np.ndarray
    tissue: Tissue


def receding(x, height):
    return 0.012 * smoothstep(0.045, -0.045, height) * (1 - smoothstep(0.0, 0.10, x))


def trunk_ring(x, angle):
    """The outside of the head and body, laid out as build_trunk in body.py does."""
    side, height = cross_section(x, angle)
    closing = blunt_snout(x, SNOUT_DEPTH)
    side, height = side * closing, SNOUT_MIDDLE + (height - SNOUT_MIDDLE) * closing
    slit, mound = blowhole_marks(x, side, height)
    return np.stack([x + receding(x, height), side, height + 0.0045 * mound - 0.002 * slit], axis=-1)


def jaw_ring(x, angle):
    """The outside of the closed lower jaw, laid out as build_jaw in body.py does."""
    share = np.clip((x - JAW_TIP) / (JAW_HINGE - JAW_TIP), 0, 1)
    tip = np.sqrt(np.clip(1 - np.clip(1 - share / 0.08, 0, 1) ** 2, 0, 1))
    half_width = (0.0085 + 0.020 * smoothstep(0.45, 1.0, share)) * tip
    half_height = (0.0085 + 0.007 * smoothstep(0.3, 1.0, share)) * tip
    middle = profile(BELLY, x) - 0.0055 + 0.026 * smoothstep(0.62, 1.0, share)
    return np.stack([x, half_width * rounded(np.cos(angle), 0.85), middle + half_height * rounded(np.sin(angle), 0.85)], axis=-1)


def skin_marks(points, angle):
    """Shade and dark marks of the skin, as in body.py."""
    x, side, height = np.moveaxis(points, -1, 0)
    slit, _ = blowhole_marks(x, side, height)
    socket = np.exp(-(((x - EYE_X) / 0.0065) ** 2) - (((np.sin(angle) - EYE_SINE) / 0.055) ** 2))
    return smoothstep(-0.9, 0.2, np.sin(angle)), np.maximum(slit, 0.55 * socket)


def partition_depth(points):
    """Sheets of connective tissue standing across the junk: thickest near the front, thin towards the rear."""
    generator = np.random.default_rng(6)
    places = np.linspace(PARTITIONS_FROM, PARTITIONS_TO, PARTITIONS) + generator.uniform(-0.0012, 0.0012, PARTITIONS)
    leans, bows = generator.uniform(-0.05, 0.10, PARTITIONS), generator.uniform(2.0, 5.0, PARTITIONS)
    share = np.linspace(0, 1, PARTITIONS)
    halves = 0.0007 + 0.0016 * np.exp(-(((share - 0.14) / 0.30) ** 2))
    x, up = points[:, 0], points[:, 1] + 0.008
    broad_on_top = 1 + 0.6 * smoothstep(-0.010, 0.018, up)
    depth = np.full(len(points), NOWHERE)
    for place, lean, bow, half in zip(places, leans, bows, halves):
        depth = np.maximum(depth, half * broad_on_top - np.abs(x - place - lean * up + bow * up**2))
    return depth


def passage_depth(points):
    away, along = distance_to_line(points, NASAL_PASSAGE)
    half = 0.0013 + 0.0016 * np.exp(-(((along - 0.20) / 0.07) ** 2))
    return half * (1 - smoothstep(0.90, 1.0, along)) - 0.0020 * smoothstep(0.97, 1.0, along) - away


def jaw_bone_depth(points):
    share = (points[:, 0] - JAW_BONE_FROM) / (JAW_BONE_TO - JAW_BONE_FROM)
    tip = np.sqrt(np.clip(1 - np.clip(1 - share / 0.10, 0, 1) ** 2, 0, 1))
    half = np.where((share > 0) & (share < 1), JAW_BONE_HALF * tip * (1 - smoothstep(0.55, 1.0, share)), 0.0)
    return half - 1e-4 - np.abs(points[:, 1] - profile(BELLY, points[:, 0]) + 0.0062)


def tissue_on_the_middle(points, skin, coat, bone):
    """The parts at points given as x and height on the plane that halves the head."""
    return Tissue(
        skin=skin,
        blubber=coat - skin,
        organ=depth_inside(points, SPERMACETI_ORGAN),
        junk=depth_inside(points, JUNK),
        partition=partition_depth(points),
        bone=bone,
        passage=passage_depth(points),
        forward=1 - np.clip((points[:, 0] - SKULL_FRONT) / SKULL_LENGTH, 0, 1),
    )


def relief(tissue):
    """How far the cut stands out: soft parts swell, tough sheets stand proud, the passage is hollow."""
    organ = 0.0013 * smoothstep(0.0, 0.009, tissue.organ) - 0.0009 * np.exp(-((tissue.organ / 0.0012) ** 2))
    pads = 0.0016 * smoothstep(0.0, 0.008, tissue.junk) * smoothstep(0.0010, -0.0045, tissue.partition)
    sheets = 0.0013 * smoothstep(-0.0008, 0.0006, tissue.partition) * smoothstep(0.0, 0.003, tissue.junk)
    bone = 0.0012 * smoothstep(-0.0004, 0.0012, tissue.bone)
    rounded_edge = 0.0012 * smoothstep(0.0022, 0.0, tissue.skin)
    return organ + pads + sheets + bone - rounded_edge - 0.0050 * smoothstep(-0.0008, 0.0010, tissue.passage)


def raised_face(points, faces, tissue):
    return CutFace(np.stack([points[:, 0], -relief(tissue), points[:, 1]], axis=1), faces, tissue)


def outside_line():
    x = 0.45 * np.linspace(0, 1, 260) ** 1.7
    below, above = (trunk_ring(x, np.full_like(x, turn))[:, [0, 2]] for turn in (-QUARTER_TURN, QUARTER_TURN))
    return np.vstack([below[::-1], above[1:]])


def coat_thickness(points):
    """Blubber, and only a thin lining on the roof of the mouth."""
    x, height = points.T
    roof = smoothstep(0.045, 0.030, height - profile(BELLY, x)) * smoothstep(JAW_TIP - 0.006, JAW_TIP + 0.012, x) * (1 - smoothstep(0.24, 0.31, x))
    return BLUBBER + (LINING - BLUBBER) * roof


def without_partitions(face):
    """The same cut with the junk as one block."""
    whole = replace(face.tissue, partition=np.full(len(face.points), NOWHERE))
    return raised_face(face.points[:, [0, 2]], face.faces, whole)


def build_head_face():
    x = SECTION_END * np.linspace(0, 1, FACE_ROWS)[:, None] ** 1.25
    below, above = (trunk_ring(x, np.full_like(x, turn))[..., 2] for turn in (-QUARTER_TURN, QUARTER_TURN))
    height = below + np.linspace(0, 1, FACE_COLUMNS) * (above - below)
    points = np.stack([(x + receding(x, height)).ravel(), height.ravel()], axis=1)
    skin, _ = distance_to_line(points, outside_line())
    tissue = tissue_on_the_middle(points, skin, coat_thickness(points), depth_inside(points, SKULL))
    return raised_face(points, grid_faces(FACE_ROWS, FACE_COLUMNS, wrap=False), tissue)


def build_jaw_face():
    """The cut through the lower jaw, up to where it passes behind the cut through the head."""
    x = np.linspace(JAW_TIP, JAW_HINGE - 0.03, FACE_ROWS)[:, None]
    below, above = (jaw_ring(x, np.full_like(x, turn))[..., 2] for turn in (-QUARTER_TURN, QUARTER_TURN))
    above = np.maximum(np.minimum(above, profile(BELLY, x) - 0.0004), below)
    height = below + np.linspace(0, 1, JAW_FACE_COLUMNS) * (above - below)
    points = np.stack([np.broadcast_to(x, height.shape).ravel(), height.ravel()], axis=1)
    skin = np.minimum(np.minimum(height - below, above - height), x - JAW_TIP).ravel()
    tissue = tissue_on_the_middle(points, skin, LINING, jaw_bone_depth(points))
    return raised_face(points, grid_faces(FACE_ROWS, JAW_FACE_COLUMNS, wrap=False), tissue)


class SkinShell:
    """The outside of one half of the head or the jaw, from a slanting cut backward."""

    def __init__(self, ring, starts, ends, far_side):
        self.ring, self.starts, self.ends = ring, starts, ends
        self.angle = np.linspace(-1, 1, SHELL_POINTS) * QUARTER_TURN + (0.0 if far_side else np.pi)
        self.share = np.linspace(0, 1, SHELL_ROWS)[:, None] ** 1.45
        self.faces = grid_faces(SHELL_ROWS, SHELL_POINTS, wrap=False)

    def edge(self, cut, slant):
        """Where the cut meets the skin, as x at every angle; the cut slopes back towards the outside."""
        x = np.full(SHELL_POINTS, float(np.clip(cut, self.starts, self.ends)))
        for _ in range(6):
            x = np.clip(cut + slant * np.abs(self.ring(x, self.angle)[:, 1]), self.starts, self.ends)
        return x

    def points(self, cut, slant):
        x = self.edge(cut, slant) * (1 - self.share) + self.ends * self.share
        return self.ring(x, np.broadcast_to(self.angle, x.shape))

    def marks(self, points):
        return skin_marks(points, np.broadcast_to(self.angle, points.shape[:2]))


class CutWall:
    """The slanting face that the cut leaves across the near half of the body."""

    def __init__(self, shell):
        self.shell, self.faces = shell, grid_faces(WALL_RINGS, SHELL_POINTS, wrap=False)
        self.outward = np.linspace(0, 1, WALL_RINGS)[:, None] ** 0.6

    def points(self, cut, slant):
        rim = self.shell.ring(self.shell.edge(cut, slant), self.shell.angle)
        middle = np.array([rim[:, 0].min(), 0.0, 0.5 * (rim[0, 2] + rim[-1, 2])])
        return middle + self.outward[..., None] * (rim - middle)

    def tissue(self, points):
        rim, middle = points[-1], points[0]
        skin = ((1 - self.outward) * np.hypot(rim[:, 1], rim[:, 2] - middle[:, 2])).ravel()
        x, side, height = points.reshape(-1, 3).T
        depths = []
        for part, width in ((SPERMACETI_ORGAN, SAC_WIDTH), (JUNK, SAC_WIDTH), (SKULL, SKULL_WIDTH)):
            low, high = reach_at(part, x)
            half = np.maximum(0.5 * (high - low), 1e-6)
            wide = np.minimum(width, 1.5 * half)
            depth = (1 - np.hypot((height - 0.5 * (low + high)) / half, side / wide)) * np.minimum(half, wide)
            depths.append(np.where(high > low, depth, NOWHERE))
        organ, junk, bone = depths
        nowhere = np.full(len(x), NOWHERE)
        return Tissue(skin, BLUBBER - skin, organ, junk, nowhere, bone, nowhere, np.zeros(len(x)))
