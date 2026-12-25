import bpy


class NodeGraph:
    def __init__(self, tree):
        self.tree = tree
        tree.nodes.clear()

    def add(self, kind, inputs=None, **settings):
        node = self.tree.nodes.new(kind)
        for name, value in settings.items():
            setattr(node, name, value)
        for key, value in (inputs or {}).items():
            self.feed(node.inputs[key], value)
        return node

    def feed(self, socket, value):
        if isinstance(value, bpy.types.NodeSocket):
            self.tree.links.new(value, socket)
        else:
            socket.default_value = value

    def math(self, operation, first, second=0.0):
        return self.add("ShaderNodeMath", {0: first, 1: second}, operation=operation).outputs[0]

    def mix_colour(self, factor, first, second):
        node = self.add("ShaderNodeMix", data_type="RGBA")
        colour_inputs = [socket for socket in node.inputs if socket.type == "RGBA"]
        self.feed(node.inputs[0], factor)
        self.feed(colour_inputs[0], first)
        self.feed(colour_inputs[1], second)
        return next(socket for socket in node.outputs if socket.type == "RGBA")

    def attribute(self, name, output):
        return self.add("ShaderNodeAttribute", attribute_name=name).outputs[output]


def new_material(name):
    material = bpy.data.materials.new(name)
    material.use_nodes = True
    return material, NodeGraph(material.node_tree)
