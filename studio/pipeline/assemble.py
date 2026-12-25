import argparse
import json

import numpy as np
import soundfile

from mix import mix
from ready_scenes import require_ready
from scene_props import FPS, STUDIO, frame_count, load_episode
from score import RATE
from tools import run_ffmpeg
from verdicts import require_verified


def timeline(episode):
    start, rows = 0, []
    for scene in episode["scenes"]:
        frames = frame_count(episode, scene)
        rows.append((scene, start / FPS, (start + frames) / FPS))
        start += frames
    return rows


def join(episode, rows, target):
    folder = STUDIO / "build" / episode["id"]
    sound, listing = folder / "mix.wav", folder / "scenes.txt"
    soundfile.write(sound, np.clip(mix(episode, rows), -0.98, 0.98), RATE, subtype="PCM_24")
    videos = (STUDIO / "out" / episode["id"]).as_posix()
    parts = [f"file '{videos}/{scene['id']}.mp4'\nduration {end - start:.6f}\n" for scene, start, end in rows]
    listing.write_text("".join(parts), encoding="utf-8", newline="\n")
    streams = ["-f", "concat", "-safe", "0", "-i", str(listing), "-i", str(sound), "-map", "0:v", "-map", "1:a"]
    codecs = ["-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart"]
    run_ffmpeg(*streams, *codecs, str(target))


def write_captions(episode, rows, target):
    def stamp(seconds):
        whole = round(seconds * 1000)
        return f"{whole // 3600000:02d}:{whole // 60000 % 60:02d}:{whole // 1000 % 60:02d},{whole % 1000:03d}"

    blocks = []
    for scene, start, _ in rows:
        words = json.loads((STUDIO / "build" / episode["id"] / "voice" / f"{scene['id']}.words.json").read_text(encoding="utf-8"))
        spoken = scene["narration"].split()
        shift = start + episode["leadInSeconds"]
        for first in range(0, len(words), 9):
            group = words[first : first + 9]
            text = " ".join(spoken[first : first + 9] if len(spoken) == len(words) else [word["text"] for word in group])
            blocks.append(f"{len(blocks) + 1}\n{stamp(shift + group[0]['start'])} --> {stamp(shift + group[-1]['end'])}\n{text}\n")
    target.write_text("\n".join(blocks), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Join the rendered scenes with narration, original music and captions.")
    parser.add_argument("--episode", required=True)
    parser.add_argument("--through", help="stop after this scene, for a preview")
    arguments = parser.parse_args()
    episode = load_episode(arguments.episode)
    rows = timeline(episode)
    if arguments.through:
        rows = rows[: next(index for index, row in enumerate(rows) if row[0]["id"] == arguments.through) + 1]
    require_ready(episode, [scene for scene, _, _ in rows])
    if not arguments.through:
        require_verified(episode)
    folder = STUDIO / "out" / episode["id"]
    name = f"preview-{arguments.through}" if arguments.through else "full"
    join(episode, rows, folder / f"{name}.mp4")
    write_captions(episode, rows, folder / f"{name}.srt")


if __name__ == "__main__":
    main()
