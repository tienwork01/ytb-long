import bpy
import numpy as np

from creature.surface import grid_faces, smoothstep
from ocean.materials import add_clock
from ocean.node_graph import NodeGraph, new_material
from ocean.scene import link_object

GRAVITY = 9.81
WAVE_COUNT, SHORTEST, LONGEST = 76, 0.9, 34.0
WAVE_HEIGHT, WIND_HEADING, WIND_SPREAD = 0.52, 0.55, 0.62
CHOP = 0.75
CELL, CLEAR_DEPTH, OUT_OF_SIGHT = 0.22, 0.28, -2.0
WASH_DEPTH, WASH_PASSES = 0.30, 5
FOAM = (0.62, 0.67, 0.70, 1)
COLUMNS, ROWS = 760, 620
STEEPEST_VIEW, SHALLOWEST_VIEW = 12.5, 0.012
SEA_DEEP, SKIN_BELOW = (0.004, 0.017, 0.023, 1), (0.050, 0.052, 0.050, 1)
HORIZON_HAZE = (0.47, 0.57, 0.64, 1)
DISTANT_TROUGH, DISTANT_CREST = (0.150, 0.215, 0.270, 1), (0.330, 0.400, 0.450, 1)
UPPER_SKY = (0.13, 0.27, 0.47, 1)
CLOUD_WHITE = (0.80, 0.83, 0.86, 1)
RIPPLES = ((0.55, 0.45, 0.16), (2.1, 0.8, 0.045), (7.5, 1.5, 0.010))


class Waves:
    """A calm wind sea at fixed points: every wave is worked out once, then only turned in time."""

    def __init__(self, x, y, finest, seed=18):
        generator = np.random.default_rng(seed)
        lengths = np.geomspace(SHORTEST, LONGEST, WAVE_COUNT) * generator.uniform(0.96, 1.04, WAVE_COUNT)
        heading = WIND_HEADING + WIND_SPREAD * generator.normal(size=WAVE_COUNT)
        number = 2 * np.pi / lengths
        self.speed, self.toward = np.sqrt(GRAVITY * number), np.stack([np.cos(heading), np.sin(heading)])
        size = lengths**1.05 * np.exp(-((lengths / 21.0) ** 3))
        self.size = size * WAVE_HEIGHT / 4 / np.sqrt(np.sum(size**2) / 2)
        self.start = generator.uniform(0, 2 * np.pi, WAVE_COUNT)
        phase = (np.outer(x, self.toward[0]) + np.outer(y, self.toward[1])) * number
        kept = smoothstep(2.5, 5.0, lengths / np.asarray(finest)[:, None])
        self.basis = np.concatenate([np.cos(phase) * kept, np.sin(phase) * kept], axis=1).astype(np.float32)

    def shift(self, seconds):
        """Sideways and upward movement of every point, in metres."""
        turn = self.start - self.speed * seconds
        rise = np.concatenate([self.size * np.cos(turn), -self.size * np.sin(turn)])
        push = np.concatenate([-self.size * np.sin(turn), -self.size * np.cos(turn)]) * CHOP
        toward = np.concatenate([self.toward, self.toward], axis=1)
        return self.basis @ np.stack([push * toward[0], push * toward[1], rise], axis=1).astype(np.float32)


def view_grid(eye_height, half_angle):
    """Points on the water laid out evenly for an eye at x = y = 0 looking along +Y."""
    reach = eye_height / np.tan(np.radians(np.linspace(STEEPEST_VIEW, SHALLOWEST_VIEW, ROWS)))
    x = reach[:, None] * np.tan(np.linspace(-half_angle, half_angle, COLUMNS))
    y, spacing = (np.broadcast_to(values[:, None], x.shape) for values in (reach, np.gradient(reach)))
    return x.ravel(), y.ravel(), spacing.ravel()


def gusts(graph):
    """Where the wind touches down: broad patches of rougher, darker water between smoother, paler ones."""
    place = graph.add("ShaderNodeNewGeometry").outputs["Position"]
    spot = graph.add("ShaderNodeVectorMath", {0: place, 1: (0.035, 0.022, 0.0)}, operation="MULTIPLY").outputs[0]
    drifting = {"Vector": spot, "W": graph.math("MULTIPLY", add_clock(graph), 0.03), "Scale": 1.0, "Detail": 3.0, "Roughness": 0.55}
    broad = graph.add("ShaderNodeTexNoise", drifting, noise_dimensions="4D").outputs[0]
    return graph.add("ShaderNodeMapRange", {0: broad, 1: 0.36, 2: 0.64}, interpolation_type="SMOOTHSTEP").outputs[0]


def ripples(graph, far, gust):
    clock = add_clock(graph)
    place = graph.add("ShaderNodeNewGeometry").outputs["Position"]
    squeezed = graph.add("ShaderNodeVectorMath", {0: place, 1: (1.0, 0.55, 1.0)}, operation="MULTIPLY").outputs[0]
    calmer = graph.math("SUBTRACT", 1.0, graph.math("MULTIPLY", far, 0.85))
    strength = graph.math("MULTIPLY", calmer, graph.math("ADD", 0.55, graph.math("MULTIPLY", gust, 0.80)))
    normal = graph.add("ShaderNodeNewGeometry").outputs["Normal"]
    for scale, speed, distance in RIPPLES:
        settings = {"Vector": squeezed, "W": graph.math("MULTIPLY", clock, speed), "Scale": scale, "Detail": 3.0, "Roughness": 0.55, "Distortion": 0.3}
        height = graph.add("ShaderNodeTexNoise", settings, noise_dimensions="4D").outputs[0]
        normal = graph.add("ShaderNodeBump", {"Strength": strength, "Distance": distance, "Height": height, "Normal": normal}).outputs[0]
    return normal


def distant_sea(graph, distance):
    """Past a few hundred metres the waves are finer than a pixel, so their streaks are painted."""
    place = graph.add("ShaderNodeSeparateXYZ", {0: graph.add("ShaderNodeNewGeometry").outputs["Position"]})
    aside = graph.math("MULTIPLY", graph.math("DIVIDE", place.outputs["X"], place.outputs["Y"]), 42.0)
    away = graph.math("MULTIPLY", graph.math("LOGARITHM", place.outputs["Y"], 2.718), 13.0)
    spot = graph.add("ShaderNodeCombineXYZ", {0: aside, 1: away}).outputs[0]
    drifting = {"Vector": spot, "W": graph.math("MULTIPLY", add_clock(graph), 0.55), "Scale": 1.0, "Detail": 6.0, "Roughness": 0.66}
    streaks = graph.add("ShaderNodeTexNoise", drifting, noise_dimensions="4D").outputs[0]
    lit = graph.add("ShaderNodeMapRange", {0: streaks, 1: 0.30, 2: 0.66}).outputs[0]
    thickness = graph.math("SUBTRACT", 1.0, graph.math("EXPONENT", graph.math("DIVIDE", distance, -9000.0)))
    return graph.mix_colour(graph.math("MULTIPLY", thickness, 0.6), graph.mix_colour(lit, DISTANT_TROUGH, DISTANT_CREST), HORIZON_HAZE)


def seen_through(graph):
    """How much of the animal shows through: nearly all where the water thins out against the skin."""
    covering = graph.attribute("covering", "Fac")
    brim = graph.math("POWER", covering, 5.0)
    return graph.math("ADD", graph.math("MULTIPLY", covering, 0.35), graph.math("MULTIPLY", brim, 0.50))


def washing(graph):
    """Thin torn foam where the swell laps the animal; it comes and goes and never makes a line."""
    place = graph.add("ShaderNodeNewGeometry").outputs["Position"]
    drawn_out = graph.add("ShaderNodeVectorMath", {0: place, 1: (0.8, 1.6, 1.0)}, operation="MULTIPLY").outputs[0]
    settings = {"Vector": drawn_out, "W": graph.math("MULTIPLY", add_clock(graph), 0.35), "Scale": 1.0, "Detail": 7.0, "Roughness": 0.68, "Distortion": 0.8}
    torn = graph.add("ShaderNodeTexNoise", settings, noise_dimensions="4D").outputs[0]
    wash = graph.attribute("wash", "Fac")
    patches = graph.add("ShaderNodeMapRange", {0: torn, 1: 0.47, 2: 0.62, 3: 0.0, 4: 0.80}, interpolation_type="SMOOTHSTEP").outputs[0]
    beside = graph.add("ShaderNodeMapRange", {0: wash, 1: 0.01, 2: 0.22}).outputs[0]
    against = graph.add("ShaderNodeMapRange", {0: wash, 1: 0.30, 2: 0.60, 3: 1.0, 4: 0.25}).outputs[0]
    return graph.math("MULTIPLY", patches, graph.math("MULTIPLY", beside, against))


def sea_material():
    material, graph = new_material("open_sea")
    distance = graph.add("ShaderNodeCameraData").outputs["View Distance"]
    far = graph.add("ShaderNodeMapRange", {0: distance, 1: 60.0, 2: 700.0}).outputs[0]
    roughness = graph.math("ADD", 0.09, graph.math("MULTIPLY", far, 0.26))
    surface = {"Base Color": SEA_DEEP, "Roughness": roughness, "IOR": 1.333, "Normal": ripples(graph, far, gusts(graph))}
    open_water = graph.add("ShaderNodeBsdfPrincipled", surface).outputs[0]
    skin = graph.add("ShaderNodeBsdfDiffuse", {"Color": SKIN_BELOW}).outputs[0]
    clear = graph.add("ShaderNodeMixShader", {0: seen_through(graph), 1: open_water, 2: skin}).outputs[0]
    foam = graph.add("ShaderNodeBsdfDiffuse", {"Color": FOAM}).outputs[0]
    water = graph.add("ShaderNodeMixShader", {0: washing(graph), 1: clear, 2: foam}).outputs[0]
    painted = graph.add("ShaderNodeEmission", {"Color": distant_sea(graph, distance)}).outputs[0]
    beyond = graph.add("ShaderNodeMapRange", {0: distance, 1: 130.0, 2: 480.0, 3: 0.0, 4: 0.96}, interpolation_type="SMOOTHSTEP").outputs[0]
    whole = graph.add("ShaderNodeMixShader", {0: beyond, 1: water, 2: painted}).outputs[0]
    graph.add("ShaderNodeOutputMaterial", {"Surface": whole})
    return material


def clouds(graph, toward, up):
    drift = graph.add("ShaderNodeCombineXYZ", {0: graph.math("MULTIPLY", add_clock(graph), 0.012)}).outputs[0]
    flattened = graph.add("ShaderNodeVectorMath", {0: toward, 1: (5.0, 5.0, 26.0)}, operation="MULTIPLY").outputs[0]
    moved = graph.add("ShaderNodeVectorMath", {0: flattened, 1: drift}, operation="ADD").outputs[0]
    billows = graph.add("ShaderNodeTexNoise", {"Vector": moved, "Scale": 1.0, "Detail": 7.0, "Roughness": 0.56}).outputs[0]
    cover = graph.add("ShaderNodeMapRange", {0: billows, 1: 0.46, 2: 0.66, 3: 0.0, 4: 0.85}, interpolation_type="SMOOTHSTEP").outputs[0]
    above_haze = graph.add("ShaderNodeMapRange", {0: up, 1: 0.002, 2: 0.05, 3: 0.25, 4: 1.0}).outputs[0]
    return graph.math("MULTIPLY", cover, above_haze)


def daylight_world():
    world = bpy.data.worlds.new("daylight")
    world.use_nodes = True
    graph = NodeGraph(world.node_tree)
    toward = graph.add("ShaderNodeTexCoord").outputs["Generated"]
    up = graph.add("ShaderNodeSeparateXYZ", {0: toward}).outputs["Z"]
    height = graph.add("ShaderNodeMapRange", {0: up, 1: 0.0, 2: 0.42}, interpolation_type="SMOOTHSTEP").outputs[0]
    sky = graph.mix_colour(clouds(graph, toward, up), graph.mix_colour(height, HORIZON_HAZE, UPPER_SKY), CLOUD_WHITE)
    graph.add("ShaderNodeOutputWorld", {"Surface": graph.add("ShaderNodeBackground", {"Color": sky, "Strength": 1.25}).outputs[0]})
    return world


def spread(field):
    for _ in range(WASH_PASSES):
        for axis in (0, 1):
            field = (np.roll(field, 1, axis) + field + np.roll(field, -1, axis)) / 3
    return field


def around_animal(surface, animal):
    """Where the water barely covers the animal, and where it laps against it, both from 0 to 1."""
    margin = WASH_PASSES + 1
    cells = np.floor(animal[:, :2] / CELL).astype(int)
    low, size = cells.min(axis=0) - margin, np.ptp(cells, axis=0) + 2 * margin + 1
    back = np.full(size, OUT_OF_SIGHT)
    np.maximum.at(back, tuple((cells - low).T), animal[:, 2])
    place = surface[:, :2] / CELL - low - 0.5
    near = np.flatnonzero(np.all((place >= 0) & (place < size - 1), axis=1))
    corner = place[near].astype(int)
    (column, row), (across, along) = corner.T, (place[near] - corner).T

    def blended(field):
        nearer = (1 - across) * field[column, row] + across * field[column + 1, row]
        farther = (1 - across) * field[column, row + 1] + across * field[column + 1, row + 1]
        return (1 - along) * nearer + along * farther

    covering, wash = np.zeros((2, len(surface)), np.float32)
    covering[near] = np.exp(-np.clip(surface[near, 2] - blended(back), 0, None) / CLEAR_DEPTH)
    wash[near] = blended(spread((back > -WASH_DEPTH).astype(float)))
    return covering, wash


class OpenSea:
    def __init__(self, eye_height, half_angle):
        x, y, spacing = view_grid(eye_height, half_angle)
        self.rest = np.stack([x, y, np.zeros_like(x)], axis=1).astype(np.float32)
        self.waves = Waves(x, y, spacing)
        self.mesh = bpy.data.meshes.new("open_sea")
        self.mesh.from_pydata(self.rest.tolist(), [], grid_faces(ROWS, COLUMNS, wrap=False).tolist())
        self.mesh.shade_smooth()
        for name in ("covering", "wash"):
            self.mesh.attributes.new(name, "FLOAT", "POINT")
        self.mesh.materials.append(sea_material())
        link_object("open_sea", self.mesh)

    def move(self, seconds, animal):
        """Moves the water; animal holds every point of the body that floats in it."""
        surface = self.rest + self.waves.shift(seconds)
        self.mesh.vertices.foreach_set("co", surface.ravel())
        for name, values in zip(("covering", "wash"), around_animal(surface, animal)):
            self.mesh.attributes[name].data.foreach_set("value", values)
        self.mesh.update()
