"""Read rendered lettering from the final decoded scene frame."""

import re
import unicodedata
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps

from .scale import component_boxes
from .text_pixels import TONES, text_region_bounds


TESSDATA = Path(__file__).resolve().with_name('tessdata').as_posix() + '/'
PAD = 12
SMALL_PRINT_TONE = (188, 190, 190)


def normalize(value):
    return ''.join({'×': 'x', '≈': '=', '~': '=', '–': '-'}.get(char, char)
                   for char in value.casefold() if not char.isspace())


def headline_matches(read, expected):
    # The OCR model reads a lone capital I as "|" in this condensed font. Accept that only for
    # the whole word at the same position as a lone I in the expected text.
    words, wanted = read.split(), expected.split()
    if len(words) == len(wanted):
        words = [want if want.strip('"\'“”‘’.,:;!?()') == 'I' and word == want.replace('I', '|') else word
                 for word, want in zip(words, wanted)]
    return normalize(' '.join(words)) == normalize(expected)


def edit_distance(left, right):
    costs = list(range(len(right) + 1))
    for row, char in enumerate(left, 1):
        updated = [row]
        for column, other in enumerate(right, 1):
            updated.append(min(updated[-1] + 1, costs[column] + 1,
                               costs[column - 1] + (char != other)))
        costs = updated
    return costs[-1]


def small_print_matches(read, expected):
    actual = unicodedata.normalize('NFKD', normalize(read))
    wanted = unicodedata.normalize('NFKD', normalize(expected))
    actual = ''.join(char for char in actual if not unicodedata.combining(char))
    wanted = ''.join(char for char in wanted if not unicodedata.combining(char))
    actual = re.sub(r'cc[o0]\b', 'cc0', actual)
    wanted = re.sub(r'cc[o0]\b', 'cc0', wanted)
    if not actual or re.findall(r'\d', actual) != re.findall(r'\d', wanted):
        return False
    letters = lambda value: ''.join(char for char in value if char.isalpha())
    actual_letters, wanted_letters = letters(actual), letters(wanted)
    return edit_distance(actual_letters, wanted_letters) <= .05 * len(wanted_letters)


def white_letters(frame, bounds, scale=1):
    top, bottom, left, right = bounds
    region = frame[top:bottom, left:right]
    if not region.size:
        return Image.new('L', (1, 1), 255)
    dark = 255 - np.min(region, axis=2)
    image = Image.fromarray(dark.astype(np.uint8), 'L')
    if scale > 1:
        image = image.resize((image.width * scale, image.height * scale), Image.Resampling.LANCZOS)
    return image


def isolated_images(frame, bounds, tone):
    top, bottom, left, right = bounds
    region = frame[top:bottom, left:right]
    if not region.size:
        blank = Image.new('RGB', (1, 1), 'white')
        return blank, blank.convert('L')
    matches = np.max(np.abs(region.astype(np.int16) - tone), axis=2) <= 45
    rows, columns = np.nonzero(matches)
    if not rows.size:
        blank = Image.new('RGB', (1, 1), 'white')
        return blank, blank.convert('L')
    y0, y1 = max(0, int(rows.min()) - 5), min(region.shape[0], int(rows.max()) + 6)
    x0, x1 = max(0, int(columns.min()) - 5), min(region.shape[1], int(columns.max()) + 6)
    crop = region[y0:y1, x0:x1]
    colour = ImageOps.expand(Image.fromarray(crop), border=20, fill='white')
    gray = Image.fromarray((255 - np.min(crop, axis=2)).astype(np.uint8), 'L')
    gray = gray.resize((gray.width * 2, gray.height * 2), Image.Resampling.LANCZOS)
    return colour, ImageOps.expand(gray, border=20, fill=255)


def credit_letters(frame, bounds):
    top, bottom, left, right = bounds
    region = frame[top:bottom, left:right]
    red, green, blue = region.astype(np.int16).transpose(2, 0, 1)
    candidate = (red >= 130) & (blue - red <= 35) & (green - red <= 25)
    letters = np.zeros(candidate.shape, dtype=bool)
    for x0, x1, y0, y1, area in component_boxes(candidate):
        if 7 <= y1 - y0 <= 35 and area >= 4:
            letters[y0:y1, x0:x1] |= candidate[y0:y1, x0:x1]
    image = Image.fromarray((255 - letters.astype(np.uint8) * 255), 'L')
    return image.resize((image.width * 3, image.height * 3), Image.Resampling.LANCZOS)


def small_print_image(frame, kind, expected):
    height, width = frame.shape[:2]
    if kind == 'credit':
        top, bottom, left, right = max(0, height - 130), height - 25, 60, min(width, 1200)
    elif kind == 'disclosure':
        top, bottom, left, right = small_print_bounds(frame, kind)
    else:
        top, bottom = 30, min(height, 125)
        right = min(width, 1835)
        left = max(width // 3, right - max(460, int(len(expected) * 19)))
    region = frame[top:bottom, left:right].astype(np.int16)
    difference = np.max(np.abs(region - SMALL_PRINT_TONE), axis=2)
    spread = np.ptp(region, axis=2)
    letters = (difference <= 38) & (spread <= 32) & (np.min(region, axis=2) >= 145)
    bright = (np.min(region, axis=2) >= 225) & (spread <= 25)
    if bright.sum() > max(25, letters.sum() * .5):
        letters = bright
    filtered = np.zeros(letters.shape, dtype=bool)
    for x0, x1, y0, y1, area in component_boxes(letters):
        if 5 <= y1 - y0 <= 36 and area >= 3:
            filtered[y0:y1, x0:x1] |= letters[y0:y1, x0:x1]
    image = Image.fromarray((255 - filtered.astype(np.uint8) * 255), 'L')
    return image.resize((image.width * 3, image.height * 3), Image.Resampling.LANCZOS)


def headline_bounds(frame, entry, before=None):
    top, bottom, left, right = text_region_bounds(frame, entry, before)
    return (max(0, top - PAD + 8), min(frame.shape[0], bottom + PAD - 8),
            max(0, left - PAD + 8), min(frame.shape[1], right + PAD - 8))


def small_print_bounds(frame, kind):
    height, width = frame.shape[:2]
    if kind == 'disclosure':
        bottom, left = min(height, 140), width // 3
        region = frame[:bottom, left:]
        letters = (np.min(region, axis=2) >= 120) & (
            np.max(region, axis=2) - np.min(region, axis=2) <= 45)
        columns = np.flatnonzero(letters.sum(axis=0) >= 2)
        if columns.size:
            groups = np.split(columns, np.flatnonzero(np.diff(columns) > 50) + 1)
            group = groups[-1]
            left += max(0, int(group[0]) - PAD)
            row_pixels = letters[:, group[0]:group[-1] + 1]
            rows = np.flatnonzero(row_pixels.sum(axis=1) >= 2)
            if rows.size:
                bands = np.split(rows, np.flatnonzero(np.diff(rows) > PAD) + 1)
                band = bands[0]
                return (max(0, int(band[0]) - PAD), min(height, int(band[-1]) + PAD + 1), left, width)
        return (0, bottom, left, width)
    if kind == 'note':
        return (0, min(height, 140), width // 3, width)
    return (max(0, height - 160), height, 0, min(width, 1300))


def read_checks(frame, scene, before=None):
    checks = []
    if not scene.get('texts') and not any(scene.get(key) for key in ('disclosure', 'credit', 'note')):
        return checks
    try:
        from tesserocr import PyTessBaseAPI, PSM, RIL
        engine = PyTessBaseAPI(path=TESSDATA, lang='eng')
    except (ImportError, OSError, RuntimeError) as error:
        for index, entry in enumerate(scene.get('texts', [])):
            checks.append((f'text.{index}.read', None, entry['text'], 0, False, str(error)))
        for kind in ('disclosure', 'credit', 'note'):
            if scene.get(kind):
                checks.append((f'text.{kind}.read', None, scene[kind], 'digits exact; letters <= 5% edits', False, str(error)))
        return checks
    try:
        for index, entry in enumerate(scene.get('texts', [])):
            wanted = entry['text']
            current_bounds = headline_bounds(frame, entry)
            prior = (before or {}).get(index)
            bounds_options = [headline_bounds(frame, entry, prior)] if prior is not None else []
            if current_bounds not in bounds_options:
                bounds_options.append(current_bounds)
            read = ''
            for bounds in bounds_options:
                image = white_letters(frame, bounds)
                engine.SetPageSegMode(PSM.SINGLE_LINE)
                engine.SetImage(image)
                read = engine.GetUTF8Text().strip()
                if not headline_matches(read, wanted):
                    boxes = [box for _, box, _, _ in engine.GetComponentImages(RIL.WORD, True)]
                    if len(boxes) > 1:
                        parts = []
                        for box in boxes:
                            left, top, width, height = (box[key] for key in ('x', 'y', 'w', 'h'))
                            crop = image.crop((max(0, left - 3), max(0, top - 3),
                                               min(image.width, left + width + 3),
                                               min(image.height, top + height + 3)))
                            engine.SetPageSegMode(PSM.SINGLE_WORD)
                            engine.SetImage(crop)
                            parts.append(engine.GetUTF8Text().strip())
                        alternate = ' '.join(parts)
                        if headline_matches(alternate, wanted):
                            read = alternate
                if not headline_matches(read, wanted):
                    colour, gray = isolated_images(frame, bounds, TONES[entry.get('tone', 'plain')])
                    for mode, candidate in ((PSM.SINGLE_LINE, colour), (PSM.SINGLE_WORD, gray)):
                        engine.SetPageSegMode(mode)
                        engine.SetImage(candidate)
                        alternate = engine.GetUTF8Text().strip()
                        if headline_matches(alternate, wanted):
                            read = alternate
                            break
                if headline_matches(read, wanted):
                    break
            checks.append((f'text.{index}.read', read, entry['text'], 0,
                           bool(read) and headline_matches(read, wanted)))
        for kind in ('disclosure', 'credit', 'note'):
            if not scene.get(kind):
                continue
            engine.SetPageSegMode(PSM.SINGLE_BLOCK if kind == 'credit' else PSM.SINGLE_LINE)
            engine.SetImage(small_print_image(frame, kind, scene[kind]))
            read = engine.GetUTF8Text().strip()
            if kind == 'note' and not small_print_matches(read, scene[kind]):
                image, _ = isolated_images(frame, small_print_bounds(frame, kind), SMALL_PRINT_TONE)
                engine.SetImage(image)
                alternate = engine.GetUTF8Text().strip()
                if small_print_matches(alternate, scene[kind]):
                    read = alternate
            if kind == 'credit' and not small_print_matches(read, scene[kind]):
                height, width = frame.shape[:2]
                bounds = (max(0, height - 100), height - 24, 0, min(width, 1300))
                engine.SetImage(white_letters(frame, bounds, scale=3))
                plain_read = engine.GetUTF8Text().strip()
                if small_print_matches(plain_read, scene[kind]):
                    read = plain_read
                else:
                    bounds = (max(0, height - 160), height - 24, 0, min(width, 1300))
                    engine.SetImage(credit_letters(frame, bounds))
                    filtered_read = engine.GetUTF8Text().strip()
                    if small_print_matches(filtered_read, scene[kind]):
                        read = filtered_read
            if kind == 'disclosure' and not small_print_matches(read, scene[kind]):
                engine.SetImage(white_letters(frame, small_print_bounds(frame, kind), scale=3))
                read = engine.GetUTF8Text().strip()
            checks.append((f'text.{kind}.read', read, scene[kind], 'digits exact; letters <= 5% edits',
                           small_print_matches(read, scene[kind])))
    finally:
        engine.End()
    return checks
