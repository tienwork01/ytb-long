import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from museum_light import relight
from rights import ASSETS, OWN_WORK, record_rights
from scene_props import FPS, STUDIO

FOSSILS_ON_THEIR_OWN = {"vertebra-pair", "lone-vertebra", "lone-fragment", "fragments", "lone-tooth", "teeth", "spine-reveal", "in-the-rock"}
COLOUR = ["-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]


def encode(frames, target, limit):
    source = ["-framerate", str(FPS), "-i", str(frames / "%05d.png")]
    codec = ["-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", "-g", "15"]
    subprocess.run(["npx", "remotion", "ffmpeg", "-y", "-loglevel", "error", *source, *limit, *codec, *COLOUR, str(target)], cwd=STUDIO, check=True)


def encode_in_museum_light(frames, target, limit):
    with tempfile.TemporaryDirectory(dir=frames.parent, prefix="relit-") as folder:
        relight(frames, Path(folder))
        encode(Path(folder), target, limit)


def main():
    parser = argparse.ArgumentParser(description="Encode the numbered frames of a 3D shot into public/assets.")
    parser.add_argument("--frames", type=Path, action="append", required=True)
    parser.add_argument("--count", type=int, help="encode only this many frames")
    arguments = parser.parse_args()
    limit = ["-frames:v", str(arguments.count)] if arguments.count else []
    for frames in arguments.frames:
        name = f"shot-{frames.name}.mp4"
        encode_shot = encode_in_museum_light if frames.name in FOSSILS_ON_THEIR_OWN else encode
        encode_shot(frames.resolve(), ASSETS / name, limit)
        record_rights(name, {**OWN_WORK, "changes": "Original 3D reconstruction, captions added"})


if __name__ == "__main__":
    main()
