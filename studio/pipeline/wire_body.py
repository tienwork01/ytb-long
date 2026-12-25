import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from rights import ASSETS, OWN_WORK, record_rights

SIZE = (1920, 1080)
BODY = "body-whale-side.png"
FILE = "shot-og22-wire.jpg"
BODY_WIDTH, LEFT, MIDDLE = 1560, 180, 470
RIB_STEP, LINES_ALONG = 40, 9
RIB_BULGE = 0.16
CYAN, DIM_CYAN = (110, 210, 240), (52, 112, 138)


def body_edges():
    alpha = Image.open(ASSETS / BODY).convert("RGBA").getchannel("A")
    alpha = alpha.crop(alpha.getbbox())
    solid = np.asarray(alpha.resize((BODY_WIDTH, round(alpha.height * BODY_WIDTH / alpha.width)))) > 128
    columns = [np.flatnonzero(solid[:, x]) for x in range(BODY_WIDTH)]
    edges = np.array([(rows[0], rows[-1]) if rows.size else (np.nan, np.nan) for rows in columns], dtype=float)
    return edges - solid.shape[0] / 2 + MIDDLE


def rib(edge, x):
    top, bottom = edge
    angle = np.linspace(-np.pi / 2, np.pi / 2, 40)
    middle, half = (top + bottom) / 2, (bottom - top) / 2
    return [(x + half * RIB_BULGE * np.cos(a), middle + half * np.sin(a)) for a in angle]


def wire_layer(edges):
    layer = Image.new("RGB", SIZE)
    draw = ImageDraw.Draw(layer)
    known = [x for x in range(BODY_WIDTH) if not np.isnan(edges[x][0])]
    for share in np.linspace(0, 1, LINES_ALONG):
        line = [(LEFT + x, edges[x][0] + (edges[x][1] - edges[x][0]) * share) for x in known]
        draw.line(line, fill=CYAN if share in (0, 1) else DIM_CYAN, width=4 if share in (0, 1) else 2)
    for x in known[:: RIB_STEP]:
        draw.line(rib(edges[x], LEFT + x), fill=CYAN, width=2)
    return layer


def main():
    wire = wire_layer(body_edges())
    glow = np.asarray(wire.filter(ImageFilter.GaussianBlur(14)), dtype=int)
    picture = np.array([4, 20, 32]) + np.asarray(wire, dtype=int) + glow // 2
    Image.fromarray(np.clip(picture, 0, 255).astype(np.uint8)).save(ASSETS / FILE, quality=94)
    record_rights(FILE, {**OWN_WORK, "source": "Drawn in this project", "changes": "Wire drawing over the project's own whale outline, not output of any study"})


if __name__ == "__main__":
    main()
