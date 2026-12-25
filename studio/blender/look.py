from dataclasses import dataclass


@dataclass(frozen=True)
class Look:
    name: str
    natural: bool
    side_light: float
    exposures: int


LOOKS = {
    "classic": Look("classic", natural=False, side_light=1.0, exposures=1),
    "natural": Look("natural", natural=True, side_light=1.0, exposures=4),
}
IN_OPEN_WATER = {"xray-swim", "xray-close", "body-fades", "stout-to-slim", "slim-swim", "rare-giant", "whale-tail", "whale-pass", "last-meal", "the-gulp", "sperm-perspective", "sperm-perspective-near", "open-sea-empty"}
_chosen = LOOKS["classic"]


def usual_look(shot):
    return "natural" if shot in IN_OPEN_WATER else "classic"


def choose_look(name):
    global _chosen
    _chosen = LOOKS[name]


def chosen_look():
    return _chosen
