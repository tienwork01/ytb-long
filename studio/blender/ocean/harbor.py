import bpy
import numpy as np
from mathutils import Vector

from ocean.node_graph import NodeGraph, new_material

SKY_BANDS = ((0.0, (1.00, 0.36, 0.08, 1)), (0.10, (0.95, 0.24, 0.09, 1)), (0.26, (0.42, 0.13, 0.17, 1)), (0.50, (0.07, 0.08, 0.17, 1)), (1.0, (0.015, 0.035, 0.09, 1)))
SUN_DIRECTION = (-0.42, 0.90, 0.07)


def sunset_world():
    world = bpy.data.worlds.new("sunset")
    world.use_nodes = True
    graph = NodeGraph(world.node_tree)
    direction = graph.add("ShaderNodeTexCoord").outputs["Generated"]
    height = graph.add("ShaderNodeSeparateXYZ", {0: direction}).outputs["Z"]
    ramp = graph.add("ShaderNodeValToRGB", {0: height})
    stops = ramp.color_ramp.elements
    while len(stops) < len(SKY_BANDS):
        stops.new(0.5)
    for stop, (position, colour) in zip(stops, SKY_BANDS):
        stop.position, stop.color = position, colour
    towards_sun = graph.add("ShaderNodeVectorMath", {0: direction, 1: Vector(SUN_DIRECTION).normalized()}, operation="DOT_PRODUCT").outputs["Value"]
    glow = graph.math("POWER", graph.math("MAXIMUM", towards_sun, 0.0), 90.0)
    lit = graph.mix_colour(graph.math("MULTIPLY", glow, 0.85), ramp.outputs[0], (1.6, 0.95, 0.42, 1))
    background = graph.add("ShaderNodeBackground", {"Color": lit, "Strength": 0.80})
    graph.add("ShaderNodeOutputWorld", {"Surface": background.outputs[0]})
    return world


def churned_foam(graph, position, centre, reach):
    axes = graph.add("ShaderNodeSeparateXYZ", {0: position})
    offsets = [graph.math("DIVIDE", graph.math("SUBTRACT", axes.outputs[axis], middle), size) for axis, middle, size in zip("XY", centre, reach)]
    distance = graph.math("SQRT", graph.math("ADD", graph.math("POWER", graph.math("ABSOLUTE", offsets[0]), 2.0), graph.math("POWER", graph.math("ABSOLUTE", offsets[1]), 2.0)))
    froth = graph.add("ShaderNodeTexNoise", {"Vector": position, "Scale": 3.2, "Detail": 9.0, "Roughness": 0.72, "Distortion": 0.8}).outputs[0]
    fading = graph.add("ShaderNodeMapRange", {0: distance, 1: 0.70, 2: 1.45, 3: 0.34, 4: -0.25}).outputs[0]
    return graph.add("ShaderNodeMapRange", {0: graph.math("ADD", froth, fading), 1: 0.56, 2: 0.70}).outputs[0]


def add_harbor_water(foam_centre, foam_reach):
    material, graph = new_material("harbor_water")
    position = graph.add("ShaderNodeNewGeometry").outputs["Position"]
    waves = graph.add("ShaderNodeTexNoise", {"Vector": position, "Scale": 1.1, "Detail": 6.0, "Roughness": 0.55}).outputs[0]
    bump = graph.add("ShaderNodeBump", {"Strength": 0.55, "Distance": 0.35, "Height": waves})
    foam = churned_foam(graph, position, foam_centre, foam_reach)
    colour = graph.mix_colour(foam, (0.006, 0.022, 0.034, 1), (0.80, 0.80, 0.78, 1))
    shader = graph.add("ShaderNodeBsdfPrincipled", {"Base Color": colour, "Roughness": graph.math("ADD", 0.10, graph.math("MULTIPLY", foam, 0.7)), "Normal": bump.outputs[0]})
    graph.add("ShaderNodeOutputMaterial", {"Surface": shader.outputs[0]})
    bpy.ops.mesh.primitive_plane_add(size=900)
    bpy.context.object.data.materials.append(material)


def plain_material(name, colour, roughness=0.7):
    material, graph = new_material(name)
    shader = graph.add("ShaderNodeBsdfPrincipled", {"Base Color": colour, "Roughness": roughness})
    graph.add("ShaderNodeOutputMaterial", {"Surface": shader.outputs[0]})
    return material


def add_beam(start, end, radius, material):
    start, end = Vector(start), Vector(end)
    bpy.ops.mesh.primitive_cylinder_add(radius=radius, depth=(end - start).length, location=(start + end) / 2, rotation=(end - start).to_track_quat("Z", "Y").to_euler())
    bpy.context.object.data.materials.append(material)


def add_lattice_jib(foot, tip, material, panels=14):
    foot, tip = np.asarray(foot, dtype=float), np.asarray(tip, dtype=float)
    along = (tip - foot) / np.linalg.norm(tip - foot)
    across = np.cross(along, (0, 1, 0))
    corners = [across * 0.55 + np.array([0, 0.45, 0]), across * 0.55 - np.array([0, 0.45, 0]), -across * 0.55 - np.array([0, 0.45, 0]), -across * 0.55 + np.array([0, 0.45, 0])]
    rungs = [foot + (tip - foot) * share for share in np.linspace(0, 1, panels + 1)]
    for number, corner in enumerate(corners):
        add_beam(foot + corner, tip + corner, 0.07, material)
        following = corners[(number + 1) % 4]
        for lower, upper in zip(rungs, rungs[1:]):
            add_beam(lower + corner, upper + following, 0.035, material)
