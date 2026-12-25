import subprocess
import tempfile
from contextlib import contextmanager

from scene_props import STUDIO

QUALITY = ["--codec=h264", "--crf=16", "--pixel-format=yuv420p", "--color-space=bt709", "--audio-codec=aac", "--log=error"]


@contextmanager
def bundled_site():
    """Bundle the code and a copy of public/ once; prepare every props file before entering."""
    with tempfile.TemporaryDirectory(dir=STUDIO / "build", prefix="site-") as folder:
        subprocess.run(["npx", "remotion", "bundle", "src/index.ts", f"--out-dir={folder}", "--log=error"], cwd=STUDIO, check=True)
        yield folder


def render_video(site, props, target):
    subprocess.run(["npx", "remotion", "render", site, "Scene", str(target), f"--props={props}", *QUALITY], cwd=STUDIO, check=True)
