import json
import platform
import subprocess
import sys
from contextlib import closing
from pathlib import Path

import numpy as np


WIDTH = 1920
HEIGHT = 1080
FPS = 30


def run_remotion(tool, arguments):
    package = "compositor-linux-x64-gnu"
    if sys.platform == "win32":
        package = "compositor-win32-x64-msvc"
        tool += ".exe"
    elif sys.platform == "darwin":
        arch = "arm64" if platform.machine() == "arm64" else "x64"
        package = f"compositor-darwin-{arch}"
    binary = Path(__file__).resolve().parent.parent / "node_modules" / "@remotion" / package / tool
    return [str(binary), *arguments]


def probe(path):
    command = run_remotion("ffprobe", ["-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)])
    completed = subprocess.run(command, capture_output=True, check=True, text=True, encoding="utf-8")
    return json.loads(completed.stdout)


def frames(path, width=WIDTH, height=HEIGHT, limit=None):
    arguments = ["-loglevel", "error", "-i", str(path), "-vf", f"scale={width}:{height}", "-pix_fmt", "rgb24", "-c:v", "rawvideo"]
    if limit is not None:
        arguments += ["-frames:v", str(limit)]
    command = run_remotion("ffmpeg", [*arguments, "-f", "image2pipe", "-"])
    process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, bufsize=8 * 1024 * 1024)
    frame_bytes = width * height * 3
    finished = False
    try:
        while True:
            data = process.stdout.read(frame_bytes)
            if not data:
                finished = True
                break
            if len(data) != frame_bytes:
                raise ValueError("partial decoded frame")
            yield np.frombuffer(data, dtype=np.uint8).reshape(height, width, 3)
    finally:
        if not finished and process.poll() is None:
            process.terminate()
        process.stdout.close()
        error = process.stderr.read().decode("utf-8", errors="replace")
        return_code = process.wait()
        process.stderr.close()
        if finished and return_code:
            raise ValueError(f"video decode failed: {error}")


def fraction(value):
    if "/" not in value:
        return float(value)
    numerator, denominator = value.split("/")
    return float(numerator) / float(denominator) if float(denominator) else 0.0


def image_pixels(path):
    info = probe(path)
    stream = next(stream for stream in info["streams"] if stream["codec_type"] == "video")
    with closing(frames(path, stream["width"], stream["height"], limit=1)) as decoded:
        return next(decoded)


def container_checks(info, frame_count, expected_frames):
    streams = info.get("streams", [])
    video = next((stream for stream in streams if stream["codec_type"] == "video"), None)
    audio = next((stream for stream in streams if stream["codec_type"] == "audio"), None)
    if video is None or audio is None:
        return [("container.streams", 'absent', "video and audio", 0, False)]
    return [
        ("container.resolution", [video["width"], video["height"]], [WIDTH, HEIGHT], 0, (video["width"], video["height"]) == (WIDTH, HEIGHT)),
        ("container.fps", fraction(video["avg_frame_rate"]), FPS, 0, fraction(video["avg_frame_rate"]) == FPS and fraction(video["r_frame_rate"]) == FPS),
        ("container.video_codec", [video["codec_name"], video.get("pix_fmt")], ["h264", "yuv420p"], 0, [video["codec_name"], video.get("pix_fmt")] == ["h264", "yuv420p"]),
        ("container.audio_codec", [audio["codec_name"], int(audio["sample_rate"])], ["aac", 48000], 0, [audio["codec_name"], int(audio["sample_rate"])] == ["aac", 48000]),
        ("container.frame_count", frame_count, expected_frames, 1, abs(frame_count - expected_frames) <= 1),
    ]


def picture_checks(samples, frame_count, hold_seconds, transitions=()):
    if not samples:
        return [("picture.content", None, "nonblank after 0.5 s", 0, False),
                ("picture.jump", None, [], 0, False),
                ("picture.freeze", None, f"<= {hold_seconds + 1.5} s", 1 / FPS, False),
                ("container.decode", frame_count, ">= 1 complete frame", 0, False)]
    blank = [row[0] for row in samples if row[0] >= 15 and (row[1] < 8 or row[2] < 2)]
    differences = np.array([row[3] for row in samples[1:]], dtype=float)
    motion = np.array([max(row[3], row[4] if len(row) > 4 else row[3]) for row in samples[1:]], dtype=float)
    frozen = 0
    longest = 0
    for difference in motion:
        frozen = frozen + 1 if difference < 0.35 else 0
        longest = max(longest, frozen)
    baseline = float(np.median(differences[differences > 0.35])) if np.any(differences > 0.35) else 0.0
    cue_frames = {round(time * FPS) for time in transitions}
    jumps = [samples[index + 1][0] for index, difference in enumerate(differences)
             if baseline > 0 and difference > max(20, baseline * 6)
             and not any(abs(samples[index + 1][0] - cue) <= 10 for cue in cue_frames)]
    return [
        ("picture.content", blank, [], 0, not blank),
        ("picture.jump", jumps, [], 0, not jumps),
        ("picture.freeze", longest / FPS, f"<= {hold_seconds + 1.5} s", 1 / FPS,
         longest / FPS <= hold_seconds + 1.5),
        ("container.decode", frame_count, ">= 1 complete frame", 0, frame_count > 0),
    ]


def frame_sample(frame, index, previous, five_before=None):
    thumbnail = frame[::8, ::8].copy()
    mean = float(thumbnail.mean())
    spread = float(thumbnail.std())
    difference = 0.0 if previous is None else float(np.abs(thumbnail.astype(np.int16) - previous).mean())
    five_difference = 0.0 if five_before is None else float(np.abs(thumbnail.astype(np.int16) - five_before).mean())
    return (index, mean, spread, difference, five_difference), thumbnail
