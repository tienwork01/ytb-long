import bpy

SAMPLES_WHILE_FADING = 64
BURIED_ROOT_LEAD = 6.0


def shader_mix_before_output(material):
    output = next(node for node in material.node_tree.nodes if node.type == "OUTPUT_MATERIAL")
    return output.inputs["Surface"].links[0].from_node


def scaled_opacity(material):
    tree = material.node_tree
    opacity = shader_mix_before_output(material).inputs[0]
    share = tree.nodes.new("ShaderNodeMath")
    share.operation = "MULTIPLY"
    tree.links.new(opacity.links[0].from_socket, share.inputs[0])
    tree.links.new(share.outputs[0], opacity)
    return share.inputs[1]


def early_root_clearing(skin, skin_gone):
    nodes, links = skin.node_tree.nodes, skin.node_tree.links
    dark = nodes.new("ShaderNodeAttribute")
    dark.attribute_name = "dark"
    root = nodes.new("ShaderNodeMapRange")
    root.inputs["From Min"].default_value = 0.0
    root.inputs["From Max"].default_value = -1.0
    links.new(dark.outputs["Fac"], root.inputs["Value"])
    cleared = nodes.new("ShaderNodeMath")
    cleared.operation = "MULTIPLY_ADD"
    cleared.use_clamp = True
    links.new(root.outputs[0], cleared.inputs[0])
    links.new(cleared.outputs[0], skin_gone)
    return cleared.inputs[1], cleared.inputs[2]


class CrossFade:
    def __init__(self, skin, skin_gone, ghost):
        self.skin = skin
        self.root_gone, self.skin_gone = early_root_clearing(skin, skin_gone)
        self.ghost_share = scaled_opacity(ghost)
        self.resting_samples = bpy.context.scene.eevee.taa_render_samples

    def show(self, gone):
        self.skin.surface_render_method = "DITHERED"
        self.skin_gone.default_value = gone
        self.root_gone.default_value = min(1.0, BURIED_ROOT_LEAD * gone)
        self.ghost_share.default_value = gone
        fading = 0 < gone < 1
        bpy.context.scene.eevee.taa_render_samples = SAMPLES_WHILE_FADING if fading else self.resting_samples
