"""Thumbnail plates for AV01: a degrader schematic and a real CID film frame.

The schematic is illustrative (SR figures 11-12 are photos, not drawings); it is labelled SCHEMATIC.
Run: uv run python pipeline/av01_thumb_plates.py
"""
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

STUDIO = Path(__file__).resolve().parents[1]
OUT = STUDIO / "public" / "build" / "thumbnails" / "av01"
FRAME = OUT / "raw_v07_12.2.png"
W, H = 1920, 1080
S = 2  # supersampling

NAVY = (10, 21, 32)
LINE = (120, 190, 255)
AMBER = (255, 179, 65)
POLY = (150, 215, 255)


def grid(size):
    image = Image.new("RGB", size, NAVY)
    draw = ImageDraw.Draw(image, "RGBA")
    for step, alpha in ((40 * S, 12), (200 * S, 28)):
        for x in range(0, size[0], step):
            draw.line([(x, 0), (x, size[1])], fill=(140, 200, 255, alpha), width=S)
        for y in range(0, size[1], step):
            draw.line([(0, y), (size[0], y)], fill=(140, 200, 255, alpha), width=S)
    return image


def film_frame():
    frame = Image.open(FRAME).convert("RGB")
    # the film is 4:3 inside 1920x1080; take the 1440-wide picture and cover 16:9
    picture = frame.crop((240, 0, 1680, 1080))
    scale = W / picture.width
    picture = picture.resize((W, round(picture.height * scale)), Image.LANCZOS)
    top = round(picture.height * 0.10)
    return picture.crop((0, top, W, top + H))


def chain(draw, start, end, links, colour, width):
    """A long-chain polymer: a wavy line of short links."""
    (x0, y0), (x1, y1) = start, end
    length = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / length, (y1 - y0) / length
    nx, ny = -uy, ux
    points = []
    for i in range(links * 6 + 1):
        t = i / (links * 6)
        wave = math.sin(t * links * 2 * math.pi) * 14 * S
        points.append((x0 + ux * length * t + nx * wave, y0 + uy * length * t + ny * wave))
    draw.line(points, fill=colour, width=width, joint="curve")


def pieces(draw, start, end, count, colour, width):
    """Short broken pieces after the degrader."""
    (x0, y0), (x1, y1) = start, end
    for i in range(count):
        a = i / count + 0.15 / count
        b = a + 0.45 / count
        draw.line([(x0 + (x1 - x0) * a, y0 + (y1 - y0) * a), (x0 + (x1 - x0) * b, y0 + (y1 - y0) * b)], fill=colour, width=width)


def schematic(size, origin, scale):
    """Engine pod, strut and degrader, side view. Returns an RGBA layer."""
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    ox, oy = origin

    def p(x, y):
        return (ox + x * scale * S, oy + y * scale * S)

    line = 12 * S
    # wing lower surface (swept)
    draw.line([p(-60, 0), p(980, -70)], fill=LINE, width=line)
    draw.line([p(-60, -46), p(980, -112)], fill=LINE + (150,), width=3 * S)
    # wing tank label area
    draw.rectangle([p(120, -42), p(520, -8)], outline=LINE + (180,), width=3 * S)
    # strut (pylon)
    strut = [p(250, -18), p(560, -40), p(600, 120), p(300, 150)]
    draw.polygon(strut, outline=LINE, width=line)
    # degrader box inside the strut
    deg = [p(360, 10), p(520, 0), p(530, 92), p(370, 102)]
    draw.polygon(deg, fill=AMBER + (70,), outline=AMBER, width=line)
    # rotor lines inside the degrader
    cx, cy = p(445, 51)
    for k in range(6):
        ang = k * math.pi / 3
        draw.line([(cx, cy), (cx + math.cos(ang) * 34 * S * scale, cy + math.sin(ang) * 34 * S * scale)], fill=AMBER, width=7 * S)
    # engine nacelle
    top, bottom = 170, 380
    draw.rounded_rectangle([p(120, top), p(820, bottom)], radius=round(100 * scale * S), outline=LINE, width=line)
    draw.ellipse([p(95, top + 12), p(175, bottom - 12)], outline=LINE, width=line)  # inlet
    draw.line([p(820, top + 40), p(900, top + 70)], fill=LINE, width=line)  # exhaust cone
    draw.line([p(820, bottom - 40), p(900, bottom - 70)], fill=LINE, width=line)
    draw.line([p(900, top + 70), p(900, bottom - 70)], fill=LINE, width=line)
    # fuel: long chains from the tank down to the degrader
    chain(draw, p(200, -26), p(380, 30), 6, POLY, 10 * S)
    # fuel: short pieces from the degrader to the engine
    pieces(draw, p(450, 100), p(470, 200), 4, POLY, 10 * S)
    return layer


def font(px):
    for name in ("C:/Windows/Fonts/consola.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"):
        if Path(name).exists():
            return ImageFont.truetype(name, px)
    return ImageFont.load_default()


def label(image, text):
    draw = ImageDraw.Draw(image)
    draw.text((W - 330, H - 60), text, fill=(190, 203, 211), font=font(30))


def plate_a():
    base = grid((W * S, H * S))
    fire = film_frame().resize((W * S, H * S), Image.LANCZOS)
    fire = ImageEnhance.Brightness(fire.filter(ImageFilter.GaussianBlur(2 * S))).enhance(0.9)
    mask = Image.linear_gradient("L").rotate(90).resize((W * S, H * S))  # dark left, bright right
    mask = mask.point(lambda v: int(min(255, v * 1.1)))
    base.paste(fire, (0, 0), mask)
    layer = schematic((W * S, H * S), (150 * S, 330 * S), 1.15)
    base = Image.alpha_composite(base.convert("RGBA"), layer).convert("RGB")
    image = base.resize((W, H), Image.LANCZOS)
    label(image, "SCHEMATIC")
    image.save(OUT / "a-schematic.png")


def plate_b():
    fire = film_frame()
    fire = ImageEnhance.Contrast(fire).enhance(1.1)
    # darken only the bottom band where the words sit
    shade = Image.linear_gradient("L").resize((W, H)).point(lambda v: int(max(0, v - 120) * 1.6))
    dark = Image.new("RGB", (W, H), (2, 8, 16))
    fire.paste(dark, (0, 0), shade)
    inset_w, inset_h = 620, 400
    inset = grid((inset_w * S, inset_h * S))
    layer = schematic((inset_w * S, inset_h * S), (60 * S, 120 * S), 0.6)
    inset = Image.alpha_composite(inset.convert("RGBA"), layer).convert("RGB").resize((inset_w, inset_h), Image.LANCZOS)
    ImageDraw.Draw(inset).rectangle([0, 0, inset_w - 1, inset_h - 1], outline=AMBER, width=4)
    fire.paste(inset, (W - inset_w - 60, 60))
    ImageDraw.Draw(fire).text((W - inset_w - 60 + 16, 60 + inset_h - 44), "SCHEMATIC", fill=(190, 203, 211), font=font(28))
    fire.save(OUT / "b-film.png")


if __name__ == "__main__":
    plate_a()
    plate_b()
    print("plates written to", OUT)


def degrader_inset(w, h):
    """Big rotor with long chains going in and short pieces coming out; no grid, no aircraft parts."""
    image = Image.new("RGB", (w * S, h * S), NAVY)
    draw = ImageDraw.Draw(image)
    cx, cy, r = w * S // 2, h * S // 2 - 20 * S, 105 * S
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=AMBER, width=10 * S)
    for k in range(6):
        ang = k * math.pi / 3 + 0.3
        draw.line([(cx, cy), (cx + math.cos(ang) * (r - 14 * S), cy + math.sin(ang) * (r - 14 * S))], fill=AMBER, width=9 * S)
    chain(draw, (20 * S, cy), (cx - r - 14 * S, cy), 4, POLY, 9 * S)
    pieces(draw, (cx + r + 14 * S, cy), (w * S - 20 * S, cy), 4, POLY, 9 * S)
    image = image.resize((w, h), Image.LANCZOS)
    ImageDraw.Draw(image).text((16, h - 54), "SCHEMATIC", fill=(220, 228, 234), font=font(40))
    return image


def plate_b2():
    fire = film_frame()
    fire = ImageEnhance.Contrast(fire).enhance(1.1)
    shade = Image.linear_gradient("L").resize((W, H)).point(lambda v: int(max(0, v - 90) * 1.7))
    left = Image.linear_gradient("L").rotate(90).resize((W, H)).point(lambda v: 255 - v)
    from PIL import ImageChops
    mask = ImageChops.multiply(shade, left.point(lambda v: min(255, int(v * 1.6))))
    fire.paste(Image.new("RGB", (W, H), (2, 8, 16)), (0, 0), mask)
    iw, ih = 640, 400
    inset = degrader_inset(iw, ih)
    ImageDraw.Draw(inset).rectangle([0, 0, iw - 1, ih - 1], outline=AMBER, width=6)
    fire.paste(inset, (W - iw - 60, 60))
    fire.save(OUT / "b2-film.png")


if __name__ == "__main__":
    plate_b2()
