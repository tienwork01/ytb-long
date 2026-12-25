import bpy
import numpy as np

from creature.surface import grid_faces
from ocean.node_graph import new_material
from ocean.scene import link_object

HALF_SPAN, BELOW_EYE = 1.6, 0.53
FAR_EDGE, WIDTH, THICKNESS, SKEW = 3.0, 0.24, 0.11, 0.035
CORNER, EDGE_POINTS = 5.0, 64
DARK_GRAIN, WORN_GRAIN = (0.010, 0.006, 0.004, 1), (0.190, 0.120, 0.070, 1)
SEAM, SEAM_WIDTH = 0.27, 0.011


def weathered_wood():
    material, graph = new_material("weathered_wood")
    place = graph.add("ShaderNodeTexCoord").outputs["Object"]
    drawn_out = graph.add("ShaderNodeVectorMath", {0: place, 1: (1.6, 17.0, 17.0)}, operation="MULTIPLY").outputs[0]
    grain = graph.add("ShaderNodeTexNoise", {"Vector": drawn_out, "Scale": 1.0, "Detail": 6.0, "Roughness": 0.6}).outputs[0]
    worn = graph.add("ShaderNodeMapRange", {0: grain, 1: 0.38, 2: 0.62}).outputs[0]
    along = graph.add("ShaderNodeSeparateXYZ", {0: place}).outputs["X"]
    seam = graph.math("LESS_THAN", graph.math("ABSOLUTE", graph.math("SUBTRACT", along, SEAM)), 0.5 * SEAM_WIDTH)
    timber = graph.mix_colour(seam, graph.mix_colour(worn, DARK_GRAIN, WORN_GRAIN), DARK_GRAIN)
    surface = {"Base Color": timber, "Roughness": 0.6}
    graph.add("ShaderNodeOutputMaterial", {"Surface": graph.add("ShaderNodeBsdfPrincipled", surface).outputs[0]})
    return material


class ShipRail:
    """The top of the bulwark in front of the onlooker, a hint of the deck at the bottom of the picture."""

    def __init__(self):
        turn = np.linspace(0, 2 * np.pi, EDGE_POINTS, endpoint=False)
        across, up = (np.sign(wave) * np.abs(wave) ** (2 / CORNER) for wave in (np.cos(turn), np.sin(turn)))
        ring = np.stack([np.zeros(EDGE_POINTS), 0.5 * WIDTH * across, 0.5 * THICKNESS * (up - 1)], axis=1)
        ends = np.array([[-HALF_SPAN, 0, 0], [HALF_SPAN, 0, 0]])
        mesh = bpy.data.meshes.new("rail")
        mesh.from_pydata((ends[:, None] + ring).reshape(-1, 3).tolist(), [], grid_faces(2, EDGE_POINTS, wrap=True).tolist())
        mesh.shade_smooth()
        mesh.materials.append(weathered_wood())
        self.rail = link_object("rail", mesh)
        self.rail.rotation_euler.z = SKEW

    def follow(self, eye):
        """The onlooker sways with the ship, so the rail keeps its place in front of the eye."""
        self.rail.location = (eye[0], eye[1] + FAR_EDGE - 0.5 * WIDTH, eye[2] - BELOW_EYE)
