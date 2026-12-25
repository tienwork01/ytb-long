from ocean.contact import FOAM, torn_foam
from ocean.node_graph import new_material
from ocean.worn_skin import stretched, worn_colour, worn_normal

BACK_BROWN = (0.060, 0.050, 0.043, 1)
BELLY_BROWN = (0.120, 0.106, 0.094, 1)
WORN_PATCH = (0.155, 0.138, 0.122, 1)
PALE_LIP = (0.520, 0.480, 0.430, 1)
SLIT_BLACK = (0.006, 0.006, 0.007, 1)
FAR_HAZE = (0.62, 0.78, 0.86, 1)
GUESS_CYAN, DASH_CYAN = (0.36, 0.86, 1.0, 1), (0.0, 0.27, 0.66, 1)
HEAD_ENDS, WRINKLES_BEGIN = 0.27, 0.36
TAIL_BEGINS, FLUKES_BEGIN = 0.84, 0.92
FOAM_CLIMB = 0.16


def furrows(graph, rest):
    """The prune-like skin behind the head: long shallow furrows that wander along the flank."""
    settings = {"Vector": stretched(graph, rest, 17.0, 105.0), "Scale": 1.0, "Detail": 3.0, "Roughness": 0.55, "Distortion": 0.35}
    wander = graph.add("ShaderNodeTexNoise", settings).outputs[0]
    away = graph.math("ABSOLUTE", graph.math("SUBTRACT", wander, 0.5))
    folds = graph.math("SUBTRACT", 1.0, graph.math("MULTIPLY", away, 5.0))
    along = graph.add("ShaderNodeSeparateXYZ", {0: rest}).outputs["X"]
    behind_head = graph.add("ShaderNodeMapRange", {0: along, 1: HEAD_ENDS, 2: WRINKLES_BEGIN, 3: 0.10, 4: 1.0}, interpolation_type="SMOOTHSTEP").outputs[0]
    before_flukes = graph.add("ShaderNodeMapRange", {0: along, 1: TAIL_BEGINS, 2: FLUKES_BEGIN, 3: 1.0, 4: 0.15}, interpolation_type="SMOOTHSTEP").outputs[0]
    return graph.math("MULTIPLY", graph.math("MAXIMUM", folds, 0.0), graph.math("MULTIPLY", behind_head, before_flukes))


def lapped_by_water(graph, clouds, lapped):
    """How freshly the swell has washed the skin: darkest and shiniest at the waterline, gone half a metre up."""
    ragged = graph.math("ADD", lapped, graph.math("MULTIPLY", clouds, 0.5))
    return graph.add("ShaderNodeMapRange", {0: ragged, 1: 0.70, 2: 1.10}, interpolation_type="SMOOTHSTEP").outputs[0]


def skin_shader(graph):
    rest = graph.attribute("rest", "Vector")
    clouds = graph.add("ShaderNodeTexNoise", {"Vector": rest, "Scale": 15.0, "Detail": 7.0, "Roughness": 0.62, "Distortion": 0.6}).outputs[0]
    patches = graph.add("ShaderNodeMapRange", {0: clouds, 1: 0.44, 2: 0.68}, interpolation_type="SMOOTHSTEP").outputs[0]
    base = graph.mix_colour(graph.attribute("shade", "Fac"), BELLY_BROWN, BACK_BROWN)
    patched = graph.mix_colour(graph.math("MULTIPLY", patches, 0.65), base, WORN_PATCH)
    folds = furrows(graph, rest)
    creased = graph.mix_colour(graph.math("MULTIPLY", folds, 0.55), patched, SLIT_BLACK)
    lipped = graph.mix_colour(graph.attribute("pale", "Fac"), worn_colour(graph, rest, creased, 0.28), PALE_LIP)
    colour = graph.mix_colour(graph.attribute("dark", "Fac"), lipped, SLIT_BLACK)
    sunken = graph.math("MULTIPLY", folds, -1.0)
    wrinkled = graph.add("ShaderNodeBump", {"Strength": 0.45, "Distance": 0.05, "Height": sunken, "Normal": worn_normal(graph, rest, 0.22)}).outputs[0]
    worn = graph.add("ShaderNodeMapRange", {0: clouds, 1: 0.35, 2: 0.65, 3: 0.44, 4: 0.64}).outputs[0]
    lapped = graph.attribute("lapped", "Fac")
    washed = lapped_by_water(graph, clouds, lapped)
    wet = graph.math("SUBTRACT", worn, graph.math("MULTIPLY", washed, 0.05))
    soaked = graph.mix_colour(graph.math("ADD", 0.12, graph.math("MULTIPLY", washed, 0.55)), colour, SLIT_BLACK)
    along = graph.add("ShaderNodeSeparateXYZ", {0: rest}).outputs["X"]
    dulled = graph.add("ShaderNodeMapRange", {0: along, 1: TAIL_BEGINS, 2: FLUKES_BEGIN, 3: 1.0, 4: 0.3}, interpolation_type="SMOOTHSTEP").outputs[0]
    behind_head = graph.add("ShaderNodeMapRange", {0: along, 1: 0.20, 2: WRINKLES_BEGIN}, interpolation_type="SMOOTHSTEP").outputs[0]
    beads = graph.add("ShaderNodeMapRange", {0: clouds, 1: 0.40, 2: 0.62, 3: 0.75, 4: 0.15}).outputs[0]
    running = graph.math("MULTIPLY", dulled, graph.math("MAXIMUM", washed, beads))
    film = {
        "Specular IOR Level": graph.math("MULTIPLY", dulled, 0.4),
        "Coat Weight": graph.math("MULTIPLY", running, graph.math("ADD", 0.25, graph.math("MULTIPLY", behind_head, 0.75))),
        "Coat Roughness": graph.math("SUBTRACT", 0.42, graph.math("MULTIPLY", behind_head, 0.18)),
        "Coat Normal": wrinkled,
    }
    skin = graph.add("ShaderNodeBsdfPrincipled", {"Base Color": soaked, "Roughness": wet, "Normal": wrinkled, **film}).outputs[0]
    climb = graph.math("DIVIDE", graph.math("SUBTRACT", 1.0, lapped), FOAM_CLIMB)
    foam = graph.add("ShaderNodeBsdfDiffuse", {"Color": FOAM}).outputs[0]
    return graph.add("ShaderNodeMixShader", {0: torn_foam(graph, graph.math("MINIMUM", climb, 1.0)), 1: skin, 2: foam}).outputs[0]


def sperm_skin_material():
    material, graph = new_material("sperm_skin")
    graph.add("ShaderNodeOutputMaterial", {"Surface": skin_shader(graph)})
    return material


def presence_node(graph):
    return graph.add("ShaderNodeValue", label="presence").outputs[0]


def fade_from_clear(graph, presence, shader):
    clear = graph.add("ShaderNodeBsdfTransparent").outputs[0]
    shown = graph.add("ShaderNodeMixShader", {0: presence, 1: clear, 2: shader}).outputs[0]
    graph.add("ShaderNodeOutputMaterial", {"Surface": shown})


def supposed_skin_material(opacity):
    """A pale see-through wash for an animal nobody measured, thinning into sea haze towards its waterline.

    set_presence fades it in.
    """
    material, graph = new_material("supposed_skin")
    up = graph.add("ShaderNodeSeparateXYZ", {0: graph.add("ShaderNodeNewGeometry").outputs["Normal"]}).outputs["Z"]
    lit = graph.add("ShaderNodeMapRange", {0: up, 1: -0.2, 2: 0.9, 3: 0.35, 4: 1.05}).outputs[0]
    rest = graph.attribute("rest", "Vector")
    along = graph.add("ShaderNodeVectorMath", {0: rest, 1: (22.0, 0.0, 60.0)}, operation="MULTIPLY").outputs[0]
    uneven = graph.math("MULTIPLY", graph.add("ShaderNodeTexNoise", {"Vector": along, "Scale": 1.0, "Detail": 3.0}).outputs[0], 0.35)
    clear_of_haze = graph.math("ADD", graph.attribute("shade", "Fac"), graph.math("SUBTRACT", uneven, 0.17))
    solid = graph.add("ShaderNodeMapRange", {0: clear_of_haze, 1: 0.0, 2: 0.65, 3: 0.65, 4: 1.0}, interpolation_type="SMOOTHSTEP").outputs[0]
    glow = graph.add("ShaderNodeEmission", {"Color": graph.mix_colour(solid, FAR_HAZE, GUESS_CYAN), "Strength": lit}).outputs[0]
    fade_from_clear(graph, graph.math("MULTIPLY", presence_node(graph), graph.math("MULTIPLY", solid, opacity)), glow)
    material.surface_render_method, material.use_transparency_overlap = "BLENDED", False
    return material


def dash_material():
    material, graph = new_material("dashes")
    glow = graph.add("ShaderNodeEmission", {"Color": DASH_CYAN, "Strength": 1.0}).outputs[0]
    fade_from_clear(graph, presence_node(graph), glow)
    material.surface_render_method = "BLENDED"
    return material


def set_presence(material, presence):
    for node in material.node_tree.nodes:
        if node.label == "presence":
            node.outputs[0].default_value = presence
