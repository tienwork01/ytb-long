import argparse
import json
import subprocess
from pathlib import Path

import numpy as np
import soundfile
from kokoro import KPipeline

from words import collect_words

STUDIO = Path(__file__).resolve().parent.parent
SAMPLE_RATE = 24000
LOUDNESS_FILTER = "loudnorm=I=-16:TP=-4.5:LRA=11:linear=true"


def synthesise(pipeline, scene, voice):
    chunks, words, elapsed = [], [], 0.0
    for result in pipeline(scene["narration"], voice=voice):
        audio = result.audio.numpy()
        words.extend(collect_words(result.tokens, elapsed))
        chunks.append(audio)
        elapsed += len(audio) / SAMPLE_RATE
    return np.concatenate(chunks), words


def normalise_loudness(raw_path, final_path):
    command = ["npx", "remotion", "ffmpeg", "-y", "-loglevel", "error", "-i", str(raw_path), "-af", LOUDNESS_FILTER, "-ar", str(SAMPLE_RATE), "-ac", "1", str(final_path)]
    subprocess.run(command, cwd=STUDIO, check=True)
    raw_path.unlink()


def write_scene_voice(pipeline, scene, voice, folder):
    audio, words = synthesise(pipeline, scene, voice)
    raw_path = folder / f"{scene['id']}.raw.wav"
    soundfile.write(raw_path, audio, SAMPLE_RATE)
    normalise_loudness(raw_path, folder / f"{scene['id']}.wav")
    (folder / f"{scene['id']}.words.json").write_text(json.dumps(words, indent=1))


def main():
    parser = argparse.ArgumentParser(description="Create narration WAV files and word timings for an episode.")
    parser.add_argument("--episode", type=Path, required=True)
    parser.add_argument("--scene")
    arguments = parser.parse_args()
    episode = json.loads(arguments.episode.read_text())
    folder = STUDIO / "build" / episode["id"] / "voice"
    folder.mkdir(parents=True, exist_ok=True)
    pipeline = KPipeline(lang_code="a", repo_id="hexgrad/Kokoro-82M", device="cpu")
    for scene in episode["scenes"]:
        if arguments.scene in (None, scene["id"]):
            write_scene_voice(pipeline, scene, episode["voice"], folder)


if __name__ == "__main__":
    main()
