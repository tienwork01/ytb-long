import json

from scene_props import STUDIO


def cue_seconds(episode, scene, name):
    cue = scene["cues"][name]
    words = json.loads((STUDIO / "build" / episode["id"] / "voice" / f"{scene['id']}.words.json").read_text(encoding="utf-8"))
    starts = [word["start"] for word in words if word["text"].lower() == cue["word"].lower()]
    return episode["leadInSeconds"] + starts[cue["nth"] - 1]
