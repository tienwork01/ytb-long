from dataclasses import dataclass
from typing import Callable

from shot_defects import bend_graph_line, drop_shot_credit, hide_reconstruction_note, show_wrong_footage
from text_defects import cover_item_with_text, drop_clip_credit, drop_first_label, misprint_disclosure, write_wrong_number


@dataclass(frozen=True)
class Defect:
    name: str
    scene: str
    caught_by: str | None
    spoil: Callable[[dict], None]


def scale_lengths(props):
    props["scene"]["pxPerFt"] *= 0.97


def scale_radius(props):
    props["scene"]["pxPerMm"] *= 1.03


def draw_inference_as_solid(props):
    next(item for item in props["scene"]["items"] if item["id"] == "shark")["evidence"] = "reference"


def delay_words(props):
    for word in props["words"]:
        word["start"] += 0.6


def remove_voice(props):
    props["voiceFile"] = ""


def cut_ending(props):
    props["scene"]["holdSeconds"] -= 0.5


DEFECTS = [
    Defect("scale off by 3 percent", "2-06", "scale.", scale_lengths),
    Defect("guess drawn as solid", "2-06", "style.", draw_inference_as_solid),
    Defect("picture 0.6 s behind voice", "2-06", "sync.", delay_words),
    Defect("text on top of the spine", "2-06", "text", cover_item_with_text),
    Defect("no narration", "2-06", "audio.", remove_voice),
    Defect("ending cut by 0.5 s", "2-06", "container.frame_count", cut_ending),
    Defect("radius off by 3 percent", "5-03", "radius", scale_radius),
    Defect("label missing", "7-06", "text", drop_first_label),
    Defect("footage credit missing", "7-06", "clip.0.credit", drop_clip_credit),
    Defect("wrong number on screen", "2-06", "text.0.read", write_wrong_number),
    Defect("wrong number in small print", "2-06", "text.disclosure.read", misprint_disclosure),
    Defect("wrong footage", "3-02", "shot.0.match", show_wrong_footage),
    Defect("shot credit missing", "3-02", "shot.1.credit", drop_shot_credit),
    Defect("reconstruction not labelled", "3-05", "shot.0.note", hide_reconstruction_note),
    Defect("graph line off by 6 percent", "2-02", "graph", bend_graph_line),
]
