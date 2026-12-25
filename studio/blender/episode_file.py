import json
from pathlib import Path

STUDIO = Path(__file__).resolve().parent.parent


def load_episode(episode_id):
    return json.loads((STUDIO / "episodes" / f"{episode_id}.json").read_text(encoding="utf-8"))


def find_scene(episode, scene_id):
    return next(scene for scene in episode["scenes"] if scene["id"] == scene_id)


def load_words(episode_id, scene_id):
    return json.loads((STUDIO / "build" / episode_id / "voice" / f"{scene_id}.words.json").read_text(encoding="utf-8"))


def cue_seconds(episode, scene, words, name):
    cue = scene["cues"][name]
    spoken = [word for word in words if word["text"].lower() == cue["word"].lower()]
    return episode["leadInSeconds"] + spoken[cue["nth"] - 1]["start"]
