from dataclasses import dataclass

from ocean.node_graph import new_material
from ocean.water import fade_into_water

BONE_LIGHT = (0.56, 0.45, 0.32, 1)
BONE_DARK = (0.085, 0.058, 0.040, 1)
ENAMEL = (0.23, 0.20, 0.17, 1)
ENAMEL_DARK = (0.035, 0.032, 0.03, 1)
ROOT = (0.36, 0.25, 0.15, 1)
CLAY = (0.080, 0.090, 0.088, 1)
CLAY_LIGHT = (0.20, 0.21, 0.195, 1)


@dataclass(frozen=True)
class Finish:
    roughness: object
    strength: float
    density: float


def surface_grain(graph, rest, scale):
    coarse = graph.add("ShaderNodeTexNoise", {"Vector": rest, "Scale": scale, "Detail": 10.0, "Roughness": 0.68}).outputs[0]
    fine = graph.add("ShaderNodeTexNoise", {"Vector": rest, "Scale": scale * 9, "Detail": 6.0, "Roughness": 0.7}).outputs[0]
    return coarse, fine


def apply_finish(graph, colour, height, finish):
    bump = graph.add("ShaderNodeBump", {"Strength": finish.strength, "Distance": 0.03, "Height": height})
    shader = graph.add("ShaderNodeBsdfPrincipled", {"Base Color": colour, "Roughness": finish.roughness, "Normal": bump.outputs[0]})
    fade_into_water(graph, shader.outputs[0], finish.density)


def fossil_stone(density):
    material, graph = new_material("fossil_stone")
    coarse, fine = surface_grain(graph, graph.attribute("rest", "Vector"), 3.2)
    patches = graph.add("ShaderNodeMapRange", {0: coarse, 1: 0.36, 2: 0.66}).outputs[0]
    ringed = graph.math("MULTIPLY", patches, graph.math("ADD", graph.math("MULTIPLY", graph.attribute("shade", "Fac"), 0.55), 0.45))
    colour = graph.mix_colour(graph.attribute("dark", "Fac"), graph.mix_colour(ringed, BONE_DARK, BONE_LIGHT), (0.03, 0.015, 0.008, 1))
    apply_finish(graph, colour, graph.math("ADD", coarse, graph.math("MULTIPLY", fine, 0.5)), Finish(0.72, 0.55, density))
    return material


def tooth_enamel(density):
    material, graph = new_material("tooth")
    coarse, fine = surface_grain(graph, graph.attribute("rest", "Vector"), 5.0)
    enamel = graph.mix_colour(coarse, ENAMEL_DARK, ENAMEL)
    body = graph.mix_colour(graph.attribute("shade", "Fac"), enamel, graph.mix_colour(fine, BONE_DARK, ROOT))
    colour = graph.mix_colour(graph.math("MULTIPLY", graph.attribute("dark", "Fac"), 0.85), body, (0.02, 0.016, 0.014, 1))
    rough = graph.math("ADD", graph.math("MULTIPLY", graph.attribute("shade", "Fac"), 0.45), 0.24)
    apply_finish(graph, colour, graph.math("MULTIPLY", graph.math("ADD", coarse, fine), graph.math("ADD", graph.attribute("shade", "Fac"), 0.12)), Finish(rough, 0.5, density))
    return material


def clay_rock(density):
    material, graph = new_material("clay")
    coarse, fine = surface_grain(graph, graph.attribute("rest", "Vector"), 0.7)
    colour = graph.mix_colour(graph.math("MULTIPLY", coarse, fine), CLAY, CLAY_LIGHT)
    apply_finish(graph, colour, graph.math("ADD", coarse, graph.math("MULTIPLY", fine, 0.6)), Finish(0.92, 1.0, density))
    return material
