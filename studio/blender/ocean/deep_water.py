import math

import bpy

from ocean.node_graph import NodeGraph, new_material

ABSORPTION = (0.040, 0.021, 0.018)
USUAL_DENSITY = 0.02
ABYSS = (0.0008, 0.006, 0.016, 1)
OPEN_WATER = (0.005, 0.060, 0.115, 1)
SUNLIT = (0.045, 0.360, 0.480, 1)
BEAM_COLOUR = (0.22, 0.72, 0.80, 1)
BEAM_SHEETS = ((4.0, 0.05), (10.0, 0.065), (18.0, 0.07))
CURRENT = 1.1


def colour_by_height(graph, upward):
    lower = graph.add("ShaderNodeMapRange", {0: upward, 1: -0.75, 2: 0.10}, interpolation_type="SMOOTHSTEP").outputs[0]
    upper = graph.add("ShaderNodeMapRange", {0: upward, 1: 0.02, 2: 0.85}, interpolation_type="SMOOTHSTEP").outputs[0]
    return graph.mix_colour(upper, graph.mix_colour(lower, ABYSS, OPEN_WATER), SUNLIT)


def view_height(graph):
    incoming = graph.add("ShaderNodeNewGeometry").outputs["Incoming"]
    return graph.math("MULTIPLY", graph.add("ShaderNodeSeparateXYZ", {0: incoming}).outputs["Z"], -1.0)


def fade_by_wavelength(graph, shader, density):
    distance = graph.add("ShaderNodeCameraData").outputs["View Distance"]
    lit = graph.add("ShaderNodeSeparateColor", {0: graph.add("ShaderNodeShaderToRGB", {0: shader}).outputs[0]})
    veil = graph.add("ShaderNodeSeparateColor", {0: colour_by_height(graph, view_height(graph))})
    channels = {}
    for index, rate in enumerate(ABSORPTION):
        clarity = graph.math("EXPONENT", graph.math("MULTIPLY", distance, -rate * density / USUAL_DENSITY))
        seen = graph.math("MULTIPLY", lit.outputs[index], clarity)
        haze = graph.math("MULTIPLY", veil.outputs[index], graph.math("SUBTRACT", 1.0, clarity))
        channels[index] = graph.math("ADD", seen, haze)
    colour = graph.add("ShaderNodeCombineColor", channels).outputs[0]
    glow = graph.add("ShaderNodeEmission", {"Color": colour}).outputs[0]
    graph.add("ShaderNodeOutputMaterial", {"Surface": glow})


def deep_water_world():
    world = bpy.data.worlds.new("deep_water")
    world.use_nodes = True
    graph = NodeGraph(world.node_tree)
    direction = graph.add("ShaderNodeTexCoord").outputs["Generated"]
    upward = graph.add("ShaderNodeSeparateXYZ", {0: direction}).outputs["Z"]
    background = graph.add("ShaderNodeBackground", {"Color": colour_by_height(graph, upward), "Strength": 1.0})
    graph.add("ShaderNodeOutputWorld", {"Surface": background.outputs[0]})
    return world


def beam_material(strength, seed, current):
    material, graph = new_material("beams")
    material.surface_render_method = "BLENDED"
    position = graph.add("ShaderNodeSeparateXYZ", {0: graph.add("ShaderNodeNewGeometry").outputs["Position"]})
    clock = graph.add("ShaderNodeValue", label="clock").outputs[0]
    streamed = graph.math("SUBTRACT", position.outputs["X"], graph.math("MULTIPLY", clock, current))
    slanted = graph.math("ADD", graph.math("MULTIPLY", streamed, 0.34), graph.math("MULTIPLY", position.outputs["Z"], 0.10))
    shimmer = graph.math("MULTIPLY", clock, 0.16)
    place_in_noise = graph.add("ShaderNodeCombineXYZ", {0: slanted, 1: shimmer, 2: seed}).outputs[0]
    noise = graph.add("ShaderNodeTexNoise", {"Vector": place_in_noise, "Scale": 1.0, "Detail": 2.5}).outputs[0]
    shafts = graph.add("ShaderNodeMapRange", {0: noise, 1: 0.50, 2: 0.80}, interpolation_type="SMOOTHSTEP").outputs[0]
    height = graph.add("ShaderNodeMapRange", {0: position.outputs["Z"], 1: -7.0, 2: 12.0}, interpolation_type="SMOOTHSTEP").outputs[0]
    brightness = graph.math("MULTIPLY", graph.math("MULTIPLY", shafts, height), strength)
    glow = graph.add("ShaderNodeEmission", {"Color": BEAM_COLOUR, "Strength": brightness})
    clear = graph.add("ShaderNodeBsdfTransparent")
    both = graph.add("ShaderNodeAddShader", {0: glow.outputs[0], 1: clear.outputs[0]})
    graph.add("ShaderNodeOutputMaterial", {"Surface": both.outputs[0]})
    return material


def add_beams(current):
    for number, (depth, strength) in enumerate(BEAM_SHEETS):
        bpy.ops.mesh.primitive_plane_add(size=1, location=(0, depth, 4), rotation=(math.radians(90), 0, 0))
        sheet = bpy.context.object
        sheet.scale = (110, 60, 1)
        sheet.data.materials.append(beam_material(strength, 7.3 * number, current))
        sheet.visible_shadow = False
