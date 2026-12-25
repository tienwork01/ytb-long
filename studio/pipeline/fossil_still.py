from PIL import Image

from rights import ASSETS, record_rights

FRAME = (1920, 1080)
ENLARGE = 2
PLACE = (790, 115)
TOP, BOTTOM = (30, 24, 19), (9, 8, 8)
RIGHTS = {
    "licence": "CC BY 4.0",
    "author": "Shimada et al. 2026",
    "source": "https://doi.org/10.26879/1674, Figure 2A",
    "changes": "Cropped to the photo, white background removed, enlarged, placed on a dark background, slow zoom, captions added",
}


def main():
    photo = Image.open(ASSETS / "shimada2026-vertebra-1.png").convert("RGBA")
    photo = photo.resize((photo.width * ENLARGE, photo.height * ENLARGE), Image.LANCZOS)
    shade = Image.linear_gradient("L").resize(FRAME)
    frame = Image.composite(Image.new("RGB", FRAME, BOTTOM), Image.new("RGB", FRAME, TOP), shade)
    frame.paste(photo, PLACE, photo)
    frame.save(ASSETS / "still-danish-fossil.jpg", quality=94)
    record_rights("still-danish-fossil.jpg", RIGHTS)


if __name__ == "__main__":
    main()
