SCAR_COLOUR = (0.30, 0.34, 0.35, 1)


def stretched(graph, rest, along, across):
    return graph.add("ShaderNodeVectorMath", {0: rest, 1: (along, across, across)}, operation="MULTIPLY").outputs[0]


def scratches(graph, rest):
    field = graph.add("ShaderNodeTexNoise", {"Vector": stretched(graph, rest, 4.0, 22.0), "Scale": 1.0, "Detail": 1.0, "Distortion": 0.1}).outputs[0]
    off_the_line = graph.math("ABSOLUTE", graph.math("SUBTRACT", field, 0.5))
    lines = graph.add("ShaderNodeMapRange", {0: off_the_line, 1: 0.004, 2: 0.0, 3: 0.0, 4: 1.0}).outputs[0]
    where = graph.add("ShaderNodeTexNoise", {"Vector": rest, "Scale": 19.0, "Detail": 2.0}).outputs[0]
    return graph.math("MULTIPLY", lines, graph.add("ShaderNodeMapRange", {0: where, 1: 0.52, 2: 0.62}).outputs[0])


def bite_marks(graph, rest):
    cells = graph.add("ShaderNodeTexVoronoi", {"Vector": rest, "Scale": 60.0})
    chance = graph.add("ShaderNodeSeparateColor", {0: cells.outputs["Color"]}).outputs[0]
    chosen = graph.math("GREATER_THAN", chance, 0.86)
    spots = graph.add("ShaderNodeMapRange", {0: cells.outputs["Distance"], 1: 0.17, 2: 0.08, 3: 0.0, 4: 1.0}).outputs[0]
    return graph.math("MULTIPLY", spots, chosen)


def worn_colour(graph, rest, colour, amount):
    marks = graph.math("MAXIMUM", scratches(graph, rest), graph.math("MULTIPLY", bite_marks(graph, rest), 0.7))
    grime = graph.add("ShaderNodeTexNoise", {"Vector": rest, "Scale": 150.0, "Detail": 8.0, "Roughness": 0.72}).outputs[0]
    speckled = graph.mix_colour(graph.add("ShaderNodeMapRange", {0: grime, 1: 0.35, 2: 0.70, 3: 0.20, 4: 0.0}).outputs[0], colour, (0.010, 0.016, 0.020, 1))
    return graph.mix_colour(graph.math("MULTIPLY", marks, amount), speckled, SCAR_COLOUR)


def seamless_normal(graph, rest):
    own = graph.add("ShaderNodeNewGeometry").outputs["Normal"]
    outward = graph.add("ShaderNodeVectorMath", {0: stretched(graph, rest, 0.0, 1.0)}, operation="NORMALIZE").outputs[0]
    at_root = graph.add("ShaderNodeClamp", {0: graph.math("MULTIPLY", graph.attribute("dark", "Fac"), -1.0)}).outputs[0]
    kept = graph.add("ShaderNodeVectorMath", {0: own, 3: graph.math("SUBTRACT", 1.0, at_root)}, operation="SCALE").outputs[0]
    borrowed = graph.add("ShaderNodeVectorMath", {0: outward, 3: at_root}, operation="SCALE").outputs[0]
    both = graph.add("ShaderNodeVectorMath", {0: kept, 1: borrowed}, operation="ADD").outputs[0]
    return graph.add("ShaderNodeVectorMath", {0: both}, operation="NORMALIZE").outputs[0]


def worn_normal(graph, rest, strength):
    creases = graph.add("ShaderNodeTexNoise", {"Vector": stretched(graph, rest, 45.0, 190.0), "Scale": 1.0, "Detail": 5.0, "Roughness": 0.6, "Distortion": 0.4}).outputs[0]
    dents = graph.add("ShaderNodeTexNoise", {"Vector": rest, "Scale": 34.0, "Detail": 3.0}).outputs[0]
    height = graph.math("ADD", creases, graph.math("MULTIPLY", dents, 1.6))
    return graph.add("ShaderNodeBump", {"Strength": strength, "Distance": 0.05, "Height": height, "Normal": seamless_normal(graph, rest)}).outputs[0]


def worn_roughness(graph, rest):
    patches = graph.add("ShaderNodeTexNoise", {"Vector": rest, "Scale": 28.0, "Detail": 6.0}).outputs[0]
    return graph.add("ShaderNodeMapRange", {0: patches, 1: 0.3, 2: 0.7, 3: 0.55, 4: 0.85}).outputs[0]
