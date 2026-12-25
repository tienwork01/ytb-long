from look import chosen_look
from ocean.materials import caustic_light
from ocean.node_graph import new_material

RIM_COLOUR = (0.16, 0.62, 0.80, 1)
BACK_COLOUR = (0.020, 0.075, 0.110, 1)
BELLY_COLOUR = (0.42, 0.56, 0.60, 1)
DIM_BELLY_COLOUR = (0.10, 0.19, 0.22, 1)
CARTILAGE_COLOUR = (0.13, 0.36, 0.45, 1)
ENAMEL_COLOUR = (0.78, 0.80, 0.74, 1)
FOSSIL_COLOUR = (0.74, 0.43, 0.138, 1)
FOSSIL_SHADOW = (0.26, 0.13, 0.04, 1)


def ghost_material(body_opacity):
    material, graph = new_material("ghost")
    rest = graph.attribute("rest", "Vector")
    blotches = graph.add("ShaderNodeTexNoise", {"Vector": rest, "Scale": 16.0, "Detail": 7.0, "Roughness": 0.62}).outputs[0]
    skin = graph.mix_colour(graph.attribute("shade", "Fac"), DIM_BELLY_COLOUR if chosen_look().natural else BELLY_COLOUR, BACK_COLOUR)
    scars = graph.add("ShaderNodeTexNoise", {"Vector": rest, "Scale": 5.0, "Detail": 12.0, "Roughness": 0.75, "Distortion": 1.4}).outputs[0]
    patches = graph.add("ShaderNodeMapRange", {0: graph.math("MULTIPLY", graph.math("ADD", blotches, scars), 0.5), 1: 0.38, 2: 0.62}).outputs[0]
    mottled = graph.mix_colour(graph.math("MULTIPLY", patches, 0.6), skin, (0.045, 0.13, 0.17, 1))
    grooved = graph.mix_colour(graph.attribute("dark", "Fac"), mottled, (0.004, 0.012, 0.018, 1))
    facing = graph.add("ShaderNodeLayerWeight", {"Blend": 0.32}).outputs["Facing"]
    rim = graph.math("POWER", facing, 2.2)
    surface = {"Base Color": grooved, "Roughness": 0.45}
    shader = graph.add("ShaderNodeBsdfPrincipled", {**surface, "Emission Color": RIM_COLOUR, "Emission Strength": graph.math("ADD", graph.math("MULTIPLY", rim, 0.40), graph.math("MULTIPLY", caustic_light(graph, rest), 5.0))})
    textured = graph.math("ADD", body_opacity, graph.math("MULTIPLY", graph.math("SUBTRACT", patches, 0.5), 0.16))
    covered = graph.math("MAXIMUM", graph.math("ADD", graph.math("MULTIPLY", rim, 0.7), textured), graph.math("MULTIPLY", graph.attribute("dark", "Fac"), 0.9))
    opacity = graph.math("MULTIPLY", covered, graph.math("ADD", 1.0, graph.math("MINIMUM", graph.attribute("dark", "Fac"), 0.0)))
    clear = graph.add("ShaderNodeBsdfTransparent").outputs[0]
    mixed = graph.add("ShaderNodeMixShader", {0: graph.math("MINIMUM", opacity, 1.0), 1: clear, 2: shader.outputs[0]})
    graph.add("ShaderNodeOutputMaterial", {"Surface": mixed.outputs[0]})
    material.surface_render_method = "BLENDED"
    material.use_backface_culling = True
    return material


def cartilage_material():
    material, graph = new_material("cartilage")
    facing = graph.add("ShaderNodeLayerWeight", {"Blend": 0.4}).outputs["Facing"]
    shader = graph.add("ShaderNodeBsdfPrincipled", {"Base Color": CARTILAGE_COLOUR, "Roughness": 0.6, "Emission Color": RIM_COLOUR, "Emission Strength": graph.math("MULTIPLY", facing, 0.30)})
    graph.add("ShaderNodeOutputMaterial", {"Surface": shader.outputs[0]})
    return material


def enamel_material():
    material, graph = new_material("enamel")
    shader = graph.add("ShaderNodeBsdfPrincipled", {"Base Color": ENAMEL_COLOUR, "Roughness": 0.22})
    graph.add("ShaderNodeOutputMaterial", {"Surface": shader.outputs[0]})
    return material


def fossil_material(glow):
    material, graph = new_material("fossil")
    rest = graph.attribute("rest", "Vector")
    grain = graph.add("ShaderNodeTexNoise", {"Vector": rest, "Scale": 90.0, "Detail": 9.0, "Roughness": 0.7}).outputs[0]
    raised = graph.math("POWER", graph.attribute("shade", "Fac"), 4.0)
    patches = graph.add("ShaderNodeMapRange", {0: grain, 1: 0.32, 2: 0.60}).outputs[0]
    stained = graph.mix_colour(graph.math("MULTIPLY", patches, raised), FOSSIL_SHADOW, FOSSIL_COLOUR)
    bump = graph.add("ShaderNodeBump", {"Strength": 0.6, "Distance": 0.02, "Height": grain})
    shader = graph.add("ShaderNodeBsdfPrincipled", {"Base Color": stained, "Roughness": 0.7, "Normal": bump.outputs[0], "Emission Color": stained, "Emission Strength": glow})
    graph.add("ShaderNodeOutputMaterial", {"Surface": shader.outputs[0]})
    return material
