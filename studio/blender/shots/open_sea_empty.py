import math

from ocean.empty_sea import EmptySea
from shots.camera_path import CameraKey
from shots.open_sea_view import AIM_AHEAD, EYE_HEIGHT, SEA_HALF_ANGLE, deck_stage, deck_view
from shots.ship_rail import ShipRail

CUT = 8.2  # seconds into this shot at which sperm_perspective takes over with its own first moment
LOOK_ASIDE = ((-8.2, 2.0), (-5.5, 1.0), (-2.8, 0.25), (0.0, 0.0))  # seconds before the cut, degrees to starboard


def turning_view():
    """The onlooker's eye comes round to the view of sperm_perspective and is at rest there when it takes over."""
    first, settled = deck_view()
    climb = (settled.aim[2] - first.aim[2]) / settled.seconds
    aims = [(AIM_AHEAD * math.tan(math.radians(aside)), AIM_AHEAD, first.aim[2] + climb * moment) for moment, aside in LOOK_ASIDE]
    return [*(CameraKey(moment, (0.0, 0.0, EYE_HEIGHT), aim) for (moment, _), aim in zip(LOOK_ASIDE, aims)), settled]


def open_sea_empty(samples):
    """The sea of sperm_perspective in the seconds before it begins, so the two cut together."""
    stage, keys = deck_stage(samples), turning_view()
    rail, sea = ShipRail(), EmptySea(EYE_HEIGHT, SEA_HALF_ANGLE)

    def update(seconds):
        moment = seconds - CUT
        stage.advance(moment, keys)
        rail.follow(stage.camera.location)
        sea.move(moment)

    return update
