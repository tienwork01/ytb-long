import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from rights import ASSETS, OWN_WORK, record_rights

SIZE = (1920, 1080)
BAR = (132, 250, 1788, 660)
SUMMER, WINTER = np.array([246, 196, 116]), np.array([20, 48, 70])
KRILL = (232, 118, 96)
MOST_KRILL, WINTER_SHARE = 2600, 0.07
HALF_WIDTHS = {"season": 0.15, "season-long": 0.29}


def background():
    shade = np.linspace(0, 1, SIZE[1])[:, None, None]
    sky = np.array([6, 34, 52]) * (1 - shade) + np.array([3, 10, 20]) * shade
    return np.broadcast_to(sky, (SIZE[1], SIZE[0], 3))


def feeding(position, half_width):
    return np.exp(-(np.abs((position - 0.5) / half_width) ** 3))


def bar_mask():
    mask = Image.new("L", SIZE)
    ImageDraw.Draw(mask).rounded_rectangle(BAR, 26, fill=255)
    return np.asarray(mask, dtype=float)[:, :, None] / 255


def krill_marks(draw, half_width, rng):
    for _ in range(MOST_KRILL):
        position = rng.uniform(0, 1)
        if rng.uniform(0, 1) > max(WINTER_SHARE, feeding(position, half_width)):
            continue
        x, y = BAR[0] + 14 + position * (BAR[2] - BAR[0] - 40), rng.uniform(BAR[1] + 130, BAR[3] - 16)
        draw.line([(x, y), (x + 11, y + rng.uniform(-4, 4))], fill=KRILL, width=4)


def strip(half_width):
    position = np.clip((np.arange(SIZE[0]) - BAR[0]) / (BAR[2] - BAR[0]), 0, 1)
    share = feeding(position, half_width)[None, :, None]
    colour = np.broadcast_to(WINTER + (SUMMER - WINTER) * share, (SIZE[1], SIZE[0], 3))
    mask = bar_mask()
    glow = Image.fromarray((mask * share * SUMMER * 0.25).astype(np.uint8)).filter(ImageFilter.GaussianBlur(60))
    picture = np.clip(background() + np.asarray(glow), 0, 255) * (1 - mask) + colour * mask
    image = Image.fromarray(picture.astype(np.uint8))
    krill_marks(ImageDraw.Draw(image), half_width, np.random.default_rng(22))
    return image


def main():
    for name, half_width in HALF_WIDTHS.items():
        file = f"shot-og22-{name}.jpg"
        strip(half_width).save(ASSETS / file, quality=94)
        record_rights(file, {**OWN_WORK, "source": "Drawn in this project", "changes": "Concept drawing of one year, not measured data"})


if __name__ == "__main__":
    main()
