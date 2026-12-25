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
SHELL_ROWS, SHELL_POINTS, WALL_COLUMNS, WALL_ROWS = 380, 141, 70, 300
SECTION_END, BODY_SHOWN = 0.398, 0.62
QUARTER_TURN = 0.5 * np.pi
SPERMACETI_ORGAN = smooth_loop([
    (0.0235, 0.0460), (0.0290, 0.0590), (0.0500, 0.0665), (0.1000, 0.0690), (0.1600, 0.0685), (0.2100, 0.0665), (0.2500, 0.0628), (0.2750, 0.0580),
    (0.2862, 0.0490), (0.2855, 0.0385), (0.2760, 0.0285), (0.2550, 0.0232), (0.2200, 0.0205), (0.1600, 0.0195), (0.1000, 0.0215), (0.0500, 0.0250), (0.0300, 0.0330),
])
JUNK = smooth_loop([
    (0.0215, -0.0060), (0.0245, 0.0065), (0.0360, 0.0115), (0.1000, 0.0110), (0.1800, 0.0085), (0.2250, 0.0065), (0.2500, 0.0030),
    (0.2470, -0.0045), (0.2200, -0.0150), (0.1800, -0.0215), (0.1300, -0.0235), (0.0900, -0.0250), (0.0600, -0.0300), (0.0360, -0.0290), (0.0245, -0.0195),
])
BASIN = [  # the hollow upper side of the skull: the long rostrum under the junk, then the wall that cups the organ from behind
    (0.0795, -0.0360), (0.0920, -0.0292), (0.1300, -0.0268), (0.1800, -0.0232), (0.2250, -0.0150), (0.2520, -0.0045), (0.2720, 0.0085),
    (0.2855, 0.0235), (0.2928, 0.0390), (0.2952, 0.0540), (0.2985, 0.0660),
]
SKULL = smooth_loop([
    *BASIN, (0.3080, 0.0655), (0.3180, 0.0560), (0.3270, 0.0435), (0.3385, 0.0300), (0.3460, 0.0160), (0.3500, 0.0010),
    (0.3440, -0.0130), (0.3250, -0.0235), (0.3000, -0.0310), (0.2600, -0.0390), (0.2000, -0.0435), (0.1400, -0.0435), (0.1000, -0.0420), (0.0850, -0.0400),
])
BASIN_LINE = smooth_line(BASIN)
BRAIN_MIDDLE, BRAIN_REACH = (0.3225, 0.0150), (0.0135, 0.0100)
SPINAL_CORD, CORD_HALF = np.array([(0.330, 0.0135), (0.352, 0.0115), (0.420, 0.0115)]), 0.0024
NECK_BONES = ((0.3525, 0.3595), (0.3612, 0.3790), (0.3808, 0.3930), (0.3948, 0.4070), (0.4088, 0.4210))
NECK_MIDDLE, NECK_HALF, NECK_CORNER, NECK_WIDTH = -0.0045, 0.0125, 0.0025, 0.022
NASAL_PASSAGE = smooth_line([
    (0.0270, 0.0830), (0.0215, 0.0690), (0.0165, 0.0540), (0.0165, 0.0400), (0.0225, 0.0260), (0.0400, 0.0185), (0.0800, 0.0165),
    (0.1400, 0.0152), (0.2000, 0.0148), (0.2380, 0.0140), (0.2540, 0.0105), (0.2630, 0.0050), (0.2668, 0.0012),
])
FRONTAL_SAC = smooth_line([(0.2935, 0.0600), (0.2919, 0.0520), (0.2902, 0.0420), (0.2858, 0.0318), (0.2800, 0.0245)])
JAW_BONE_FROM, JAW_BONE_TO, JAW_BONE_HALF = 0.077, 0.218, 0.0056
PARTITIONS, PARTITIONS_FROM, PARTITIONS_TO = 12, 0.034, 0.205
BLUBBER, LINING = 0.0092, 0.0026
SAC_WIDTH, SKULL_WIDTH, JAW_BONE_WIDTH = 0.040, 0.046, 0.0075
FOLD = 0.022  # radius of the round corner between the cut along the middle and the cut across the near side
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
    brain: np.ndarray
    forward: np.ndarray  # 1 at the front end of the skull, sinking along the basin and with depth behind it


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


def partition_depth(x, height):
    """Sheets of connective tissue standing across the junk: thickest near the front, thin towards the rear."""
    generator = np.random.default_rng(6)
    places = np.linspace(PARTITIONS_FROM, PARTITIONS_TO, PARTITIONS) + generator.uniform(-0.0012, 0.0012, PARTITIONS)
    leans, bows = generator.uniform(-0.05, 0.10, PARTITIONS), generator.uniform(2.0, 5.0, PARTITIONS)
    share = np.linspace(0, 1, PARTITIONS)
    halves = 0.0007 + 0.0016 * np.exp(-(((share - 0.14) / 0.30) ** 2))
    up = height + 0.008
    broad_on_top = 1 + 0.6 * smoothstep(-0.010, 0.018, up)
    depth = np.full(len(x), NOWHERE)
    for place, lean, bow, half in zip(places, leans, bows, halves):
        depth = np.maximum(depth, half * broad_on_top - np.abs(x - place - lean * up + bow * up**2))
    return depth


def passage_depth(points, side=0.0):
    """The way from the blowhole to the bony nares, and the air sac that lies flat against the basin behind the organ."""
    away, along = distance_to_line(points, NASAL_PASSAGE)
    half = 0.0013 + 0.0016 * np.exp(-(((along - 0.20) / 0.07) ** 2)) + 0.0011 * smoothstep(0.93, 1.0, along)
    sac_away, sac_along = distance_to_line(points, FRONTAL_SAC)
    sac_half = 0.0018 * np.sqrt(np.clip(1 - (2 * sac_along - 1) ** 2, 0, 1)) - 0.0004
    return np.maximum(half - np.hypot(away, np.maximum(side - 0.020, 0)), sac_half - np.hypot(sac_away, np.maximum(side - 0.020, 0)))


def neck_depth(points, side=0.0):
    """The bodies of the first neck and chest bones, as plain blocks behind the skull."""
    depth = np.full(len(points), NOWHERE)
    over = np.abs(points[:, 1] - NECK_MIDDLE) - NECK_HALF + NECK_CORNER
    for front, rear in NECK_BONES:
        beyond = np.abs(points[:, 0] - 0.5 * (front + rear)) - 0.5 * (rear - front) + NECK_CORNER
        outside = np.hypot(np.maximum(beyond, 0), np.maximum(over, 0)) + np.minimum(np.maximum(beyond, over), 0)
        depth = np.maximum(depth, NECK_CORNER - outside)
    to_the_side = np.maximum(side - NECK_WIDTH + NECK_CORNER, 0)
    return NECK_CORNER - np.hypot(np.maximum(NECK_CORNER - depth, 0), to_the_side)


def brain_depth(points, side=0.0):
    x, height = points.T
    (middle_x, middle_height), (long, tall) = BRAIN_MIDDLE, BRAIN_REACH
    brain = (1 - np.sqrt(((x - middle_x) / long) ** 2 + ((height - middle_height) / tall) ** 2 + (side / long) ** 2)) * tall
    away, _ = distance_to_line(points, SPINAL_CORD)
    return np.maximum(brain, CORD_HALF - np.hypot(away, np.maximum(side - 0.020, 0)))


def load_share(points):
    """How strongly the load on the front of the skull is drawn: a schematic fall, not a measured one."""
    away, along = distance_to_line(points, BASIN_LINE)
    behind = smoothstep(0.004, 0.050, away)
    return (1 - 0.55 * along) * (1 - 0.70 * behind) * (1 - smoothstep(0.325, 0.351, points[:, 0]))


def jaw_bone_depth(points):
    share = (points[:, 0] - JAW_BONE_FROM) / (JAW_BONE_TO - JAW_BONE_FROM)
    tip = np.sqrt(np.clip(1 - np.clip(1 - share / 0.10, 0, 1) ** 2, 0, 1))
    half = np.where((share > 0) & (share < 1), JAW_BONE_HALF * tip * (1 - smoothstep(0.55, 1.0, share)), 0.0)
    return half - 1e-4 - np.abs(points[:, 1] - profile(BELLY, points[:, 0]) + 0.0062)


def off_the_middle(depth_of, low, high, width, points, side):
    """Depth in a part that is known on the middle plane and narrows to both sides like an ellipse."""
    if not side.any():
        return depth_of(points)
    half = 0.5 * (high - low)
    wide = np.maximum(np.minimum(width, 1.5 * half), 1e-6)
    flat, across = depth_of(points), side / wide
    upward = np.maximum(1 - flat / np.maximum(half, 1e-6), 0)
    outward = np.hypot(upward, across)
    size = half + (wide - half) * (across / np.maximum(outward, 1e-6)) ** 2
    return np.where(half > 0, (1 - outward) * size, -np.hypot(np.minimum(flat, 0), side))


def head_tissue(points, side, skin):
    """The parts of the head at points given as x and height, at a distance to the side of the middle."""

    def inside(loop, width):
        return off_the_middle(lambda flat: depth_inside(flat, loop), *reach_at(loop, points[:, 0]), width, points, side)

    return Tissue(
        skin=skin,
        blubber=coat_thickness(points, side) - skin,
        organ=inside(SPERMACETI_ORGAN, SAC_WIDTH),
        junk=inside(JUNK, SAC_WIDTH),
        partition=partition_depth(*points.T),
        bone=np.maximum(inside(SKULL, SKULL_WIDTH), neck_depth(points, side)),
        passage=passage_depth(points, side),
        brain=brain_depth(points, side),
        forward=load_share(points),
    )


def jaw_tissue(points, side, skin):
    middle = profile(BELLY, points[:, 0]) - 0.0062
    nowhere = np.full(len(points), NOWHERE)
    return Tissue(
        skin=skin,
        blubber=LINING - skin,
        organ=nowhere,
        junk=nowhere,
        partition=nowhere,
        bone=off_the_middle(jaw_bone_depth, middle - JAW_BONE_HALF, middle + JAW_BONE_HALF, JAW_BONE_WIDTH, points, side),
        passage=nowhere,
        brain=nowhere,
        forward=np.zeros(len(points)),
    )


def relief(tissue):
    """How far the cut stands out: soft parts swell, tough sheets stand proud, the passage is hollow."""
    organ = 0.0013 * smoothstep(0.0, 0.009, tissue.organ) - 0.0009 * np.exp(-((tissue.organ / 0.0012) ** 2))
    pads = 0.0016 * smoothstep(0.0, 0.008, tissue.junk) * smoothstep(0.0010, -0.0045, tissue.partition)
    sheets = 0.0013 * smoothstep(-0.0008, 0.0006, tissue.partition) * smoothstep(0.0, 0.003, tissue.junk)
    bone = 0.0012 * smoothstep(-0.0004, 0.0012, tissue.bone) * smoothstep(0.0014, -0.0012, tissue.brain)
    rounded_edge = 0.0012 * smoothstep(0.0022, 0.0, tissue.skin)
    return organ + pads + sheets + bone - rounded_edge - 0.0050 * smoothstep(-0.0008, 0.0010, tissue.passage)


def raised_face(points, faces, tissue):
    return CutFace(np.stack([points[:, 0], -relief(tissue), points[:, 1]], axis=1), faces, tissue)


def outside_line():
    x = 0.45 * np.linspace(0, 1, 260) ** 1.7
    below, above = (trunk_ring(x, np.full_like(x, turn))[:, [0, 2]] for turn in (-QUARTER_TURN, QUARTER_TURN))
    return np.vstack([below[::-1], above[1:]])


def coat_thickness(points, side=0.0):
    """Blubber, and only a thin lining on the roof of the mouth."""
    x, height = points.T
    roof = smoothstep(0.045, 0.030, height - profile(BELLY, x)) * smoothstep(JAW_TIP - 0.006, JAW_TIP + 0.012, x) * (1 - smoothstep(0.24, 0.31, x)) * (1 - smoothstep(0.012, 0.030, side))
    return BLUBBER + (LINING - BLUBBER) * roof


def without_partitions(face):
    """The same cut with the junk as one block."""
    whole = replace(face.tissue, partition=np.full(len(face.points), NOWHERE))
    return raised_face(face.points[:, [0, 2]], face.faces, whole)


def build_head_face(end=SECTION_END):
    x = end * np.linspace(0, 1, FACE_ROWS)[:, None] ** 1.25
    below, above = (trunk_ring(x, np.full_like(x, turn))[..., 2] for turn in (-QUARTER_TURN, QUARTER_TURN))
    height = below + np.linspace(0, 1, FACE_COLUMNS) * (above - below)
    points = np.stack([(x + receding(x, height)).ravel(), height.ravel()], axis=1)
    skin, _ = distance_to_line(points, outside_line())
    tissue = head_tissue(points, np.zeros(len(points)), skin)
    return raised_face(points, grid_faces(FACE_ROWS, FACE_COLUMNS, wrap=False), tissue)


def build_jaw_face():
    """The cut through the lower jaw, up to where it passes behind the cut through the head."""
    x = np.linspace(JAW_TIP, JAW_HINGE - 0.03, FACE_ROWS)[:, None]
    below, above = (jaw_ring(x, np.full_like(x, turn))[..., 2] for turn in (-QUARTER_TURN, QUARTER_TURN))
    above = np.maximum(np.minimum(above, profile(BELLY, x) - 0.0004), below)
    height = below + np.linspace(0, 1, JAW_FACE_COLUMNS) * (above - below)
    points = np.stack([np.broadcast_to(x, height.shape).ravel(), height.ravel()], axis=1)
    skin = np.minimum(np.minimum(height - below, above - height), x - JAW_TIP).ravel()
    tissue = jaw_tissue(points, np.zeros(len(points)), skin)
    return raised_face(points, grid_faces(FACE_ROWS, JAW_FACE_COLUMNS, wrap=False), tissue)


def rounded_fold(cut, side):
    """How far the cut runs ahead near the middle, so that its two faces meet in a round corner instead of a crease."""
    radius = np.clip(0.8 * cut, 1e-6, FOLD)  # the corner grows with the cut, or it would run out in front of the nose
    return radius * (1 - np.sqrt(np.clip(1 - np.clip(1 - side / radius, 0, 1) ** 2, 0, 1)))


def carried_on(line, further=0.02):
    """A row of points with a straight piece added at both ends."""
    first, last = line[0] - line[1], line[-1] - line[-2]
    ends = [end + further * way / max(np.hypot(*way), 1e-9) for end, way in ((line[0], first), (line[-1], last))]
    return np.vstack([ends[0], line, ends[1]])


class SkinShell:
    """The outside of one half of the head or the jaw, from a slanting cut backward."""

    def __init__(self, ring, starts, ends, far_side):
        self.ring, self.starts, self.ends = ring, starts, ends
        turn = np.linspace(-1, 1, SHELL_POINTS)
        # close together at the top and bottom, where the round corner of the cut runs far in few steps
        self.angle = (turn + 0.97 * np.sin(np.pi * turn) / np.pi) * QUARTER_TURN + (0.0 if far_side else np.pi)
        self.share = np.linspace(0, 1, SHELL_ROWS)[:, None] ** 1.45
        self.faces = grid_faces(SHELL_ROWS, SHELL_POINTS, wrap=False)

    def cut_place(self, cut, slant, side):
        """The x of the cut at a distance from the middle; it slopes back towards the outside."""
        return np.clip(cut + slant * side - (rounded_fold(cut, side) if slant else 0.0), self.starts, self.ends)

    def edge(self, cut, slant):
        """Where the cut meets the skin, as x at every angle."""
        x = np.full(SHELL_POINTS, float(np.clip(cut, self.starts, self.ends)))
        for _ in range(6):
            x = self.cut_place(cut, slant, np.abs(self.ring(x, self.angle)[:, 1]))
        return x

    def points(self, cut, slant):
        x = self.edge(cut, slant) * (1 - self.share) + self.ends * self.share
        return self.ring(x, np.broadcast_to(self.angle, x.shape))

    def marks(self, points):
        return skin_marks(points, np.broadcast_to(self.angle, points.shape[:2]))


class CutWall:
    """The slanting face that the cut leaves across the near half of the body."""

    def __init__(self, shell, tissue_at):
        self.shell, self.tissue_at = shell, tissue_at
        self.faces = grid_faces(WALL_COLUMNS, WALL_ROWS, wrap=False)
        self.outward = 0.5 - 0.5 * np.cos(np.pi * np.linspace(0, 1, WALL_COLUMNS))
        self.upward = np.linspace(0, 1, WALL_ROWS)

    def spread(self, cut, slant, widest):
        """Distance from the middle measured along the bent cut, as if it were laid flat."""
        side = widest * np.linspace(0, 1, 400) ** 3
        steps = np.hypot(np.diff(side), np.diff(self.shell.cut_place(cut, slant, side)))
        return lambda out: np.interp(out, side, np.append(0, np.cumsum(steps)))

    def cut_at(self, cut, slant):
        """Columns from the lower to the upper skin, set out from the middle to the side."""
        edge = self.shell.edge(cut, slant)
        rim = self.shell.ring(edge, self.shell.angle)
        side, level = np.abs(rim[:, 1]), rim[:, 2]
        if level[0] > level[-1]:
            side, level = side[::-1], level[::-1]
        widest = int(np.argmax(side))
        out = side[widest] * self.outward
        low = np.interp(out, side[: widest + 1], level[: widest + 1])
        high = np.interp(out, side[widest:][::-1], level[widest:][::-1])
        height = (low[:, None] + (high - low)[:, None] * self.upward).ravel()
        out = np.repeat(out, WALL_ROWS)
        place = self.shell.cut_place(cut, slant, out)
        flat = np.stack([place + (receding(place, height) if self.shell.ring is trunk_ring else 0.0), height], axis=1)
        spread = self.spread(cut, slant, side[widest])
        skin, _ = distance_to_line(np.stack([spread(out), height], axis=1), carried_on(np.stack([spread(side), level], axis=1)))
        tissue = self.tissue_at(flat, out, skin)
        raised = relief(tissue) * (1 - smoothstep(0.0, FOLD, out))
        return np.stack([flat[:, 0], -out - raised, height], axis=1), tissue
