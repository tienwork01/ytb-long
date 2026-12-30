"""Shared helpers for aviation frame checks: overlay exclusion, rectangles and small print."""

import numpy as np

from .reading import read_checks


FPS = 30
FADE_FRAMES = 9
TEXT_MARGIN = 20
CREDIT_ZONE = (135, 20, 1300)
NOTE_CORNER = (420, 800)
DISCLOSURE_ZONE = 140
CHANGE_THRESHOLD = 24


def text_rectangle(entry):
    """Generous screen rectangle [x0, y0, x1, y1] a text may cover."""
    x, y = entry['at']
    size = entry.get('size', 60)
    return (max(0, x - TEXT_MARGIN), max(0, y - TEXT_MARGIN),
            int(x + len(entry['text']) * size * .75 + TEXT_MARGIN), int(y + size * 1.5 + TEXT_MARGIN))


def overlay_mask(scene, shot, shape):
    """Pixels where texts and small print may sit; no picture rule is measured there."""
    height, width = shape[:2]
    excluded = np.zeros((height, width), dtype=bool)
    for entry in scene.get('texts', []):
        if 'at' not in entry:
            continue
        left, top, right, bottom = text_rectangle(entry)
        excluded[top:bottom, left:right] = True
    if shot.get('credit') or scene.get('credit'):
        excluded[height - CREDIT_ZONE[0]:height - CREDIT_ZONE[1], :CREDIT_ZONE[2]] = True
    if shot.get('note'):
        excluded[:NOTE_CORNER[0], width - NOTE_CORNER[1]:] = True
    if scene.get('disclosure'):
        excluded[:DISCLOSURE_ZONE, width // 3:] = True
    return excluded


def rectangle_mask(shape, rectangle, margin):
    left, top, width, height = rectangle
    mask = np.zeros(shape[:2], dtype=bool)
    mask[max(0, int(top - margin)):max(0, int(np.ceil(top + height + margin))),
         max(0, int(left - margin)):max(0, int(np.ceil(left + width + margin)))] = True
    return mask


def renamed(rows, index):
    return [(row[0].replace('text.', f'shot.{index}.'), *row[1:]) for row in rows]


def small_print_rows(frame, shot, index):
    scene = {'kind': 'shots', 'credit': shot.get('credit'), 'note': shot.get('note')}
    return renamed(read_checks(frame, scene), index)


def half(frame):
    height, width = frame.shape[0] // 2 * 2, frame.shape[1] // 2 * 2
    return frame[:height, :width].reshape(height // 2, 2, width // 2, 2, 3).mean(axis=(1, 3), dtype=np.float32)


def changed(left, right):
    return np.max(np.abs(left - right), axis=2) > CHANGE_THRESHOLD
