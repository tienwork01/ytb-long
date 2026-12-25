import subprocess

from cut_footage import VIDEO_OPTIONS
from rights import ASSETS, record_rights
from scene_props import STUDIO

SOURCES = STUDIO / "sources" / "ai-video"
RIGHTS = {
    "licence": "Own work",
    "author": "Studio, generated with Gemini",
    "source": "Generated in Gemini on 2026-12-24 from a prompt written for this project",
    "changes": "Enlarged to 1920x1080, 30 frames per second, sound removed, captions added, Gemini mark kept",
}


def main():
    for clip in sorted(SOURCES.glob("*.mp4")):
        name = f"shot-ai-{clip.stem}.mp4"
        subprocess.run(["npx", "remotion", "ffmpeg", "-y", "-loglevel", "error", "-i", str(clip), *VIDEO_OPTIONS, str(ASSETS / name)], cwd=STUDIO, check=True)
        record_rights(name, RIGHTS)
        print(name)


if __name__ == "__main__":
    main()
