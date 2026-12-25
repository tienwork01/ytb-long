import argparse
import json
import sys
from pathlib import Path

import numpy as np
import soundfile
from kokoro import KPipeline

sys.path.insert(1, str(Path(__file__).resolve().parent.parent / "pipeline"))

from tools import STUDIO, run_ffmpeg
from words import collect_words

SAMPLE_RATE = 24000
LOUDNESS_FILTER = "loudnorm=I=-16:TP=-4.5:LRA=11:linear=true"
# loudnorm makes anything under 3 s too quiet, so short lines are padded with silence while it measures.
SHORTEST_MEASURED_SECONDS = 3
PADDED_SECONDS = 4


def synthesise(pipeline, scene, voice):
    chunks, words, elapsed = [], [], 0.0
    for result in pipeline(scene["narration"], voice=voice):
        audio = result.audio.numpy()
        words.extend(collect_words(result.tokens, elapsed))
        chunks.append(audio)
        elapsed += len(audio) / SAMPLE_RATE
    return np.concatenate(chunks), words


def loudness_filter(seconds):
    if seconds >= SHORTEST_MEASURED_SECONDS:
        return LOUDNESS_FILTER
    return f"apad=whole_dur={PADDED_SECONDS},{LOUDNESS_FILTER},atrim=duration={seconds}"


def normalise_loudness(raw_path, final_path):
    seconds = soundfile.info(raw_path).duration
    run_ffmpeg("-i", str(raw_path), "-af", loudness_filter(seconds), "-ar", str(SAMPLE_RATE), "-ac", "1", str(final_path))
    raw_path.unlink()


def write_scene_voice(pipeline, scene, voice, folder):
    audio, words = synthesise(pipeline, scene, voice)
    raw_path = folder / f"{scene['id']}.raw.wav"
    soundfile.write(raw_path, audio, SAMPLE_RATE)
    normalise_loudness(raw_path, folder / f"{scene['id']}.wav")
    (folder / f"{scene['id']}.words.json").write_text(json.dumps(words, indent=1), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Create narration WAV files and word timings for an episode.")
    parser.add_argument("--episode", type=Path, required=True)
    parser.add_argument("--scene")
    arguments = parser.parse_args()
    episode = json.loads(arguments.episode.read_text(encoding="utf-8"))
    folder = STUDIO / "build" / episode["id"] / "voice"
    folder.mkdir(parents=True, exist_ok=True)
    pipeline = KPipeline(lang_code="a", repo_id="hexgrad/Kokoro-82M", device="cpu")
    for scene in episode["scenes"]:
        if arguments.scene in (None, scene["id"]):
            write_scene_voice(pipeline, scene, episode["voice"], folder)


if __name__ == "__main__":
    main()
