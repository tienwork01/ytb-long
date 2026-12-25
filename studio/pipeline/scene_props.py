import json
import math
import shutil
from pathlib import Path

import soundfile

STUDIO = Path(__file__).resolve().parent.parent
FPS = 30


def load_episode(episode_id):
    return json.loads((STUDIO / "episodes" / f"{episode_id}.json").read_text(encoding="utf-8"))


def voice_seconds(episode, scene):
    return soundfile.info(STUDIO / "build" / episode["id"] / "voice" / f"{scene['id']}.wav").duration


def frame_count(episode, scene):
    return math.floor((episode["leadInSeconds"] + voice_seconds(episode, scene) + scene["holdSeconds"]) * FPS + 0.5)


def publish(source, episode_id):
    target = STUDIO / "public" / "build" / episode_id / source.name
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    return target.relative_to(STUDIO / "public").as_posix()


def write_props(episode, scene, film):
    voice = STUDIO / "build" / episode["id"] / "voice"
    props = {
        "facts": episode["facts"],
        "leadInSeconds": episode["leadInSeconds"],
        "scene": scene,
        "words": json.loads((voice / f"{scene['id']}.words.json").read_text(encoding="utf-8")),
        "voiceSeconds": voice_seconds(episode, scene),
        "voiceFile": publish(voice / f"{scene['id']}.wav", episode["id"]),
        "filmFile": publish(film, episode["id"]) if film else None,
    }
    path = STUDIO / "build" / episode["id"] / "props" / f"{scene['id']}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(props, indent=1), encoding="utf-8")
    return path
