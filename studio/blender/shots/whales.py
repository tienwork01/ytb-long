from creature.blue_whale.throat_pouch import Gulp
from ocean.scene import Placement
from shots.gulp import LungingWhale, light_whale
from shots.stage import CameraKey, Stage

MOUTH_SHUT = Gulp(0.0, 0.0)


def swimming_whale(samples, lens, keys):
    stage = Stage(samples, lens=lens)
    light_whale(stage)
    whale = LungingWhale(Placement(14.0, (-11.5, 0, 0)))

    def update(seconds):
        whale.pose(seconds, MOUTH_SHUT)
        stage.advance(seconds, keys)

    return update


def whale_tail(samples):
    return swimming_whale(samples, 45, [CameraKey(0, (6.5, -9.0, 5.8), (-0.6, 0, 0)), CameraKey(14, (8.0, -7.0, 5.0), (0.0, 0, 0))])


def whale_pass(samples):
    return swimming_whale(samples, 38, [CameraKey(0, (-14.0, -13.0, 1.4), (-6.5, 0, 0)), CameraKey(12, (-6.0, -17.0, 2.6), (-5.0, 0, 0))])
