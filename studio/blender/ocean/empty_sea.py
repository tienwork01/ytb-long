import numpy as np

from ocean.contact import NOWHERE
from ocean.open_sea import WATER_FIELDS, Lee, OpenSea

NOTHING_CALMED = Lee((0.0, 0.0), (1.0, 1.0), 0.0)
NO_FLANK = (np.zeros(1), np.full(1, NOWHERE))


class EmptySea(OpenSea):
    """The same water as OpenSea, wave for wave, with no animal in it."""

    def __init__(self, eye_height, half_angle):
        super().__init__(eye_height, half_angle, NO_FLANK, NOTHING_CALMED)
        for name in WATER_FIELDS:
            self.mesh.attributes[name].data.foreach_set("value", np.zeros(len(self.rest), np.float32))

    def move(self, seconds):
        self.mesh.vertices.foreach_set("co", (self.rest + self.waves.shift(seconds)).ravel())
        self.mesh.update()
