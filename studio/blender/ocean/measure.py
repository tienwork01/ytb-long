import bpy

from ocean.scene import link_object
from ocean.node_graph import new_material

BAR_WIDTH = 0.07
CAP_WIDTH = 0.7


def bar_material():
    material, graph = new_material("measure")
    glow = graph.add("ShaderNodeEmission", {"Color": (0.88, 0.92, 0.94, 1), "Strength": 1.0})
    graph.add("ShaderNodeOutputMaterial", {"Surface": glow.outputs[0]})
    return material


def add_box(material, size, location, parent):
    bpy.ops.mesh.primitive_cube_add(size=1)
    box = bpy.context.object
    box.scale, box.location, box.parent = size, location, parent
    box.data.materials.append(material)


def add_depth_bar(material, height, location):
    holder = link_object("depth_bar", None)
    holder.location = location
    add_box(material, (BAR_WIDTH, BAR_WIDTH, height), (0, 0, 0), holder)
    for end in (-0.5, 0.5):
        add_box(material, (CAP_WIDTH, BAR_WIDTH, BAR_WIDTH), (0, 0, end * height), holder)
    return holder


def grow_depth_bar(holder, progress):
    holder.scale = (1, 1, max(progress, 0.0001))
    for part in holder.children:
        part.hide_render = progress <= 0
