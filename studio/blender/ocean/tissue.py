from dataclasses import dataclass

from creature.sperm_whale.head_section import ORGAN_CASE
from ocean.node_graph import new_material
from ocean.sperm_skin import skin_shader

SKIN = (0.040, 0.034, 0.031, 1)
BLUBBER, BLUBBER_INNER = (0.60, 0.47, 0.36, 1), (0.50, 0.31, 0.23, 1)
MUSCLE, MUSCLE_DARK, SINEW = (0.235, 0.078, 0.062, 1), (0.140, 0.040, 0.033, 1), (0.37, 0.19, 0.155, 1)
OIL, OIL_DEEP = (0.68, 0.55, 0.335, 1), (0.50, 0.345, 0.165, 1)
WAX, WAX_DEEP = (0.46, 0.265, 0.165, 1), (0.29, 0.140, 0.085, 1)
FIBRE, FIBRE_SHADE = (0.66, 0.58, 0.485, 1), (0.42, 0.33, 0.255, 1)
BONE, MARROW, PORE = (0.70, 0.63, 0.50, 1), (0.56, 0.46, 0.33, 1), (0.30, 0.195, 0.125, 1)
PASSAGE_WALL, PASSAGE_HOLLOW = (0.47, 0.205, 0.180, 1), (0.030, 0.009, 0.008, 1)
SAC_SHADE = (0.075, 0.026, 0.022, 1)
LOW_STRESS, MIDDLE_STRESS, HIGH_STRESS = (0.39, 0.57, 0.66, 1), (0.88, 0.23, 0.030, 1), (0.72, 0.022, 0.010, 1)
SKIN_THICKNESS, JUNK_CASE, BONE_SHELL = 0.0013, 0.0012, 0.0024
SOFT_EDGE = 0.00022
LOAD = "load"


def texture(graph, place, stretch, detail, roughness=0.6):
    """Noise at a place. Each step of detail costs time on every sample, and past the size of a pixel it shows nothing."""
    spot = graph.add("ShaderNodeVectorMath", {0: place, 1: stretch}, operation="MULTIPLY").outputs[0]
    settings = {"Vector": spot, "Scale": 1.0, "Detail": detail, "Roughness": roughness}
    return graph.add("ShaderNodeTexNoise", settings).outputs[0]


def between(graph, value, low, high, start=0.0, end=1.0):
    return graph.add("ShaderNodeMapRange", {0: value, 1: low, 2: high, 3: start, 4: end}, interpolation_type="SMOOTHSTEP").outputs[0]


class CutTissue:
    """Colour, roughness and height of a cut face, laid down part by part from the outside in.

    The bump node works the height out three times, so only what shows in the light has a height of its own.
    """

    def __init__(self, graph):
        self.graph, self.place = graph, graph.attribute("rest", "Vector")
        uneven = texture(graph, self.place, (170.0, 170.0, 170.0), detail=3.0)
        self.wander = graph.math("MULTIPLY", graph.math("SUBTRACT", uneven, 0.5), 0.0011)
        self.mottle = texture(graph, self.place, (60.0, 60.0, 60.0), detail=4.0, roughness=0.65)
        self.grain = texture(graph, self.place, (900.0, 900.0, 900.0), detail=1.0)
        self.case = self.fibrous((60.0, 60.0, 600.0))
        self.colour, self.roughness, self.height = self.muscle()

    def depth(self, name, wandering=1.0):
        return self.graph.math("ADD", self.graph.attribute(name, "Fac"), self.graph.math("MULTIPLY", self.wander, wandering))

    def lay(self, share, colour, roughness, height):
        graph = self.graph
        self.colour = graph.mix_colour(share, self.colour, colour)
        for name, value in (("roughness", roughness), ("height", height)):
            blend = graph.add("ShaderNodeMapRange", {0: share, 3: getattr(self, name), 4: value}).outputs[0]
            setattr(self, name, blend)

    def inside(self, depth, start=0.0):
        return between(self.graph, depth, start - SOFT_EDGE, start + SOFT_EDGE)

    def waving(self):
        """The place, bent slowly up and down, so that fibres do not run as straight as wood grain."""
        slow = texture(self.graph, self.place, (9.0, 9.0, 7.0), detail=1.0)
        bend = self.graph.math("MULTIPLY", self.graph.math("SUBTRACT", slow, 0.5), 0.040)
        lift = self.graph.add("ShaderNodeCombineXYZ", {2: bend}).outputs[0]
        return self.graph.add("ShaderNodeVectorMath", {0: self.place, 1: lift}, operation="ADD").outputs[0]

    def muscle(self):
        graph = self.graph
        fibres = texture(graph, self.waving(), (85.0, 85.0, 640.0), detail=2.0)
        bundles = texture(graph, self.waving(), (34.0, 34.0, 120.0), detail=3.0)
        red = graph.mix_colour(between(graph, bundles, 0.32, 0.68), MUSCLE_DARK, MUSCLE)
        streaked = graph.mix_colour(graph.math("MULTIPLY", between(graph, fibres, 0.52, 0.76), 0.42), red, SINEW)
        return streaked, 0.46, fibres

    def add_blubber(self):
        graph, depth = self.graph, self.depth("blubber", 1.6)
        inward = between(graph, depth, 0.0, 0.0060)
        fat = graph.mix_colour(inward, BLUBBER_INNER, BLUBBER)
        flecked = graph.mix_colour(graph.math("MULTIPLY", between(graph, self.mottle, 0.50, 0.72), 0.40), fat, BLUBBER_INNER)
        self.lay(self.inside(depth), flecked, 0.40, graph.math("ADD", 0.25, graph.math("MULTIPLY", self.grain, 0.45)))
        skin = graph.math("SUBTRACT", SKIN_THICKNESS, graph.attribute("skin", "Fac"))
        self.lay(self.inside(skin), SKIN, 0.50, 0.5)

    def add_passage(self):
        depth = self.depth("passage", 0.4)
        self.lay(self.inside(depth, -0.0014), PASSAGE_WALL, 0.34, 0.5)
        self.lay(between(self.graph, depth, -0.0003, 0.0007), PASSAGE_HOLLOW, 0.60, 0.3)

    def add_sac(self):
        self.lay(between(self.graph, self.depth("sac", 0.2), -0.0003, 0.0003), SAC_SHADE, 0.50, 0.4)

    def fibrous(self, stretch):
        strands = texture(self.graph, self.place, stretch, detail=2.0)
        return self.graph.mix_colour(between(self.graph, strands, 0.34, 0.66), FIBRE_SHADE, FIBRE)

    def add_organ(self):
        graph, depth = self.graph, self.depth("organ", 0.5)
        self.lay(self.inside(depth, -ORGAN_CASE), self.case, 0.45, 0.5)
        slow = texture(graph, self.place, (14.0, 14.0, 26.0), detail=4.0)
        lit = graph.math("MULTIPLY", between(graph, depth, 0.0, 0.013, 0.12), between(graph, slow, 0.30, 0.68, 0.45))
        self.lay(self.inside(depth), graph.mix_colour(lit, OIL_DEEP, OIL), 0.27, 0.5)

    def add_junk(self):
        graph, depth = self.graph, self.depth("junk", 0.5)
        self.lay(self.inside(depth, -JUNK_CASE), self.case, 0.45, 0.5)
        clots = texture(graph, self.place, (120.0, 120.0, 95.0), detail=3.0)
        lit = graph.math("MULTIPLY", between(graph, depth, 0.0, 0.007, 0.25), between(graph, clots, 0.30, 0.66, 0.30))
        within = self.inside(depth)
        self.lay(within, graph.mix_colour(lit, WAX_DEEP, WAX), 0.33, graph.math("MULTIPLY", clots, 0.9))
        sheet = self.fibrous((640.0, 640.0, 55.0))
        self.lay(graph.math("MULTIPLY", within, self.inside(self.depth("partition", 0.7))), sheet, 0.46, 0.5)

    def add_bone(self, stress):
        graph, depth = self.graph, self.depth("bone", 0.6)
        spot = graph.add("ShaderNodeVectorMath", {0: self.place, 1: (720.0, 720.0, 860.0)}, operation="MULTIPLY").outputs[0]
        cells = graph.add("ShaderNodeTexVoronoi", {"Vector": spot, "Scale": 1.0, "Randomness": 1.0}, feature="DISTANCE_TO_EDGE").outputs[0]
        spongy = between(graph, depth, BONE_SHELL * 0.7, BONE_SHELL * 1.8)
        patchy = between(graph, self.mottle, 0.36, 0.62, 0.25, 0.85)
        hollow = graph.math("MULTIPLY", graph.math("MULTIPLY", between(graph, cells, 0.10, 0.34), spongy), patchy)
        ivory = graph.mix_colour(graph.math("MULTIPLY", spongy, between(graph, self.mottle, 0.35, 0.70)), BONE, MARROW)
        if stress is None:
            colour = graph.mix_colour(graph.math("MULTIPLY", hollow, 0.50), ivory, PORE)
        else:
            colour = graph.mix_colour(graph.math("MULTIPLY", hollow, 0.34), stress_colour(graph, stress, ivory), PORE)
        self.lay(self.inside(depth), colour, 0.52, 0.5)


def stress_colour(graph, level, bone):
    """A schematic scale without units: plain bone for none, a cool tint for low, orange and then red for high.

    The level is reached under the full load; the load itself is a value that the shot sets.
    """
    load = graph.add("ShaderNodeValue", label=LOAD).outputs[0]
    amount = graph.math("MULTIPLY", graph.attribute("forward", "Fac"), graph.math("MULTIPLY", load, level))
    cool = graph.mix_colour(between(graph, amount, 0.0, 0.22), bone, LOW_STRESS)
    warm = graph.mix_colour(between(graph, amount, 0.20, 0.54), cool, MIDDLE_STRESS)
    return graph.mix_colour(between(graph, amount, 0.45, 0.95), warm, HIGH_STRESS)


def tissue_material(stress=None, fade=None):
    """The cut face of a head. With a stress level, the skull takes on the stress scale as the load grows."""
    material, graph = new_material("cut_tissue")
    cut = CutTissue(graph)
    cut.add_blubber()
    cut.add_organ()
    cut.add_junk()
    cut.add_bone(stress)
    cut.add_sac()
    cut.add_passage()
    bump = graph.add("ShaderNodeBump", {"Strength": 0.34, "Distance": 0.012, "Height": cut.height}).outputs[0]
    surface = {
        "Base Color": cut.colour,
        "Roughness": cut.roughness,
        "Normal": bump,
        "Specular IOR Level": 0.36,
        "Coat Weight": 0.08,
        "Coat Roughness": 0.30,
    }
    shader = graph.add("ShaderNodeBsdfPrincipled", surface).outputs[0]
    graph.add("ShaderNodeOutputMaterial", {"Surface": thinning_out(graph, shader, fade) if fade else shader})
    return material


@dataclass(frozen=True)
class Fade:
    """Two places along the body between which it sinks into the backdrop, and how the camera sees that backdrop."""

    begins: float
    ends: float
    glow: tuple
    backdrop_scale: tuple
    seen_further_right: float  # the camera looks past the body at a part of the backdrop that lies this much to the side


def thinning_out(graph, shader, fade):
    """A surface that takes on the colour behind it and then clears.

    Clearing alone is grainy where the surface is much brighter than the backdrop.
    """
    along = graph.add("ShaderNodeSeparateXYZ", {0: graph.attribute("rest", "Vector")}).outputs["X"]
    seen = graph.add("ShaderNodeVectorMath", {0: graph.add("ShaderNodeNewGeometry").outputs["Position"], 1: (fade.seen_further_right, 0.0, 0.0)}, operation="ADD").outputs[0]
    place = graph.add("ShaderNodeVectorMath", {0: seen, 1: [1 / size for size in fade.backdrop_scale]}, operation="MULTIPLY").outputs[0]
    behind = graph.add("ShaderNodeEmission", {"Color": backdrop_colour(graph, place, fade.glow)}).outputs[0]
    clear = graph.add("ShaderNodeBsdfTransparent").outputs[0]
    left = between(graph, along, fade.begins, fade.ends, 1.0, 0.0)
    sunk = graph.add("ShaderNodeMixShader", {0: graph.math("POWER", left, 2.0), 1: behind, 2: shader}).outputs[0]  # squared, as the eye sees an even fall in light as a late one
    late = between(graph, along, 0.5 * (fade.begins + fade.ends), fade.ends)
    return graph.add("ShaderNodeMixShader", {0: late, 1: sunk, 2: clear}).outputs[0]


def fading_skin_material(fade):
    material, graph = new_material("fading_skin")
    graph.add("ShaderNodeOutputMaterial", {"Surface": thinning_out(graph, skin_shader(graph), fade)})
    return material


def set_value(material, label, value):
    for node in material.node_tree.nodes:
        if node.label == label:
            node.outputs[0].default_value = value


def plate_material():
    material, graph = new_material("impact_plate")
    brushed = texture(graph, graph.add("ShaderNodeTexCoord").outputs["Object"], (3.0, 3.0, 120.0), detail=2.0)
    colour = graph.mix_colour(brushed, (0.42, 0.45, 0.48, 1), (0.62, 0.65, 0.68, 1))
    surface = {"Base Color": colour, "Metallic": 0.55, "Roughness": between(graph, brushed, 0.2, 0.8, 0.34, 0.50)}
    graph.add("ShaderNodeOutputMaterial", {"Surface": graph.add("ShaderNodeBsdfPrincipled", surface).outputs[0]})
    return material


def backdrop_colour(graph, place, glow):
    away = graph.add("ShaderNodeVectorMath", {0: place}, operation="LENGTH").outputs["Value"]
    pool = between(graph, away, 0.0, 1.0, 1.0, 0.0)
    speckled = graph.add("ShaderNodeTexWhiteNoise", {"Vector": place}, noise_dimensions="3D").outputs["Value"]
    even = graph.mix_colour(pool, (0.0045, 0.0052, 0.0065, 1), glow)
    return graph.mix_colour(graph.math("MULTIPLY", speckled, 0.22), even, (0.0, 0.0, 0.0, 1))


def backdrop_material(glow):
    """A dark studio wall with a soft pool of light behind the head."""
    material, graph = new_material("backdrop")
    colour = backdrop_colour(graph, graph.add("ShaderNodeTexCoord").outputs["Object"], glow)
    graph.add("ShaderNodeOutputMaterial", {"Surface": graph.add("ShaderNodeEmission", {"Color": colour}).outputs[0]})
    return material
