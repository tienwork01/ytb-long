from look import chosen_look
from ocean.materials import caustic_light
from ocean.node_graph import new_material
from ocean.water import fade_into_water
from ocean.worn_skin import worn_colour, worn_normal, worn_roughness

SLATE_BLUE = (0.040, 0.092, 0.130, 1)
PALE_MOTTLE = (0.165, 0.270, 0.325, 1)
BELLY_BLUE = (0.115, 0.190, 0.225, 1)
GROOVE_SHADOW = (0.012, 0.026, 0.036, 1)
MOUTH_LINING = (0.300, 0.120, 0.115, 1)
BALEEN_BLACK = (0.012, 0.014, 0.018, 1)
BALEEN_FRINGE = (0.170, 0.180, 0.180, 1)
KRILL_ORANGE = (0.900, 0.270, 0.110, 1)
GREY_SLATE = (0.036, 0.054, 0.066, 1)
GREY_MOTTLE = (0.135, 0.168, 0.182, 1)
GREY_BELLY = (0.120, 0.148, 0.158, 1)


def whale_skin_material(density):
    return worn_whale_skin(density) if chosen_look().natural else smooth_whale_skin(density)


def worn_whale_skin(density):
    material, graph = new_material("whale_skin")
    rest = graph.attribute("rest", "Vector")
    clouds = graph.add("ShaderNodeTexNoise", {"Vector": rest, "Scale": 48.0, "Detail": 3.0, "Roughness": 0.55, "Distortion": 0.5}).outputs[0]
    flecks = graph.add("ShaderNodeTexNoise", {"Vector": rest, "Scale": 130.0, "Detail": 6.0, "Roughness": 0.7}).outputs[0]
    pattern = graph.math("ADD", graph.math("MULTIPLY", clouds, 0.55), graph.math("MULTIPLY", flecks, 0.45))
    mottles = graph.add("ShaderNodeMapRange", {0: pattern, 1: 0.46, 2: 0.60}, interpolation_type="SMOOTHSTEP").outputs[0]
    base = graph.mix_colour(graph.attribute("shade", "Fac"), GREY_BELLY, GREY_SLATE)
    mottled = graph.mix_colour(graph.math("MULTIPLY", mottles, 0.70), base, GREY_MOTTLE)
    grooved = graph.mix_colour(graph.attribute("dark", "Fac"), worn_colour(graph, rest, mottled, 0.22), GROOVE_SHADOW)
    colour = graph.mix_colour(graph.attribute("lining", "Fac"), grooved, MOUTH_LINING)
    shader = graph.add("ShaderNodeBsdfPrincipled", {"Base Color": colour, "Roughness": worn_roughness(graph, rest), "Normal": worn_normal(graph, rest, 0.30), "Emission Color": (0.30, 0.62, 0.70, 1), "Emission Strength": caustic_light(graph, rest)})
    fade_into_water(graph, shader.outputs[0], density)
    return material


def smooth_whale_skin(density):
    material, graph = new_material("whale_skin")
    rest = graph.attribute("rest", "Vector")
    blotches = graph.add("ShaderNodeTexNoise", {"Vector": rest, "Scale": 55.0, "Detail": 6.0, "Roughness": 0.65}).outputs[0]
    mottles = graph.add("ShaderNodeMapRange", {0: blotches, 1: 0.46, 2: 0.64}).outputs[0]
    base = graph.mix_colour(graph.attribute("shade", "Fac"), BELLY_BLUE, SLATE_BLUE)
    mottled = graph.mix_colour(graph.math("MULTIPLY", mottles, 0.75), base, PALE_MOTTLE)
    grooved = graph.mix_colour(graph.attribute("dark", "Fac"), mottled, GROOVE_SHADOW)
    colour = graph.mix_colour(graph.attribute("lining", "Fac"), grooved, MOUTH_LINING)
    wrinkles = graph.add("ShaderNodeTexNoise", {"Vector": rest, "Scale": 260.0, "Detail": 5.0, "Roughness": 0.7}).outputs[0]
    bump = graph.add("ShaderNodeBump", {"Strength": 0.22, "Distance": 0.03, "Height": wrinkles})
    light = graph.math("MULTIPLY", caustic_light(graph, rest), 1.6)
    shader = graph.add("ShaderNodeBsdfPrincipled", {"Base Color": colour, "Roughness": 0.52, "Normal": bump.outputs[0], "Emission Color": (0.30, 0.62, 0.70, 1), "Emission Strength": light})
    fade_into_water(graph, shader.outputs[0], density)
    return material


def baleen_material(density):
    material, graph = new_material("baleen")
    colour = graph.mix_colour(graph.math("POWER", graph.attribute("shade", "Fac"), 3.0), BALEEN_BLACK, BALEEN_FRINGE)
    shader = graph.add("ShaderNodeBsdfPrincipled", {"Base Color": colour, "Roughness": 0.45})
    fade_into_water(graph, shader.outputs[0], density)
    return material


def krill_material(density):
    material, graph = new_material("krill")
    shader = graph.add("ShaderNodeBsdfPrincipled", {"Base Color": KRILL_ORANGE, "Roughness": 0.4, "Emission Color": KRILL_ORANGE, "Emission Strength": 0.28})
    fade_into_water(graph, shader.outputs[0], density)
    return material
