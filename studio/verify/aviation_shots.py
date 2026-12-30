"""Data rules for aviation shots: kinds, cards, drawings, pages, government credits and texts."""

import re

from PIL import Image

from .data import cue_seconds
from .shots import rights_entry


FPS = 30
SHOT_KINDS = ('file', 'page', 'drawing', 'card')
CARD_LIMIT = 6
FADE_SECONDS = .3
TEXT_GONE_SECONDS = .4
FILE_TEXT_WORDS = 4
DRAWING_NOTES = ('SCHEMATIC', 'REDRAWN', 'ILLUSTRATIVE')
FIGURE = re.compile(r'\bFIG(?:URE)?\.?\s*\d+[A-Z]?\b', re.IGNORECASE)
REPORT_WORD = re.compile(r'[A-Za-z]{2,}')
FADE_FRAMES = 9
GOV_LICENCES = {'Public domain (US government work)': 'PUBLIC DOMAIN',
                'Gov public use permitted (NTRS)': 'GOV PUBLIC USE PERMITTED'}
THOUSANDS = re.compile(r"(?<![\d.,])\d{1,3}(?:[,   ' ]\d{3})+(?!\d)")


def present_kinds(shot):
    return [kind for kind in SHOT_KINDS if kind in shot]


def valid_kind_value(shot, kind):
    if kind == 'card':
        return shot[kind] is True
    return isinstance(shot[kind], str) and bool(shot[kind])


def shot_kind(shot):
    present = present_kinds(shot)
    return present[0] if len(present) == 1 and valid_kind_value(shot, present[0]) else None


def aviation_scene(scene):
    return scene.get('look') == 'aviation' or any(
        shot_kind(shot) in ('page', 'drawing', 'card') or shot.get('fit') == 'contain'
        for shot in scene.get('shots', []))


def cue_frame(seconds):
    return None if seconds is None else round(seconds * FPS)


def shot_frames(scene, words, lead_in, last_frame):
    """First and last frame index of each shot under the aviation timing rule."""
    firsts = [0]
    for shot in scene.get('shots', [])[1:]:
        cue = shot.get('cue')
        firsts.append(cue_frame(resolved(scene, words, lead_in, cue)) if cue and words is not None else None)
    spans = []
    for index, first in enumerate(firsts):
        following = firsts[index + 1] if index + 1 < len(firsts) else None
        spans.append((first, following, index + 1 == len(firsts)))
    return [(first, following if following is not None else (last_frame if last else None))
            for first, following, last in spans]


def kind_checks(scene):
    rows = []
    for index, shot in enumerate(scene.get('shots', [])):
        present = present_kinds(shot)
        measured = {kind: shot[kind] for kind in present} or 'none'
        rows.append((f'shot.{index}.kind', measured, 'exactly one of file, page, drawing (text) or card: true', 0,
                     shot_kind(shot) is not None))
    return rows


def resolved(scene, words, lead_in, name):
    try:
        return cue_seconds(scene, words, lead_in, name)
    except (KeyError, TypeError):
        return None


def cue_checks(scene, timing):
    """Every cue a shot names must resolve to a spoken word."""
    words, lead_in = timing
    references = []
    for index, shot in enumerate(scene.get('shots', [])):
        for key in ('cue', 'highlightCue'):
            if shot.get(key) is not None:
                references.append((f'shot.{index}.{key}', shot[key]))
        steps = shot.get('steps') if isinstance(shot.get('steps'), list) else []
        for position, step in enumerate(steps):
            references.append((f'shot.{index}.steps.{position}', step))
    rows = []
    for where, name in references:
        if words is None:
            rows.append((f'data.cue.{where}', None, 'resolvable cue', 0, False, 'no word timings'))
            continue
        seconds = resolved(scene, words, lead_in, name)
        rows.append((f'data.cue.{where}', name if seconds is None else round(seconds, 3),
                     'cue that resolves to a spoken word', 0, seconds is not None))
    return rows


def card_checks(scene, spans):
    rows = []
    for index, shot in enumerate(scene.get('shots', [])):
        if shot_kind(shot) != 'card':
            continue
        extras = [key for key in ('credit', 'note', 'shade') if key in shot]
        rows.append((f'shot.{index}.card_extras', extras, [], 0, not extras))
        first, end = spans[index]
        length = None if first is None or end is None else (end - first) / FPS
        rows.append((f'shot.{index}.card_length', length, f'<= {CARD_LIMIT} s', 0,
                     length is not None and length <= CARD_LIMIT))
    return rows


def drawing_checks(scene):
    rows = []
    for index, shot in enumerate(scene.get('shots', [])):
        if shot_kind(shot) != 'drawing':
            continue
        note = shot.get('note') or ''
        rows.append((f'shot.{index}.drawing_note', note or 'absent', ' or '.join(DRAWING_NOTES), 0,
                     any(word in note for word in DRAWING_NOTES)))
        if 'REDRAWN' in note:
            credit = shot.get('credit') or ''
            report = FIGURE.sub('', credit)
            named = bool(FIGURE.search(credit)) and bool(REPORT_WORD.search(report))
            rows.append((f'shot.{index}.redrawn_credit', credit or 'absent', 'names a report and a figure', 0, named))
    return rows


def credit_names(rights):
    licence = rights['licence']
    if licence in GOV_LICENCES:
        return [rights['author'], GOV_LICENCES[licence]]
    if '1909' in licence:
        licence = '1909'
    elif licence.startswith('CC0'):
        licence = 'CC0'
    return [rights['author'], licence]


def page_checks(root, scene):
    rows = []
    for index, shot in enumerate(scene.get('shots', [])):
        if shot_kind(shot) != 'page':
            continue
        path = root / 'public' / shot['page']
        if shot.get('highlightCue') is not None:
            rows.append((f'shot.{index}.highlight_declared', 'highlight' in shot, 'highlightCue comes with a highlight',
                         0, isinstance(shot.get('highlight'), list) and len(shot['highlight']) == 4))
        rows.append((f'shot.{index}.page_file', str(path) if path.is_file() else 'absent', 'existing page image', 0,
                     path.is_file()))
        if path.is_file():
            with Image.open(path) as image:
                size = list(image.size)
            rows.append((f'shot.{index}.page_size', size, shot.get('pageSize'), 0, size == shot.get('pageSize')))
        rights = rights_entry(root, shot['page'])
        rows.append((f'shot.{index}.rights', rights['file'] if rights else 'absent', shot['page'].removeprefix('assets/'),
                     0, rights is not None))
        credit = shot.get('credit') or ''
        if rights is None:
            rows.append((f'shot.{index}.attribution', credit or 'absent', 'rights entry', 0, False))
            continue
        expected = credit_names(rights)
        rows.append((f'shot.{index}.attribution', credit or 'absent', expected, 0,
                     all(part.casefold() in credit.casefold() for part in expected)))
    return rows


def government_checks(root, scene):
    rows = []
    for index, shot in enumerate(scene.get('shots', [])):
        source = shot.get('file') or shot.get('page')
        rights = rights_entry(root, source) if isinstance(source, str) else None
        if rights is None or rights.get('licence') not in GOV_LICENCES:
            continue
        credit = shot.get('credit') or ''
        expected = [rights['author'], GOV_LICENCES[rights['licence']]]
        rows.append((f'shot.{index}.gov_credit', credit or 'absent', expected, 0,
                     all(part.casefold() in credit.casefold() for part in expected)))
    return rows


def text_interval(scene, entry, timing, last_frame):
    """Frames [start, end) during which a text may be visible."""
    words, lead_in = timing
    start = cue_frame(resolved(scene, words, lead_in, entry['cue'])) if entry.get('cue') else 0
    end = last_frame + 1
    if entry.get('until'):
        until = resolved(scene, words, lead_in, entry['until'])
        end = None if until is None else cue_frame(until + TEXT_GONE_SECONDS)
    return start, end


def visible_frames(spans, index, last_frame):
    """A shot stays visible under the next one until that one is opaque."""
    first, end = spans[index]
    if None in (first, end):
        return None
    return first, (last_frame + 1 if index + 1 == len(spans) else end + FADE_FRAMES)


def text_checks(scene, timing, spans, last_frame):
    rows = []
    shots = scene.get('shots', [])
    for index, entry in enumerate(scene.get('texts', [])):
        separated = THOUSANDS.findall(entry['text'])
        rows.append((f'text.{index}.separators', separated, [], 0, not separated))
        start, end = text_interval(scene, entry, timing, last_frame)
        on_files = []
        for shot_index, shot in enumerate(shots):
            window = visible_frames(spans, shot_index, last_frame)
            if (shot_kind(shot) == 'file' and None not in (start, end) and window
                    and start < window[1] and end > window[0]):
                on_files.append(shot_index)
        if not on_files:
            continue
        count = len([word for word in entry['text'].split(' ') if word])
        rows.append((f'text.{index}.words', count, f'<= {FILE_TEXT_WORDS} on shot {on_files}', 0,
                     count <= FILE_TEXT_WORDS))
    return rows


def aviation_data_checks(root, scene, timing, last_frame):
    spans = shot_frames(scene, timing[0], timing[1], last_frame)
    rows = kind_checks(scene) + cue_checks(scene, timing) + card_checks(scene, spans) + drawing_checks(scene)
    rows += page_checks(root, scene) + government_checks(root, scene)
    if scene.get('look') == 'aviation':
        rows += text_checks(scene, timing, spans, last_frame)
    return rows
