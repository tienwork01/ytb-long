from dataclasses import dataclass

import numpy as np
from PIL import Image, ImageDraw

from rights import ASSETS, OWN_WORK, record_rights
from scene_props import STUDIO

FRAME = (1920, 1080)
SEA_TOP, SEA_BOTTOM = np.array([4, 62, 84]), np.array([1, 10, 20])
TAPE_COLOUR, TICK_COLOUR, END_COLOUR = (246, 205, 142), (92, 62, 24), (246, 248, 249)
ADDED_COLOUR = (88, 206, 240)
TAPE_HALF_HEIGHT, END_REACH, TICK_STEP = 13, 120, 34


@dataclass(frozen=True)
class TapePicture:
    render: str
    width: int
    corner: tuple
    ends: tuple
    height: int
    skipped: tuple = ()


PICTURES = {
    "shot-og22-tape-short.jpg": TapePicture("whole", 1920, (0, 60), (77, 1822), 476),
    "shot-og22-tape-long.jpg": TapePicture("whole", 1920, (0, 60), (54, 1865), 476, ((54, 77), (1822, 1865))),
    "shot-og22-tape-head.jpg": TapePicture("head", 1920, (0, 80), (273, None), 440),
    "shot-og22-tape-tail.jpg": TapePicture("whole", 3840, (-2030, -272), (None, 1614), 560),
}


def open_sea():
    share = np.linspace(0, 1, FRAME[1])[:, None, None]
    rows = SEA_TOP * (1 - share) + SEA_BOTTOM * share
    return Image.fromarray(np.broadcast_to(rows, (FRAME[1], FRAME[0], 3)).astype(np.uint8))


def lay_tape(picture, ends, height):
    pen = ImageDraw.Draw(picture)
    start, stop = ends[0] or 0, ends[1] or FRAME[0]
    pen.rectangle((start, height - TAPE_HALF_HEIGHT, stop, height + TAPE_HALF_HEIGHT), fill=TAPE_COLOUR)
    for tick in range(start + TICK_STEP, stop, TICK_STEP):
        pen.line((tick, height - TAPE_HALF_HEIGHT, tick, height), fill=TICK_COLOUR, width=3)
    for end in filter(None, ends):
        pen.line((end, height - END_REACH, end, height + END_REACH), fill=END_COLOUR, width=6)


def compose(plan):
    whale = Image.open(STUDIO / "build" / "og22" / "tape" / f"{plan.render}.png").convert("RGBA")
    whale = whale.resize((plan.width, round(whale.height * plan.width / whale.width)), Image.LANCZOS)
    picture = open_sea()
    picture.paste(whale, plan.corner, whale)
    lay_tape(picture, plan.ends, plan.height)
    for left, right in plan.skipped:
        ImageDraw.Draw(picture).rectangle((left, plan.height - TAPE_HALF_HEIGHT * 2, right, plan.height + TAPE_HALF_HEIGHT * 2), fill=ADDED_COLOUR)
    return picture


def main():
    for name, plan in PICTURES.items():
        compose(plan).save(ASSETS / name, quality=94)
        record_rights(name, {**OWN_WORK, "changes": "none"})


if __name__ == "__main__":
    main()
