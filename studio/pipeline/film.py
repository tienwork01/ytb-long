import hashlib
import json
import subprocess

from scene_props import FPS, STUDIO, frame_count


def input_fingerprint(episode, scene):
    digest = hashlib.sha256(json.dumps([episode["facts"], episode["leadInSeconds"], {key: scene[key] for key in ("bodies", "film", "cues")}], sort_keys=True).encode())
    digest.update((STUDIO / "build" / episode["id"] / "voice" / f"{scene['id']}.words.json").read_bytes())
    for source in sorted((STUDIO / "blender").rglob("*.py")):
        digest.update(source.read_bytes())
    return digest.hexdigest()[:12]


def render_film(episode, scene):
    folder = STUDIO / "build" / episode["id"] / "film"
    frames = folder / f"{scene['id']}-{input_fingerprint(episode, scene)}"
    frames.mkdir(parents=True, exist_ok=True)
    count = frame_count(episode, scene)
    script = STUDIO / "blender" / "render_film.py"
    blender = ["blender", "--background", "--factory-startup", "--python-exit-code", "1", "--python", str(script), "--"]
    subprocess.run([*blender, "--episode", episode["id"], "--scene", scene["id"], "--frames", str(count), "--out", str(frames)], check=True, stdout=subprocess.DEVNULL)
    film = folder / f"{scene['id']}.mp4"
    encode = ["-framerate", str(FPS), "-i", str(frames / "%05d.png"), "-frames:v", str(count), "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p"]
    colour = ["-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]
    subprocess.run(["npx", "remotion", "ffmpeg", "-y", "-loglevel", "error", *encode, *colour, str(film)], cwd=STUDIO, check=True)
    return film
