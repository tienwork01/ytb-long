import bpy

from look import chosen_look
from ocean.deep_water import deep_water_world, fade_by_wavelength
from ocean.node_graph import NodeGraph

WATER_DEEP = (0.0012, 0.010, 0.026, 1)
WATER_LIT = (0.012, 0.13, 0.23, 1)


def water_colour(graph):
    window = graph.add("ShaderNodeTexCoord").outputs["Window"]
    axes = graph.add("ShaderNodeSeparateXYZ", {0: window})
    height = graph.math("POWER", axes.outputs["Y"], 1.6)
    slanted = graph.math("ADD", graph.math("MULTIPLY", axes.outputs["X"], 7.0), graph.math("MULTIPLY", axes.outputs["Y"], 1.8))
    shafts = graph.add("ShaderNodeTexNoise", {"W": slanted, "Scale": 1.0, "Detail": 1.5}, noise_dimensions="1D").outputs[0]
    shaft_light = graph.math("MULTIPLY", graph.math("POWER", shafts, 3.0), graph.math("MULTIPLY", height, 1.5))
    lit = graph.math("ADD", graph.math("MULTIPLY", height, 0.75), shaft_light)
    return graph.mix_colour(lit, WATER_DEEP, WATER_LIT)


def fade_into_water(graph, shader, density):
    fade = fade_by_wavelength if chosen_look().natural else fade_into_screen_water
    fade(graph, shader, density)


def fade_into_screen_water(graph, shader, density):
    distance = graph.add("ShaderNodeCameraData").outputs["View Distance"]
    clarity = graph.math("EXPONENT", graph.math("MULTIPLY", distance, -density))
    water = graph.add("ShaderNodeEmission", {"Color": water_colour(graph)}).outputs[0]
    mixed = graph.add("ShaderNodeMixShader", {0: clarity, 1: water, 2: shader})
    graph.add("ShaderNodeOutputMaterial", {"Surface": mixed.outputs[0]})


def water_world():
    return deep_water_world() if chosen_look().natural else screen_water_world()


def screen_water_world():
    world = bpy.data.worlds.new("water")
    world.use_nodes = True
    graph = NodeGraph(world.node_tree)
    ambient = graph.add("ShaderNodeBackground", {"Color": (0.03, 0.16, 0.24, 1), "Strength": 0.9})
    visible = graph.add("ShaderNodeBackground", {"Color": water_colour(graph)})
    from_camera = graph.add("ShaderNodeLightPath").outputs["Is Camera Ray"]
    mixed = graph.add("ShaderNodeMixShader", {0: from_camera, 1: ambient.outputs[0], 2: visible.outputs[0]})
    graph.add("ShaderNodeOutputWorld", {"Surface": mixed.outputs[0]})
    return world
