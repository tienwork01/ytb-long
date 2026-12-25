from look import chosen_look
from ocean.node_graph import new_material
from ocean.water import fade_into_water
from ocean.worn_skin import worn_colour, worn_normal, worn_roughness

BACK_COLOUR = (0.035, 0.055, 0.07, 1)
BELLY_COLOUR = (0.50, 0.55, 0.55, 1)
GROOVE_COLOUR = (0.008, 0.010, 0.012, 1)


def add_clock(graph):
    clock = graph.add("ShaderNodeValue", label="clock")
    return clock.outputs[0]


def set_clock(tree, seconds):
    for node in tree.nodes:
        if node.label == "clock":
            node.outputs[0].default_value = seconds


def caustic_light(graph, rest):
    clock = add_clock(graph)
    warp = graph.add("ShaderNodeTexNoise", {"Vector": rest, "Scale": 9.0, "Detail": 2.0}).outputs["Color"]
    swirled = graph.add("ShaderNodeVectorMath", {0: warp, 1: (0.11, 0.11, 0.11), 2: rest}, operation="MULTIPLY_ADD")
    ripples = graph.add("ShaderNodeTexVoronoi", {"Vector": swirled.outputs[0], "W": graph.math("MULTIPLY", clock, 0.45), "Scale": 26.0}, voronoi_dimensions="4D", feature="DISTANCE_TO_EDGE")
    bright = graph.math("EXPONENT", graph.math("MULTIPLY", ripples.outputs["Distance"], -11.0))
    normal = graph.add("ShaderNodeSeparateXYZ", {0: graph.add("ShaderNodeNewGeometry").outputs["Normal"]})
    facing_up = graph.add("ShaderNodeClamp", {0: normal.outputs["Z"]}).outputs[0]
    return graph.math("MULTIPLY", graph.math("MULTIPLY", bright, facing_up), 0.045 if chosen_look().natural else 0.05)


def skin_material(density):
    material, graph = new_material("skin")
    rest = graph.attribute("rest", "Vector")
    blotches = graph.add("ShaderNodeTexNoise", {"Vector": rest, "Scale": 14.0, "Detail": 7.0, "Roughness": 0.62}).outputs[0]
    pores = graph.add("ShaderNodeTexNoise", {"Vector": rest, "Scale": 420.0, "Detail": 3.0}).outputs[0]
    ragged = graph.math("ADD", graph.attribute("shade", "Fac"), graph.math("MULTIPLY", graph.math("SUBTRACT", blotches, 0.5), 0.35))
    shade = graph.add("ShaderNodeMapRange", {0: ragged, 1: 0.22, 2: 0.78}).outputs[0]
    back = graph.mix_colour(blotches, BACK_COLOUR, tuple(2.1 * channel for channel in BACK_COLOUR[:3]) + (1,))
    skin = graph.mix_colour(shade, BELLY_COLOUR, back)
    colour = graph.mix_colour(graph.attribute("dark", "Fac"), skin, GROOVE_COLOUR)
    bump = graph.add("ShaderNodeBump", {"Strength": 0.07, "Distance": 0.02, "Height": pores})
    light = caustic_light(graph, rest)
    roughness, normal = 0.58, bump.outputs[0]
    if chosen_look().natural:
        colour, roughness, normal = worn_colour(graph, rest, colour, 0.20), worn_roughness(graph, rest), worn_normal(graph, rest, 0.09)
    shader = graph.add("ShaderNodeBsdfPrincipled", {"Base Color": colour, "Roughness": roughness, "Normal": normal, "Emission Color": (0.30, 0.62, 0.70, 1), "Emission Strength": light})
    fade_into_water(graph, shader.outputs[0], density)
    return material


def eye_material(density):
    material, graph = new_material("eye")
    shader = graph.add("ShaderNodeBsdfPrincipled", {"Base Color": (0.002, 0.002, 0.003, 1), "Roughness": 0.06})
    fade_into_water(graph, shader.outputs[0], density)
    return material


def snow_material(density):
    material, graph = new_material("snow")
    shader = graph.add("ShaderNodeEmission", {"Color": (0.45, 0.72, 0.78, 1), "Strength": 0.55})
    fade_into_water(graph, shader.outputs[0], density)
    return material


def silhouette_material():
    material, graph = new_material("silhouette")
    white = graph.add("ShaderNodeEmission", {"Color": (1, 1, 1, 1)})
    graph.add("ShaderNodeOutputMaterial", {"Surface": white.outputs[0]})
    return material
