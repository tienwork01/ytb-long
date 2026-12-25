from PIL import Image, ImageOps

from rights import ASSETS, record_rights
from scene_props import STUDIO

FRAME = (1920, 1080)
SOURCES = STUDIO / "sources" / "ai"
RIGHTS = {
    "licence": "Own work",
    "author": "Studio, generated with ChatGPT",
    "source": "Generated in ChatGPT on 2026-12-24 from a prompt written for this project",
    "changes": "Enlarged to 1920x1080, slow zoom, captions added",
}


def main():
    for picture in sorted(SOURCES.glob("*.png")):
        name = f"shot-ai-{picture.stem}.jpg"
        frame = ImageOps.fit(Image.open(picture).convert("RGB"), FRAME, Image.LANCZOS)
        frame.save(ASSETS / name, quality=94)
        record_rights(name, RIGHTS)
        print(name)


if __name__ == "__main__":
    main()
