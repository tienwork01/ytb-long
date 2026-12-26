"""Draws the 2D diagram plates of OG18 to scale and prints the ratios measured on the drawn coordinates."""

import argparse
import json
import tempfile
from functools import cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from plain_body import smooth_outline
from rights import ASSETS, OWN_WORK, record_rights
from scene_props import STUDIO
from tools import run_ffmpeg

FRAME, OVERSAMPLE = (1920, 1080), 3
# Barlow Condensed, the font of the captions, is only fetched by Remotion while rendering; this is the closest one on the machine.
FONT = "C:/Windows/Fonts/bahnschrift.ttf"

INFERENCE, REFERENCE = (110, 210, 240), (235, 238, 240)
TEXT, QUIET, MUTED, ACCENT = (246, 248, 249), (190, 203, 211), (188, 190, 190), (246, 205, 142)
DECK_LINE, RIG, PANEL, RULE = (120, 140, 152), (150, 166, 176), (8, 36, 52), (52, 88, 106)
STROKE, DASH_PERIOD, DASH_SHARE = 6, 30, 0.6
FINE_STROKE, FINE_PERIOD = 4, 18  # for animals under 400 px, where the full dashes would swallow the flukes

# Evidence lock: [8] ship length and breadth, [4] whale and 20 rods, [36] rod, [15] 52 ft, [20] jaw and body, C37 person.
SHIP_FT, BEAM_FT = 87, 25  # "a little over 87 ft": the inches are unreadable in the source, so the hull is drawn at 87
CHASE_WHALE_FT, FIRST_SEEN_RODS, ROD_FT = 85, 20, 16.5
SHIP_KNOTS, WHALE_KNOTS = 3, 6
NEAR_WHALE_FT, NEAR_FT, FAR_WHALE_FT, FAR_FT = 52, 200, 85, 330
JAW_FT, BODY_FT, PERSON_FT = 16 + 5 / 12, 84, 6
# No jaw-to-body ratio is in the evidence lock. This one only divides the two lengths Guinness lists: 16.42 / 84 = 0.195.
ASSUMED_JAW_SHARE = JAW_FT / BODY_FT

# Seen from above, nose at x = 0, half of the body only. Widths follow the project's own 3D sperm whale.
# The flukes lie flat, so from above both show in full: broad triangles, a nearly straight rear edge, a notch in the middle.
WHALE_HALF = [
    (0, 0), (0.003, 0.03), (0.03, 0.048), (0.08, 0.054), (0.15, 0.058), (0.22, 0.061), (0.3, 0.067), (0.33, 0.073), (0.36, 0.098), (0.4, 0.128), (0.425, 0.136),
    (0.432, 0.126), (0.415, 0.104), (0.398, 0.083), (0.44, 0.081), (0.54, 0.074), (0.64, 0.057), (0.74, 0.036), (0.82, 0.019), (0.855, 0.018), (0.878, 0.036),
    (0.91, 0.074), (0.942, 0.112), (0.963, 0.132), (0.975, 0.13), (0.986, 0.1), (0.996, 0.055), (1, 0.022), (0.972, 0),
]  # fmt: skip
# Seen from the side, tip at x = 0, y upward.
JAW = [
    (0, 0.035), (0.02, 0.055), (0.1, 0.06), (0.3, 0.06), (0.5, 0.063), (0.62, 0.073), (0.74, 0.092), (0.83, 0.111), (0.89, 0.115), (0.94, 0.106),
    (0.975, 0.09), (1, 0.072), (0.99, 0.052), (0.955, 0.03), (0.87, 0.008), (0.74, 0), (0.55, 0.006), (0.35, 0.012), (0.15, 0.015), (0.04, 0.014), (0.006, 0.02),
]  # fmt: skip
TEETH, TEETH_FROM, TEETH_TO, TOOTH_HEIGHT = 21, 0.035, 0.55, 0.03
# In feet, y upward, right half only.
PERSON_HALF = [
    (0, 6), (0.17, 5.95), (0.27, 5.72), (0.25, 5.45), (0.16, 5.24), (0.17, 5.08), (0.42, 4.97), (0.7, 4.86), (0.82, 4.6), (0.88, 4), (0.96, 3.4),
    (1.01, 2.85), (0.98, 2.56), (0.88, 2.52), (0.83, 2.8), (0.78, 3.3), (0.69, 3.9), (0.61, 4.3), (0.55, 3.9), (0.53, 3.5), (0.59, 3.05), (0.59, 2.5),
    (0.52, 1.7), (0.51, 1.25), (0.41, 0.38), (0.45, 0.18), (0.6, 0.07), (0.58, 0), (0.2, 0), (0.17, 0.2), (0.19, 0.6), (0.15, 1.5), (0.09, 2.3), (0, 2.65),
]  # fmt: skip

MEASURED = []


def report(plate, text):
    MEASURED.append(f"{plate:<10} {text}")


def mirrored(half, axis):
    """Closes a half outline whose first and last points lie on the mirror line."""
    half = np.array(half, dtype=float)
    return np.concatenate([half, (half * np.where(np.arange(2) == axis, -1, 1))[-2:0:-1]])


def unit_length(points):
    left, right = points[:, 0].min(), points[:, 0].max()
    return (points - [left, 0]) / (right - left)


def shape_from_project(name):
    source = json.loads((STUDIO / "src" / "shapes" / "hand-drawn.json").read_text(encoding="utf-8"))[name]
    return unit_length(smooth_outline(np.array(source["polygons"][0], dtype=float)))


def person_outline():
    points = smooth_outline(mirrored(PERSON_HALF, axis=0))
    foot, crown = points[:, 1].min(), points[:, 1].max()
    return (points - [0, foot]) * [1, -PERSON_FT / (crown - foot)]


def hull_outline():
    """Seen from above, bow at x = 0: a bluff bow, straight sides, a slightly narrower stern."""
    x = np.concatenate([0.3 * (1 - np.cos(np.linspace(0, np.pi / 2, 30))), np.linspace(0.32, 1, 30)])
    entry, run = np.clip((0.3 - x) / 0.3, 0, 1), np.clip((x - 0.7) / 0.3, 0, 1)
    half_beam = BEAM_FT / SHIP_FT / 2 * np.sqrt(1 - entry**2) * (1 - 0.3 * run**2)
    return np.concatenate([np.stack([x, half_beam], axis=1), np.stack([x, -half_beam], axis=1)[::-1]])


WHALE_ABOVE = unit_length(smooth_outline(mirrored(WHALE_HALF, axis=1)))
WHALE_BESIDE = shape_from_project("sperm-whale")
JAW_BESIDE = unit_length(smooth_outline(np.array(JAW))) * [1, -1]
PERSON, HULL = person_outline(), hull_outline()


def heading(degrees):
    """Unit vector on the picture: 0 points right, 90 points up."""
    return np.array([np.cos(np.radians(degrees)), -np.sin(np.radians(degrees))])


def place(shape, start, along, length, stroke=0):
    """Lays a unit shape from start in the direction along; the stroke then ends exactly at the wanted length."""
    beside = np.array([-along[1], along[0]])
    local = shape * (length - stroke) + [stroke / 2, 0]
    return np.array(start) + local[:, :1] * along + local[:, 1:] * beside


def reach(points, along, stroke=0):
    distance = points @ along
    return distance.max() - distance.min() + stroke


def dash_centres(length, period):
    count = max(1, round(length / period))
    return np.arange(count) * length / count


def dashes(polygon, period):
    """Same rule as src/kit/dashes.ts: a dash sits on both ends of the animal, so its drawn length is the true one."""
    start = polygon[:, 0].argmin()
    path = np.concatenate([polygon[start:], polygon[: start + 1]])
    travelled = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(path, axis=0).T))])
    tip, total = travelled[path[:, 0].argmax()], travelled[-1]
    centres = np.concatenate([dash_centres(tip, period), tip + dash_centres(total - tip, period)])
    along = (centres[:, None] + np.linspace(-0.5, 0.5, 9) * period * DASH_SHARE) % total
    return np.stack([np.interp(along, travelled, path[:, axis]) for axis in range(2)], axis=-1)


@cache
def lettering(size, weight):
    font = ImageFont.truetype(FONT, size * OVERSAMPLE)
    font.set_variation_by_axes([weight, 75])
    return font


def light_shafts():
    shafts = Image.new("L", FRAME)
    pen = ImageDraw.Draw(shafts)
    for index in range(4):
        left = 190 + index * 430 + np.sin(index * 1.7) * 170
        pen.polygon([(left, -20), (left + 150, -20), (left - 60, 1100), (left - 420, 1100)], fill=255)
    fade = np.clip(1 - np.arange(FRAME[1]) / (0.8 * FRAME[1]), 0, 1)[:, None]
    return np.asarray(shafts.filter(ImageFilter.GaussianBlur(34)), dtype=float) / 255 * fade * 0.36


@cache
def backdrop():
    """The still version of src/kit/Backdrop.tsx."""
    stops, colours = [0, 0.3, 0.68, 1], np.array([(3, 56, 78), (3, 40, 58), (2, 20, 34), (1, 8, 18)])
    rows = np.stack([np.interp(np.linspace(0, 1, FRAME[1]), stops, colours[:, band]) for band in range(3)], axis=-1)[:, None, :]
    light = light_shafts()[:, :, None]
    picture = Image.fromarray((rows * (1 - light) + np.array([58, 150, 176]) * light).astype(np.uint8))
    picture = picture.resize((FRAME[0] * OVERSAMPLE, FRAME[1] * OVERSAMPLE), Image.BICUBIC)
    plate, rng = Plate(picture), np.random.default_rng(18)
    for x, y, depth in rng.uniform((0, 0, 0.3), (*FRAME, 1), (110, 3)):
        plate.disc((x, y), 1 + 2.2 * depth, (92, 120, 134), 0.55 * depth)
    return plate.picture


class Plate:
    """A 1920x1080 picture drawn three times larger; every coordinate is in final pixels."""

    def __init__(self, picture=None):
        self.picture = (picture or backdrop()).copy()

    def stamp(self, colour, opacity, draw):
        mask = Image.new("L", self.picture.size)
        draw(ImageDraw.Draw(mask))
        self.picture.paste(colour, mask=mask.point(lambda value: round(value * opacity)))

    def fill(self, points, colour, opacity=1.0, hole=None):
        def draw(pen):
            for outline, value in ((points, 255), (hole, 0)):
                if outline is not None:
                    pen.polygon([tuple(point) for point in np.asarray(outline) * OVERSAMPLE], fill=value)

        self.stamp(colour, opacity, draw)

    def lines(self, paths, colour, width, opacity=1.0):
        def draw(pen):
            for path in paths:
                pen.line([tuple(point) for point in np.asarray(path, dtype=float) * OVERSAMPLE], fill=255, width=round(width * OVERSAMPLE), joint="curve")

        self.stamp(colour, opacity, draw)

    def disc(self, centre, radius, colour, opacity=1.0):
        turn = np.linspace(0, 2 * np.pi, 48)
        self.fill(np.array(centre) + radius * np.stack([np.cos(turn), np.sin(turn)], axis=1), colour, opacity)

    def write(self, text, at, size, colour, anchor="lt", weight=600):
        font = lettering(size, weight)
        self.stamp(colour, 1.0, lambda pen: pen.text((at[0] * OVERSAMPLE, at[1] * OVERSAMPLE), text, font=font, fill=255, anchor=anchor))
        return font.getlength(text) / OVERSAMPLE

    def claim(self, points, opacity=1.0, stroke=STROKE, period=DASH_PERIOD, tint=0.12):
        """The dashed light-blue outline of everything that was judged or claimed, never measured."""
        self.fill(points, INFERENCE, tint * opacity)
        self.lines(dashes(points, period), INFERENCE, stroke, opacity)

    def dotted(self, start, end, colour, width=3, gap=16, opacity=1.0):
        start, end = np.array(start, dtype=float), np.array(end, dtype=float)
        steps = max(1, round(np.hypot(*(end - start)) / gap))
        for step in np.arange(steps + 1) / steps:
            self.disc(start + (end - start) * step, width / 2, colour, opacity)

    def measure(self, start, end, colour, width=3, cap=12, ticks=(), tick=6):
        """A dimension line with end caps; ticks are distances in pixels from its start."""
        start, end = np.array(start, dtype=float), np.array(end, dtype=float)
        along = (end - start) / np.hypot(*(end - start))
        beside = np.array([-along[1], along[0]])
        marks = [(start, cap), (end, cap), *((start + along * distance, tick) for distance in ticks)]
        self.lines([(start, end), *((at - beside * half, at + beside * half) for at, half in marks)], colour, width)

    def arrow(self, start, end, colour, width=10, head=34):
        start, end = np.array(start, dtype=float), np.array(end, dtype=float)
        along = (end - start) / np.hypot(*(end - start))
        beside = np.array([-along[1], along[0]])
        neck = end - along * head
        self.lines([(start, neck + along * 2)], colour, width)
        self.fill([end, neck + beside * head * 0.52, neck - beside * head * 0.52], colour)

    def save(self, name):
        self.picture.reduce(OVERSAMPLE).save(ASSETS / name)


def draw_ship(plate, bow, scale):
    """Heading left, seen from above. The hull alone is 87 ft; bowsprit and yards are greyer and not counted."""
    length = SHIP_FT * scale
    x, y = bow
    hull = np.array(bow) + HULL * length
    beam = BEAM_FT * scale
    plate.lines([((x - 0.17 * length, y), (x + 0.05 * length, y))], RIG, 0.018 * length)
    plate.fill(hull, REFERENCE)
    plate.lines([np.array(bow) + (HULL * [0.93, 0.84] + [0.035, 0]) * length], DECK_LINE, 2)
    for left, right, half in ((0.27, 0.34, 0.2), (0.42, 0.47, 0.13), (0.6, 0.67, 0.15), (0.84, 0.9, 0.17)):
        plate.fill([(x + left * length, y - half * beam), (x + right * length, y - half * beam), (x + right * length, y + half * beam), (x + left * length, y + half * beam)], DECK_LINE)
    for mast, yard in ((0.2, 0.8), (0.53, 0.88), (0.79, 0.68)):
        centre, half = np.array([x + mast * length, y]), yard * beam
        plate.lines([(centre + [0.1 * half, -half], centre + [-0.1 * half, half])], RIG, 0.022 * length)
        plate.disc(centre, 0.018 * length, (70, 92, 106))
    return hull


# Chase only says "off our weather-bow"; the 20 degrees is our own choice, picked so both distances fit at one scale.
BEARING, APPROACH_SCALE, APPROACH_BOW = 160, 3.2, (1445, 612)


def approach_whales(plate, bow, scale):
    out = heading(BEARING)
    whales = []
    for distance, opacity in ((FIRST_SEEN_RODS * ROD_FT, 0.6), (SHIP_FT, 1.0)):
        nose = np.array(bow) + out * distance * scale
        whale = place(WHALE_ABOVE, nose, out, CHASE_WHALE_FT * scale, FINE_STROKE)
        plate.claim(whale, opacity, FINE_STROKE, FINE_PERIOD)
        whales.append((nose, whale))
    (far_nose, _), (near_nose, _) = whales
    plate.dotted(far_nose - out * 18, near_nose + out * (CHASE_WHALE_FT * scale + 14), INFERENCE, 5, 18, 0.6)
    for number, (nose, _) in enumerate(whales, 1):
        plate.write(str(number), nose + out * CHASE_WHALE_FT * scale / 2 + np.array([out[1], -out[0]]) * 74, 60, TEXT, "mm", 700)
    return out, whales


def plate_p1():
    plate, bow, scale = Plate(), np.array(APPROACH_BOW, dtype=float), APPROACH_SCALE
    hull = draw_ship(plate, bow, scale)
    out, ((far_nose, far), (near_nose, near)) = approach_whales(plate, bow, scale)
    outward = np.array([-out[1], out[0]])
    rail = outward * 62
    for foot in (bow, far_nose):
        plate.lines([(foot + rail * 0.12, foot + rail)], MUTED, 2, 0.7)
    rods = np.arange(1, FIRST_SEEN_RODS) * ROD_FT * scale
    plate.measure(bow + rail, far_nose + rail, MUTED, ticks=rods)
    stern = hull[:, 0].max()
    plate.measure(bow, near_nose, ACCENT, 5, 14)
    plate.write("~1 SHIP LENGTH", (bow + near_nose) / 2 + [-46, 86], 42, ACCENT, "mt")
    plate.measure((bow[0], bow[1] + 82), (stern, bow[1] + 82), ACCENT, 5, 14)
    ship = reach(hull, np.array([1, 0]))
    first, second = ((whale @ out).min() - FINE_STROKE / 2 - bow @ out for whale in (far, near))
    report("p1", f"ship {ship:.1f} px = {ship / scale:.1f} ft; whale outline {reach(near, out, FINE_STROKE) / scale:.1f} ft")
    report("p1", f"first position {first / scale:.1f} ft off the bow = {first / ship * SHIP_FT / ROD_FT:.2f} rods = {first / ship:.2f} ship lengths (want {FIRST_SEEN_RODS * ROD_FT / SHIP_FT:.2f})")
    report("p1", f"second position {second / scale:.1f} ft off the bow = {second / ship:.3f} ship lengths (want 1); beam / length {reach(hull, np.array([0, 1])) / ship:.3f} (want {BEAM_FT / SHIP_FT:.3f})")
    return plate


def plate_p1_strike():
    """The first blow: from a ship's length away to just forward of the fore-chains."""
    plate, bow, scale = Plate(), np.array(APPROACH_BOW, dtype=float), APPROACH_SCALE
    hull = draw_ship(plate, bow, scale)
    out, ((_, _), (near_nose, near)) = approach_whales(plate, bow, scale)
    side = hull[hull[:, 1] < bow[1]]
    struck = side[np.abs(side[:, 0] - bow[0] - 0.13 * SHIP_FT * scale).argmin()]
    plate.arrow(near_nose - out * 12, struck + [-4, -5], ACCENT)
    report("p1-strike", f"whale {((near @ out).min() - FINE_STROKE / 2 - bow @ out) / scale:.1f} ft off the bow; blow {(struck[0] - bow[0]) / scale:.1f} ft behind the stem, windward side")
    return plate


def speed_arrow(plate, start, along, knots, px_per_knot):
    start = np.array(start, dtype=float)
    end = start + np.array(along) * knots * px_per_knot
    plate.arrow(start, end, TEXT, 8, 28)
    plate.lines([(start + np.array(along) * step * px_per_knot - [0, 14], start + np.array(along) * step * px_per_knot + [0, 14]) for step in range(knots)], TEXT, 4)
    return abs(end - start).max()


def plate_p1b():
    """The second blow: from directly ahead, to windward, under the cathead. The whale's distance here is not a claim."""
    plate, scale, px_per_knot = Plate(), 5, 58
    bow, right, left = np.array([1290.0, 380.0]), np.array([1.0, 0.0]), np.array([-1.0, 0.0])
    hull = draw_ship(plate, bow, scale)
    side = hull[hull[:, 1] < bow[1]]
    cathead = side[np.abs(side[:, 0] - bow[0] - 0.05 * SHIP_FT * scale).argmin()]
    nose = np.array([740.0, cathead[1]])
    whale = place(WHALE_ABOVE, nose, left, CHASE_WHALE_FT * scale, STROKE)
    plate.claim(whale)
    plate.dotted((112, nose[1]), (whale[:, 0].min() - 20, nose[1]), INFERENCE, 6, 20, 0.6)
    plate.arrow(nose + [16, 0], cathead + [-7, 0], ACCENT, 12, 42)
    ship_speed = speed_arrow(plate, (hull[:, 0].mean() + 1.5 * px_per_knot, 580), left, SHIP_KNOTS, px_per_knot)
    whale_speed = speed_arrow(plate, (whale[:, 0].mean() - 3 * px_per_knot, 580), right, WHALE_KNOTS, px_per_knot)
    report("p1b", f"ship {reach(hull, right) / scale:.1f} ft, whale {reach(whale, right, STROKE) / scale:.1f} ft; ratio {reach(whale, right, STROKE) / reach(hull, right):.3f} (want {CHASE_WHALE_FT / SHIP_FT:.3f})")
    report("p1b", f"speed arrows {whale_speed:.0f} px and {ship_speed:.0f} px; whale / ship {whale_speed / ship_speed:.2f} (want {WHALE_KNOTS / SHIP_KNOTS:.2f})")
    return plate


def draw_eye(plate, front):
    """Looks to the right; every sight line starts at its front."""
    centre, turn = np.array(front) - [30, 0], np.linspace(0, 1, 30)
    lid = np.stack([-46 + 78 * turn, 27 * np.sin(np.pi * turn) ** 0.8], axis=1)
    plate.fill(np.concatenate([centre + lid, (centre + lid * [1, -1])[::-1]]), REFERENCE)
    plate.disc(centre + [4, 0], 18, (38, 92, 116))
    plate.disc(centre + [8, 0], 9, (4, 16, 26))


def plate_p2():
    """Seen from above, because the whales lie side on: only there are both lengths and both distances true."""
    plate, scale, ground = Plate(), 4.7, 652
    eye, up = np.array([170.0, 392.0]), np.array([0.0, -1.0])
    whales = []
    for length, distance in ((NEAR_WHALE_FT, NEAR_FT), (FAR_WHALE_FT, FAR_FT)):
        stroke = STROKE if length == FAR_WHALE_FT else 0
        whales.append(place(WHALE_ABOVE, eye + [distance * scale, length * scale / 2], up, length * scale, stroke) * [1, -1] + [0, 2 * eye[1]])
    near, far = whales
    ship = place(HULL, eye + [-BEAM_FT * scale / 2, -SHIP_FT * scale / 2], -up, SHIP_FT * scale)
    plate.fill(ship, DECK_LINE, 0.4)
    plate.lines([[*ship, ship[0]]], DECK_LINE, 3)
    ends = [np.array([eye[0] + FAR_FT * scale, eye[1] + side * FAR_WHALE_FT * scale / 2]) for side in (-1, 1)]
    plate.fill([eye, *ends], ACCENT, 0.13, hole=far)
    plate.lines([(eye, end) for end in ends], ACCENT, 4)
    half_angle = np.arctan2(FAR_WHALE_FT / 2, FAR_FT)
    sweep = np.linspace(-half_angle, half_angle, 30)
    plate.lines([eye + 250 * np.stack([np.cos(sweep), np.sin(sweep)], axis=1)], ACCENT, 5)
    plate.fill(near, REFERENCE)
    plate.claim(far)
    draw_eye(plate, eye)
    plate.measure((eye[0], ground), (eye[0] + FAR_FT * scale, ground), MUTED, ticks=np.arange(10, FAR_FT, 10) * scale)
    plate.dotted((eye[0], ship[:, 1].max() + 14), (eye[0], ground - 18), MUTED, 3, 14, 0.7)
    for whale, distance, label in ((near, NEAR_FT, f"{NEAR_WHALE_FT} FT"), (far, FAR_FT, f"{FAR_WHALE_FT} FT?")):
        x = eye[0] + distance * scale
        plate.dotted((x, whale[:, 1].max() + 16), (x, ground - 18), MUTED, 3, 14, 0.7)
        plate.lines([((x, ground - 14), (x, ground + 14))], TEXT, 5)
        plate.write(f"{distance} FT", (x, ground + 24), 42, TEXT, "mt")
        plate.write(label, (x - 90, eye[1] - 60), 52, TEXT, "rm", 700)
    seen = []
    for whale, stroke in ((near, 0), (far, STROKE)):
        length = reach(whale, up, stroke)
        away = (whale[:, 0].min() + whale[:, 0].max()) / 2 - eye[0]
        seen.append((length, away, 2 * np.degrees(np.arctan2(length / 2, away))))
        report("p2", f"whale {length / scale:.1f} ft at {away / scale:.1f} ft: angle {seen[-1][2]:.2f} degrees")
    report("p2", f"angle ratio near / far {seen[0][2] / seen[1][2]:.3f}; distance ratio {seen[1][1] / seen[0][1]:.3f} (want {FAR_FT / NEAR_FT:.3f}); length ratio {seen[1][0] / seen[0][0]:.3f} (want {FAR_WHALE_FT / NEAR_WHALE_FT:.3f})")
    return plate


def draw_jaw(plate, tip, along, length, stroke, period, tint, tooth_width):
    outline = place(JAW_BESIDE, tip, along, length, stroke)
    top = np.array([point for point in JAW_BESIDE if point[1] < -0.045 and point[0] < 0.6])
    top = top[top[:, 0].argsort()]
    teeth = []
    for x in np.linspace(TEETH_FROM, TEETH_TO, TEETH):
        gum = np.interp(x, top[:, 0], top[:, 1]) - 0.004
        rise = np.array([(-0.0085, 0), (-0.0065, 0.45), (-0.001, 0.88), (0.003, 1), (0.0055, 0.85), (0.0075, 0.4), (0.0085, 0)])
        teeth.append(place(np.array([x, gum]) + rise * [1, -TOOTH_HEIGHT], tip, along, length, stroke))
    plate.lines(teeth, INFERENCE, tooth_width)
    plate.claim(outline, stroke=stroke, period=period, tint=tint)
    return outline


def draw_person(plate, foot, scale):
    figure = np.array(foot) + PERSON * scale
    plate.fill(figure, REFERENCE)
    return figure


def plate_p3():
    plate, scale, ground = Plate(), 78, 690
    right, up = np.array([1.0, 0.0]), np.array([0.0, -1.0])
    plate.lines([((130, ground + 2), (1790, ground + 2))], MUTED, 4)
    figure = draw_person(plate, (270, ground), scale)
    start = 440
    jaw = draw_jaw(plate, (start, ground - 6), right, JAW_FT * scale, STROKE, DASH_PERIOD, 0.14, 4)
    feet = np.arange(1, 17) * scale
    plate.measure((165, ground), (165, ground - PERSON_FT * scale), MUTED, ticks=feet[: PERSON_FT - 1])
    plate.measure((start, 455), (start + JAW_FT * scale, 455), MUTED, ticks=feet)
    for foot in range(2, PERSON_FT + 1, 2):
        plate.write(str(foot), (146, ground - foot * scale), 36, TEXT, "rm")
    for foot in range(0, 16, 5):
        plate.write(str(foot) if foot else "0 FT", (start + foot * scale, 432), 36, TEXT, "mb")
    jaw_px, person_px = reach(jaw, right, STROKE), reach(figure, up)
    report("p3", f"jaw {jaw_px:.1f} px = {jaw_px / scale:.2f} ft; person {person_px:.1f} px = {person_px / scale:.2f} ft; jaw / person {jaw_px / person_px:.3f} (want {JAW_FT / PERSON_FT:.3f})")
    return plate


def plate_p3b(name, body_opacity):
    plate, scale, ground, left = Plate(), 19, 690, 162
    right, up = np.array([1.0, 0.0]), np.array([0.0, -1.0])
    length = BODY_FT * scale
    top = 150 - WHALE_BESIDE[:, 1].min() * length
    body = place(WHALE_BESIDE, (left, top), right, length, STROKE)
    plate.claim(body, body_opacity, tint=0.08)
    tilt = heading(-8.5)
    jaw = draw_jaw(plate, (left + 0.092 * length, top + 0.047 * length), tilt, ASSUMED_JAW_SHARE * length, 4, 20, 0.35, 2)
    jaw_px, body_px = reach(jaw, tilt, 4), reach(body, right, STROKE)
    plate.measure((left, ground), (left + body_px, ground), MUTED, ticks=np.arange(10, BODY_FT, 10) * scale)
    for foot in (0, 20, 40, 60, BODY_FT):
        plate.write(f"{foot} FT?" if foot == BODY_FT else f"{foot} FT", (left + foot * scale, ground + 22), 36, TEXT, "mt")
    figure = draw_person(plate, (1560, ground - 2), scale)
    person_px = reach(figure, up)
    report(name, f"body {body_px:.1f} px = {body_px / scale:.2f} ft; jaw {jaw_px:.1f} px = {jaw_px / scale:.2f} ft; jaw / body {jaw_px / body_px:.4f} (assumed {ASSUMED_JAW_SHARE:.4f})")
    report(name, f"body / person {body_px / person_px:.2f} (want {BODY_FT / PERSON_FT:.2f}); jaw / person {jaw_px / person_px:.3f} (want {JAW_FT / PERSON_FT:.3f})")
    return plate


def plate_strip(name, whole_body):
    """The claim along the top only, so that the captions below stand on a clean ground."""
    plate, right, tilt = Plate(), np.array([1.0, 0.0]), heading(-8.5)
    if whole_body:
        length = BODY_FT * 14
        start = np.array([(FRAME[0] - length) / 2, 110 - WHALE_BESIDE[:, 1].min() * length])
        body = place(WHALE_BESIDE, start, right, length, STROKE)
        plate.claim(body, 0.85, tint=0.08)
        jaw = draw_jaw(plate, start + np.array([0.092, 0.047]) * length, tilt, ASSUMED_JAW_SHARE * length, 4, 20, 0.35, 2)
        report(name, f"jaw / body {reach(jaw, tilt, 4) / reach(body, right, STROKE):.4f} (assumed {ASSUMED_JAW_SHARE:.4f})")
        return plate
    length = JAW_FT * 70
    jaw = draw_jaw(plate, ((FRAME[0] - length) / 2, 310), right, length, STROKE, DASH_PERIOD, 0.14, 4)
    report(name, f"jaw {reach(jaw, right, STROKE) / 70:.2f} ft (want {JAW_FT:.2f})")
    return plate


SUMMARY_TOP, SUMMARY_ROW, SUMMARY_ROWS = 170, 180, 3
# The scenes pan along this plate at one zoom, so that the rules stay under the captions, focused on the row at 440.
SUMMARY_ZOOM, SUMMARY_FOCUS = 1.2, 440
SEA, SEA_CROP, SEA_DARK, SEA_LIGHT = "shot-open-sea-empty.mp4", (0, 420, 1000, 983), (2, 14, 24), (50, 88, 105)


def dim_sea():
    """Our own water, dark enough for captions, so that the pan is visible behind a table that stands still."""
    with tempfile.TemporaryDirectory() as folder:
        frame = Path(folder) / "sea.png"
        run_ffmpeg("-ss", "5", "-i", str(ASSETS / SEA), "-frames:v", "1", str(frame))
        with Image.open(frame) as picture:
            water = np.asarray(picture.convert("L").crop(SEA_CROP), dtype=float)
    light = ((water - water.min()) / np.ptp(water))[:, :, None]
    picture = Image.fromarray((np.array(SEA_DARK) * (1 - light) + np.array(SEA_LIGHT) * light).astype(np.uint8))
    return picture.resize((FRAME[0] * OVERSAMPLE, FRAME[1] * OVERSAMPLE), Image.BICUBIC)


def plate_summary():
    """An empty table; the three lengths are captions of the scene, so each one keeps its fact and its cue."""
    plate, right = Plate(dim_sea()), FRAME[0]
    rules = SUMMARY_FOCUS + (SUMMARY_TOP + SUMMARY_ROW * np.arange(SUMMARY_ROWS + 1) - SUMMARY_FOCUS) / SUMMARY_ZOOM
    plate.fill([(0, rules[0]), (right, rules[0]), (right, rules[-1]), (0, rules[-1])], PANEL, 0.75)
    plate.lines([((0, y), (right, y)) for y in rules[1:-1]], RULE, 3)
    plate.lines([((0, y), (right, y)) for y in rules[[0, -1]]], MUTED, 3)
    return plate


# Invented rows. The heading on the plate says so, and no year, ship, name or place is given.
HEADING, COLUMNS = "EXAMPLE ENTRIES, NOT REAL RECORDS", (("DATE", 300), ("SPECIES", 560), ("SEX", 880), ("LENGTH (FT)", 1110))
ENTRIES = (("JAN 4", "M", 47), ("JAN 4", "F", 31), ("JAN 9", "M", 58), ("JAN 15", "M", 44), ("JAN 22", "F", 29), ("FEB 2", "M", 56), ("FEB 3", "M", 42), ("FEB 11", "M", 49))
# The new number, or None for a small whale lifted to the legal minimum: that length is not in the evidence lock, so it stays a word.
EDITS = {1: None, 2: 51, 4: None, 5: 50}
TABLE, HEAD_HEIGHT, ROW_HEIGHT = (260, 150, 1660), 66, 63


def plate_p4(edited):
    plate = Plate()
    left, top, right = TABLE
    bottom = top + HEAD_HEIGHT + ROW_HEIGHT * len(ENTRIES)
    corners = lambda y0, y1: [(left, y0), (right, y0), (right, y1), (left, y1)]
    plate.fill(corners(top, bottom), PANEL, 0.92)
    plate.fill(corners(top, top + HEAD_HEIGHT), RULE, 0.55)
    rows = top + HEAD_HEIGHT + ROW_HEIGHT * np.arange(len(ENTRIES))
    plate.lines([((left, y), (right, y)) for y in rows[1:]], RULE, 2)
    plate.lines([((x - 40, top), (x - 40, bottom)) for _, x in COLUMNS[1:]], RULE, 2)
    plate.lines([((left, y), (right, y)) for y in (top, rows[0], bottom)], MUTED, 3)
    plate.write(HEADING, (left, top - 22), 68, TEXT, "ls", 700)
    for title, x in COLUMNS:
        plate.write(title, (x, top + HEAD_HEIGHT / 2), 38, QUIET, "lm", 700)
    for index, (y, (date, sex, length)) in enumerate(zip(rows + ROW_HEIGHT / 2 + 1, ENTRIES)):
        changed = edited and index in EDITS
        for text, (_, x) in zip((date, "SPERM WHALE", sex), COLUMNS):
            plate.write(text, (x, y), 42, TEXT, "lm")
        x = COLUMNS[-1][1]
        width = plate.write(str(length), (x, y), 44, QUIET if changed else TEXT, "lm", 700)
        if changed:
            plate.lines([((x - 10, y + 5), (x + width + 10, y - 7))], ACCENT, 3)
            plate.arrow((x + width + 32, y - 1), (x + width + 86, y - 1), ACCENT, 5, 18)
            plate.write("LEGAL MINIMUM" if EDITS[index] is None else str(EDITS[index]), (x + width + 108, y), 44, ACCENT, "lm", 700)
    return plate


PLATES = {
    "p1": (plate_p1, "Diagram from above, to scale; bearing of the whale chosen for the picture"),
    "p1-strike": (plate_p1_strike, "Diagram from above, to scale; bearing of the whale chosen for the picture"),
    "p1b": (plate_p1b, "Diagram from above, lengths and speed arrows to scale; distance between ship and whale not to scale"),
    "p2": (plate_p2, "Diagram from above, lengths and distances to scale"),
    "p3": (plate_p3, "Diagram of a claim, lengths to scale; shape of the jaw drawn by us"),
    "p3b": (lambda: plate_p3b("p3b", 0.85), "Diagram of a claim with assumed proportions, lengths to scale"),
    "p3b-faded": (lambda: plate_p3b("p3b-faded", 0.3), "Diagram of a claim with assumed proportions, lengths to scale"),
    "p3-strip": (lambda: plate_strip("p3-strip", whole_body=False), "Diagram of a claim, shape of the jaw drawn by us"),
    "p3b-strip": (lambda: plate_strip("p3b-strip", whole_body=True), "Diagram of a claim with assumed proportions"),
    "summary": (plate_summary, "Empty table drawn over a darkened frame of shot-open-sea-empty.mp4, also made in this project"),
    "p4": (lambda: plate_p4(edited=False), "Table with invented example rows, not real records"),
    "p4b": (lambda: plate_p4(edited=True), "Table with invented example rows, not real records"),
}


def main():
    parser = argparse.ArgumentParser(description="Draw the plates into public/assets, each with a rights entry.")
    parser.add_argument("--only", action="append", choices=PLATES)
    for name in parser.parse_args().only or PLATES:
        draw, changes = PLATES[name]
        file = f"shot-og18-plate-{name}.png"
        draw().save(file)
        record_rights(file, {**OWN_WORK, "source": "Drawn in this project with Python", "changes": changes})
    print("\n".join(MEASURED))


if __name__ == "__main__":
    main()
