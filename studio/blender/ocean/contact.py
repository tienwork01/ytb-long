"""Where the sea meets an animal resting in it, seen from the side by an eye at x = y = 0 looking along +Y."""

import numpy as np

from creature.surface import smoothstep
from ocean.materials import add_clock

SLICE, FAR_BELOW, NOWHERE = 0.10, -3.0, 50.0
BRIM, SOFTEN = 0.45, 2
CALM_ENDS, ENDS_WAVER, END_FADE = 6.0, 0.12, 3.0
RUN_UP, RUN_UP_REACH = 0.11, 0.80
LOBES, SHORTEST_LOBE, LONGEST_LOBE = 26, 1.1, 7.0
FOAM = (0.52, 0.57, 0.60, 1)
SLAP, BLINK = (0.10, 0.42), 0.1  # how fast the water must climb to foam, in metres a second
FOAM_AGES, FOAM_LASTS, FOAM_REACH = np.arange(0.0, 3.3, 0.3), 1.3, 3.0
FOAM_DRIFT, FOAM_SPREAD = 0.30, 0.45
FOAM_START, FOAM_WIDTH, BREAKS = 0.45, 0.40, (0.05, 0.50)


class RunUp:
    """Swell heaping up against the flank: uneven tongues of water that climb the skin and drain off again."""

    def __init__(self, seed=7):
        generator = np.random.default_rng(seed)
        lengths = np.geomspace(SHORTEST_LOBE, LONGEST_LOBE, LOBES)
        self.number = 2 * np.pi / lengths * generator.choice([-1, 1], LOBES)
        self.speed = 2 * np.pi / (1.1 + 0.75 * lengths)
        self.start = generator.uniform(0, 2 * np.pi, LOBES)
        self.size = lengths / np.sqrt(np.sum(lengths**2) / 2)

    def height(self, x, seconds):
        heaped = np.sin(np.outer(x, self.number) + self.speed * seconds + self.start) @ self.size
        return RUN_UP * np.clip(heaped + 0.15, 0, None)


def softened(values):
    for _ in range(SOFTEN):
        values = np.convolve(np.pad(values, 1, mode="edge"), (0.25, 0.5, 0.25), mode="valid")
    return values


class Waterline:
    """The animal in upright slices along X: its top, its two sides at the water, and the water's height there."""

    def __init__(self, animal, surface, run_up):
        self.low = animal[:, 0].min() - 2 * SLICE
        self.count = int(np.ptp(animal[:, 0]) / SLICE) + 5
        self.middles = self.low + SLICE * (np.arange(self.count) + 0.5)
        inside = self.slice_of(animal[:, 0])
        top = np.full(self.count, FAR_BELOW)
        np.maximum.at(top, inside, animal[:, 2])
        self.top, self.level = softened(top), np.zeros(self.count)
        self.distance = float(np.median(animal[:, 1]))
        self.near, self.far = self.sides(animal, inside)
        self.level = self.water_beside(surface)
        ends = np.minimum(self.middles - self.middles[0], self.middles[-1] - self.middles)
        self.run_up = run_up(self.middles) * smoothstep(0.0, 0.7, self.top - self.level) * smoothstep(0.0, CALM_ENDS, ends)
        self.level = self.level + self.run_up
        self.near, self.far = self.sides(animal, inside)

    def slice_of(self, x):
        return np.clip(((x - self.low) / SLICE).astype(int), 0, self.count - 1)

    def sides(self, animal, inside):
        dry = animal[:, 2] > np.minimum(self.level, self.top - 0.06)[inside]
        near, far = np.full(self.count, np.inf), np.full(self.count, -np.inf)
        np.minimum.at(near, inside[dry], animal[dry, 1])
        np.maximum.at(far, inside[dry], animal[dry, 1])
        known = np.isfinite(near)
        return [softened(np.interp(self.middles, self.middles[known], side[known])) for side in (near, far)]

    def water_beside(self, surface):
        beside = np.abs(surface[:, 1] - self.along(self.near, surface[:, 0])) < BRIM
        beside &= (surface[:, 0] > self.low) & (surface[:, 0] < self.middles[-1])
        inside = self.slice_of(surface[beside, 0])
        total = np.bincount(inside, surface[beside, 2], self.count)
        number = np.bincount(inside, minlength=self.count)
        return softened(np.interp(self.middles, self.middles[number > 0], total[number > 0] / number[number > 0]))

    def along(self, values, x, outside=None):
        return np.interp(x, self.middles, values, left=outside, right=outside)

    def in_line(self, points):
        """Where along the animal the eye sees each point: the one it hides or, mirrored, reflects."""
        return points[:, 0] * self.distance / points[:, 1]

    def gap(self, points):
        """How far from the animal each point lies, in metres; past its ends that counts END_FADE times over."""
        x, y = self.in_line(points), points[:, 1]
        past = np.maximum(np.maximum(self.middles[0] - x, x - self.middles[-1]), 0)
        across = np.maximum(np.maximum(self.along(self.near, x) - y, y - self.along(self.far, x)), 0)
        return np.minimum(np.hypot(across, END_FADE * past), NOWHERE)

    def rise(self, points):
        """How far the animal's top stands above the water at each point in front of it.

        It sinks towards the ends, more so farther out, where ripples break up the edge of a reflection.
        """
        x = self.in_line(points)
        inward = np.minimum(x - self.middles[0], self.middles[-1] - x)
        kept = smoothstep(0.0, 1.0, inward / (ENDS_WAVER * self.gap(points) + SLICE))
        above = (self.along(self.top, x) - points[:, 2] + 1) * kept - 1
        return np.where(points[:, 1] < self.along(self.far, x), above, -NOWHERE)

    def heave(self, points):
        """How much higher the water stands at each point because it heaps up against the animal."""
        return self.along(self.run_up, self.in_line(points), outside=0.0) * np.exp(-((self.gap(points) / RUN_UP_REACH) ** 2))

    def lapped(self, animal):
        """1 where the skin is at the water or under it, falling to 0 a metre above."""
        return 1 - np.clip(animal[:, 2] - self.along(self.level, animal[:, 0]), 0, 1)


class Foam:
    """Foam thrown up where the water climbs the flank fast, which then drifts downwind, spreads and is gone in seconds."""

    def __init__(self, places, water, run_up):
        self.places, self.water, self.run_up = places, water, run_up

    def slapped(self, seconds):
        """How hard the water climbs the flank at each place, from 0 to 1."""
        now, before = (self.water.shift(moment)[:, 2] + self.run_up.height(self.places, moment) for moment in (seconds, seconds - BLINK))
        return smoothstep(*SLAP, (now - before) / BLINK)

    def amount(self, x, gap, seconds, waterline):
        """How much foam lies at each point; none is thrown where the animal does not break the surface."""
        amount = np.zeros(len(x))
        breaking = smoothstep(*BREAKS, waterline.along(waterline.top - waterline.level, self.places, outside=0.0))
        close = np.flatnonzero(gap < FOAM_REACH)
        for age in FOAM_AGES:
            thrown = np.interp(x[close] - FOAM_DRIFT * age, self.places, breaking * self.slapped(seconds - age))
            spread = (gap[close] - FOAM_START - FOAM_SPREAD * age) / (FOAM_WIDTH + FOAM_SPREAD * age)
            amount[close] = np.maximum(amount[close], thrown * np.exp(-age / FOAM_LASTS - spread**2))
        return amount


def torn_foam(graph, amount):
    """Foam as lace that opens into scraps as it thins; it lies on the water and moves with it."""
    drift = graph.add("ShaderNodeCombineXYZ", {0: graph.math("MULTIPLY", add_clock(graph), -FOAM_DRIFT)}).outputs[0]
    place = graph.add("ShaderNodeVectorMath", {0: graph.attribute("rest", "Vector"), 1: drift}, operation="ADD").outputs[0]
    spot = graph.add("ShaderNodeVectorMath", {0: place, 1: (2.0, 0.9, 0.0)}, operation="MULTIPLY").outputs[0]
    settings = {"Vector": spot, "W": graph.math("MULTIPLY", add_clock(graph), 0.35), "Scale": 1.0, "Detail": 9.0, "Roughness": 0.68, "Distortion": 0.5}
    lace = graph.add("ShaderNodeTexNoise", settings, noise_dimensions="4D").outputs[0]
    left_over = graph.math("SUBTRACT", graph.math("ADD", lace, graph.math("MULTIPLY", amount, 0.34)), 0.68)
    whole = graph.add("ShaderNodeMapRange", {0: left_over, 1: 0.0, 2: 0.26, 3: 0.0, 4: 0.70}, interpolation_type="SMOOTHSTEP").outputs[0]
    return graph.math("MULTIPLY", whole, graph.add("ShaderNodeMapRange", {0: amount, 1: 0.05, 2: 0.30}).outputs[0])
