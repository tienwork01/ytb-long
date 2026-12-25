import numpy as np
from PIL import Image, ImageFilter

from .scale import colour_mask, component_boxes


TEXT_HEIGHT = 80
LETTER_GAP = 64
TEXT_PADDING = 8
TONES = {'plain': np.array([246, 248, 249]), 'quiet': np.array([190, 203, 211]),
         'accent': np.array([246, 205, 142])}


def text_region_bounds(frame, entry, before=None):
    x, y = entry['at']
    height = max(TEXT_HEIGHT, int(entry.get('size', 60) * 1.35))
    band = frame[y:min(frame.shape[0], y + height), x:]
    if not band.size:
        return y, y, x, x
    letters = letter_mask(band, entry)
    if before is not None:
        prior = before[y:min(frame.shape[0], y + height), x:]
        letters &= np.max(np.abs(band.astype(np.int16) - prior.astype(np.int16)), axis=2) > 12
    columns = np.flatnonzero(letters.any(axis=0))
    if not columns.size or columns[0] > LETTER_GAP:
        return y, y, x, x
    gaps = np.flatnonzero(np.diff(columns) > LETTER_GAP)
    last = columns[gaps[0]] if gaps.size else columns[-1]
    selected = letters[:, :last + 1]
    rows, selected_columns = np.nonzero(selected)
    left = max(0, x + int(selected_columns.min()) - TEXT_PADDING)
    right = min(frame.shape[1], x + int(selected_columns.max()) + TEXT_PADDING + 1)
    top = max(0, y + int(rows.min()) - TEXT_PADDING)
    bottom = min(frame.shape[0], y + int(rows.max()) + TEXT_PADDING + 1)
    return top, bottom, left, right


def text_region(frame, entry, before=None):
    top, bottom, left, right = text_region_bounds(frame, entry, before)
    return frame[top:bottom, left:right]


def letter_mask(region, entry=None):
    tone = TONES[(entry or {}).get('tone', 'plain')]
    return np.max(np.abs(region.astype(np.int16) - tone), axis=2) <= 45


def changed_letters(frame, entry, before=None):
    top, bottom, left, right = text_region_bounds(frame, entry, before)
    region = frame[top:bottom, left:right]
    letters = letter_mask(region, entry)
    if before is not None:
        previous = before[top:bottom, left:right]
        letters &= np.max(np.abs(region.astype(np.int16) - previous.astype(np.int16)), axis=2) > 12
    return region, letters


def text_visible(frame, entry, before=None):
    region, letters = changed_letters(frame, entry, before)
    return region.size > 0 and bool(np.any(letters.sum(axis=1) >= 2))


def text_measure(frame, entry, before=None):
    region, letters = changed_letters(frame, entry, before)
    if region.size == 0:
        return {'height': 0, 'opacity': 0, 'contrast': 'absent', 'overlap': 0}
    rows = np.flatnonzero(letters.sum(axis=1) >= 2)
    if not rows.size:
        return {'height': 0, 'opacity': 0, 'contrast': 'absent', 'overlap': 0}
    pixels = region.astype(np.float32) / 255
    linear = np.where(pixels <= .04045, pixels / 12.92, ((pixels + .055) / 1.055) ** 2.4)
    luminance = linear @ np.array([.2126, .7152, .0722], dtype=np.float32)
    tone = TONES[entry.get('tone', 'plain')]
    cores = letters & (np.max(np.abs(region.astype(np.int16) - tone), axis=2) <= 20)
    rim = np.asarray(Image.fromarray(cores.astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(9))) > 0
    letter_cores = np.max(np.abs(region.astype(np.int16) - tone), axis=2) <= 20
    background = luminance[~rim & ~letter_cores]
    contrast = (float(np.median(luminance[cores])) + .05) / (float(np.percentile(background, 95)) + .05) if background.size and cores.any() else 'absent'
    item_mask = np.zeros(letters.shape, dtype=bool)
    for evidence in ('fossil', 'inference', 'faint'):
        item_mask |= colour_mask(region, evidence)
    item_mask = item_mask & ~rim
    overlap = sum(area for left, right, top, bottom, area in component_boxes(item_mask)
                  if area >= 12 and right - left >= 3 and bottom - top >= 3)
    opacity = float(np.median(np.min(region[letters].astype(np.float32) / tone, axis=1)) * 255)
    return {'height': int(rows[-1] - rows[0] + 1),
            'opacity': opacity,
            'contrast': contrast, 'overlap': overlap}


def final_text_checks(frame, scene, measures=None, before=None):
    checks = []
    for index, entry in enumerate(scene.get('texts', [])):
        measure = measures.get(index) if measures is not None else text_measure(frame, entry, None if before is None else before.get(index))
        name = f'text.{index}'
        if measure is None:
            measure = {'height': 0, 'contrast': 'absent', 'overlap': 0}
        minimum = 33 if 'size' in entry else 40
        checks += [(f'{name}.height', measure['height'], f'>= {minimum} px', 0, measure['height'] >= minimum),
                   (f'{name}.contrast', measure['contrast'], '>= 4.5:1', 0,
                    measure['contrast'] != 'absent' and measure['contrast'] is not None and measure['contrast'] >= 4.5)]
        if scene.get('kind') == 'lengths':
            checks.append((f'{name}.overlap', measure['overlap'], 0, 0, measure['overlap'] == 0))
    return checks
