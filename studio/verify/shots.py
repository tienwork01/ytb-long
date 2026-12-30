"""Verify full-screen source pictures and their per-shot attribution."""

from pathlib import Path
from fractions import Fraction
from io import BytesIO
import re
import subprocess

import numpy as np
from PIL import Image, ImageFilter

from .data import cue_seconds, read_json
from .media import FPS, probe, run_remotion
from .reading import SMALL_PRINT_TONE, isolated_images, read_checks, small_print_bounds, white_letters


THUMBNAIL = (320, 180)


def decoded_frame(path, seconds):
    command = run_remotion('ffmpeg', [
        '-loglevel', 'error', '-i', str(path), '-ss', str(max(0, seconds)),
        '-frames:v', '1', '-vf', 'scale=640:360:force_original_aspect_ratio=increase',
        '-c:v', 'png', '-f', 'image2pipe', '-'])
    result = subprocess.run(command, capture_output=True, check=True)
    if not result.stdout:
        raise ValueError(f'no frame at {seconds:.3f} s in {path}')
    with Image.open(BytesIO(result.stdout)) as image:
        return np.asarray(image.convert('RGB'))


def shot_starts(scene, words, lead_in):
    starts = [0.0]
    for shot in scene.get('shots', [])[1:]:
        starts.append(cue_seconds(scene, words, lead_in, shot['cue']) if words is not None else None)
    return starts


def shot_schedule(scene, words, lead_in, info, times_only=False):
    starts = shot_starts(scene, words, lead_in)
    if times_only:
        return dict(enumerate(starts))
    duration = float(info['format']['duration'])
    schedule = {}
    for index, start in enumerate(starts):
        if start is None:
            continue
        end = starts[index + 1] if index + 1 < len(starts) else duration
        if end is None or end <= start:
            continue
        moments = {'middle': (start + end) / 2, 'early': start + .4,
                   'late': max(start + .4, end - .42), 'end': max(start + .4, end - .08),
                   'before': max(0, start - .12)}
        if index == 0:
            moments.pop('before')
        for label, moment in moments.items():
            frame = min(int(duration * FPS) - 1, round(moment * FPS))
            schedule.setdefault(frame, []).append((index, label, frame / FPS))
    return schedule


def thumbnail(frame):
    image = Image.fromarray(frame)
    return np.asarray(image.resize(THUMBNAIL, Image.Resampling.BILINEAR))


def contained_picture(source, shot):
    """Fit the whole file into the centred aspect rectangle on navy, as the aviation contain rule says."""
    from .aviation_grid import NAVY, contain_rectangle, file_rectangle

    factor = THUMBNAIL[0] / 1920
    image = Image.fromarray(source)
    size = shot.get('displaySize') or image.size
    left, top, width, height = file_rectangle(contain_rectangle(shot.get('aspect', [4, 3])), size)
    canvas = Image.new('RGB', THUMBNAIL, tuple(int(value) for value in NAVY))
    size = (max(1, round(width * factor)), max(1, round(height * factor)))
    canvas.paste(image.resize(size, Image.Resampling.BILINEAR), (round(left * factor), round(top * factor)))
    return np.asarray(canvas)


def expected_picture(source, shot, elapsed, travel):
    """Apply the contract's cover, object position and moving zoom at a shot moment."""
    if shot.get('fit') == 'contain':
        return contained_picture(source, shot)
    progress = min(1.0, max(0.0, elapsed / travel)) if travel > 0 else 1.0
    eased = (1 - np.cos(np.pi * progress)) / 2
    zoom_from, zoom_to = shot.get('zoom', [1, 1])
    zoom = zoom_from + (zoom_to - zoom_from) * eased
    focus_from = shot.get('focus', [50, 50])
    focus_to = shot.get('focusTo', focus_from)
    focus = [(a + (b - a) * eased) / 100 for a, b in zip(focus_from, focus_to)]
    image = Image.fromarray(source)
    width, height = image.size
    cover = max(THUMBNAIL[0] / width, THUMBNAIL[1] / height) * zoom
    scaled_width = max(THUMBNAIL[0], round(width * cover))
    scaled_height = max(THUMBNAIL[1], round(height * cover))
    image = image.resize((scaled_width, scaled_height), Image.Resampling.BILINEAR)
    left = round((scaled_width - THUMBNAIL[0]) * focus[0])
    top = round((scaled_height - THUMBNAIL[1]) * focus[1])
    return np.asarray(image.crop((left, top, left + THUMBNAIL[0], top + THUMBNAIL[1])))


def comparison_mask(scene):
    mask = np.ones(THUMBNAIL[::-1], dtype=bool)
    mask[:28] = False
    mask[142:] = False
    mask[:, :12] = False
    mask[:, 308:] = False
    for entry in scene.get('texts', []):
        if 'at' not in entry:
            continue
        x, y = entry['at']
        width = min(1400, len(entry['text']) * entry.get('size', 60) * .7)
        left, right = max(0, int((x - 15) / 6)), min(320, int((x + width + 15) / 6))
        top, bottom = max(0, int((y - 15) / 6)), min(180, int((y + entry.get('size', 60) * 1.2 + 15) / 6))
        mask[top:bottom, left:right] = False
    return mask


def similarity(frame, source, mask):
    left = Image.fromarray(thumbnail(frame)).convert('L')
    right = Image.fromarray(source).convert('L')
    left = np.asarray(left, dtype=np.float32) - np.asarray(left.filter(ImageFilter.GaussianBlur(6)), dtype=np.float32)
    right = np.asarray(right, dtype=np.float32) - np.asarray(right.filter(ImageFilter.GaussianBlur(6)), dtype=np.float32)
    scores = []
    for shift in (-2, 0, 2):
        a = left[28:142, 15:305]
        b = right[28:142, 15 + shift:305 + shift]
        selected = mask[28:142, 15:305]
        if selected.sum() < 1000:
            return 0.0
        a, b = a[selected], b[selected]
        a -= a.mean()
        b -= b.mean()
        denominator = np.linalg.norm(a) * np.linalg.norm(b)
        scores.append(float(np.dot(a, b) / denominator) if denominator else 0.0)
    return max(scores)


def rights_entry(root, file):
    ledger = root / 'public' / 'assets' / 'rights.json'
    rights = read_json(ledger) if ledger.exists() else []
    matches = [entry for entry in rights if entry.get('file') == file.removeprefix('assets/')]
    return matches[0] if len(matches) == 1 else None


def source_duration(path):
    info = probe(path)
    return float(next(stream['duration'] for stream in info['streams'] if stream['codec_type'] == 'video'))


def source_frame_rate(path):
    info = probe(path)
    stream = next(stream for stream in info['streams'] if stream['codec_type'] == 'video')
    return float(Fraction(stream['avg_frame_rate']))


def best_source_match(frame, source, reference):
    shot = reference['shot']
    source_time = reference['source_time']
    elapsed = reference['elapsed']
    travel = reference['travel']
    mask = reference['mask']
    fps = reference['fps']
    scores = []
    for offset in range(-3, 4):
        moment = max(0, source_time + offset / fps)
        picture = decoded_frame(source, moment)
        expected = expected_picture(picture, shot, elapsed, travel)
        scores.append(similarity(frame, expected, mask))
    return max(scores)


def note_words(frame):
    from tesserocr import PSM, PyTessBaseAPI
    from .reading import TESSDATA

    engine = PyTessBaseAPI(path=TESSDATA, lang='eng')
    try:
        engine.SetPageSegMode(PSM.SINGLE_LINE)
        bounds = small_print_bounds(frame, 'note')
        image, _ = isolated_images(frame, bounds, SMALL_PRINT_TONE)
        engine.SetImage(image)
        read = engine.GetUTF8Text().strip()
        if not read:
            engine.SetImage(white_letters(frame, bounds, scale=3))
            read = engine.GetUTF8Text().strip()
        return read.upper()
    finally:
        engine.End()


def living_blue_whale_note(note):
    return isinstance(note, str) and bool(re.search(r'^LIVING\b.*\bBLUE WHALE\b', note))


def blue_whale_footage(shot):
    return Path(shot['file']).name.startswith('blue-whale-')


def blue_whale_note_checks(shot, captured, index):
    if not blue_whale_footage(shot):
        return []
    expected = 'LIVING note naming BLUE WHALE'
    note = shot.get('note')
    name = f'shot.{index}.note'
    rows = [(name, note or 'absent', expected, 0, living_blue_whale_note(note))]
    for label in ('early', 'middle', 'end'):
        try:
            frame = captured[index, label][0]
            observed = note_words(frame)
            symbolic = 'RECONSTRUCTION' in observed or 'ILLUSTRATION' in observed
            rows.append((f'{name}.{label}', observed or 'absent', expected, 0,
                         living_blue_whale_note(observed) and not symbolic))
        except (ImportError, KeyError, OSError, RuntimeError) as error:
            rows.append((f'{name}.{label}', 'unavailable', expected, 0, False, str(error)))
    return rows


def blue_whale_before(index, captured):
    name = f'shot.{index}.note.before'
    expected = 'no living blue whale note before cue'
    try:
        observed = note_words(captured[index, 'before'][0])
        return (name, observed or 'absent', expected, 0, not living_blue_whale_note(observed))
    except (ImportError, KeyError, OSError, RuntimeError) as error:
        return (name, 'unavailable', expected, 0, False, str(error))


def shot_checks(root, scene, timing, frames, schedule, info):
    words, lead_in = timing
    starts = shot_starts(scene, words, lead_in)
    duration = float(info['format']['duration'])
    captured = {(index, label): (frames[frame_index], moment)
                for frame_index, labels in schedule.items() if frame_index in frames
                for index, label, moment in labels}
    checks = []
    mask = comparison_mask(scene)
    for index, shot in enumerate(scene['shots']):
        if not shot.get('file'):
            continue
        name = f'shot.{index}'
        whale_note = blue_whale_note_checks(shot, captured, index)
        checks.extend(whale_note)
        if whale_note and index and not living_blue_whale_note(scene['shots'][index - 1].get('note')):
            checks.append(blue_whale_before(index, captured))
        source = root / 'public' / shot['file']
        if shot.get('fit') == 'contain' and source.is_file():
            from .aviation_frames import file_size
            shot = dict(shot, displaySize=file_size(source))
        rights = rights_entry(root, shot['file'])
        checks.append((f'{name}.file', str(source) if source.is_file() else 'absent', 'existing source file', 0,
                       source.is_file()))
        checks.append((f'{name}.rights', rights['file'] if rights else 'absent', shot['file'].removeprefix('assets/'), 0,
                       rights is not None))
        if rights:
            author, licence = rights['author'], rights['licence']
            if '1909' in licence:
                licence = '1909'
            elif licence.startswith('CC0'):
                licence = 'CC0'
            expected = [author, licence]
            credit = shot.get('credit', '')
            valid = rights['licence'] == 'Own work' or all(part.casefold() in credit.casefold() for part in expected)
            checks.append((f'{name}.attribution', credit or 'absent', expected, 0, valid))
        else:
            checks.append((f'{name}.attribution', shot.get('credit', 'absent'), 'rights entry', 0, False))
        start = starts[index]
        end = starts[index + 1] if index + 1 < len(starts) else duration
        if start is None or end is None or end <= start or not source.is_file() or (index, 'middle') not in captured:
            checks.append((f'{name}.match', 'unavailable', 'matching source', 0, False))
            continue
        middle, moment = captured[index, 'middle']
        is_video = source.suffix.lower() not in ('.jpg', '.jpeg', '.png')
        elapsed = moment - start + float(shot.get('startAt', 0))
        try:
            travel = (min(duration, end + 8 / FPS) if index + 1 < len(starts) else duration) - start
            reference = {'shot': shot, 'source_time': elapsed if is_video else 0,
                         'elapsed': moment - start, 'travel': travel, 'mask': mask,
                         'fps': source_frame_rate(source) if is_video else FPS}
            match = (best_source_match(middle, source, reference) if is_video else
                     similarity(middle, expected_picture(decoded_frame(source, 0), shot,
                                                         moment - start, travel), mask))
            checks.append((f'{name}.match', round(match, 3), '>= 0.55 source correlation', 0, match >= .55))
            early, early_time = captured[index, 'early']
            if is_video:
                entry_reference = dict(reference, source_time=early_time - start + float(shot.get('startAt', 0)),
                                       elapsed=early_time - start)
                entry_match = best_source_match(early, source, entry_reference)
            else:
                entry_source = decoded_frame(source, 0)
                entry_match = similarity(early, expected_picture(entry_source, shot,
                                                                 early_time - start, travel), mask)
            before_match = 0.0
            if index:
                before, before_time = captured[index, 'before']
                prior_source = decoded_frame(source, max(0, before_time - start + float(shot.get('startAt', 0))) if is_video else 0)
                before_match = similarity(before, expected_picture(prior_source, shot, before_time - start, travel), mask)
            checks.append((f'{name}.cue', [round(before_match, 3), round(entry_match, 3)],
                           'absent before cue; matched by cue + 0.4 s', 0,
                           entry_match >= .55 and (index == 0 or before_match < .55)))
            if is_video:
                length = source_duration(source)
                needed = float(shot.get('startAt', 0)) + end - start
                checks.append((f'{name}.length', length, f'>= {needed:.3f} s', 0, length >= needed - 1 / FPS))
                late, late_time = captured[index, 'late']
                end_frame, end_time = captured[index, 'end']
                source_late = decoded_frame(source, late_time - start + float(shot.get('startAt', 0)))
                source_end = decoded_frame(source, end_time - start + float(shot.get('startAt', 0)))
                motion = float(np.abs(thumbnail(late).astype(np.int16) - thumbnail(end_frame).astype(np.int16)).mean())
                source_motion = float(np.abs(source_late.astype(np.int16) - source_end.astype(np.int16)).mean())
                checks.append((f'{name}.moves', round(motion, 3), 'moving through end of shot', 0,
                               motion >= .5 and source_motion >= .5))
        except (OSError, ValueError, KeyError, StopIteration) as error:
            checks.append((f'{name}.match', None, 'decodable source frame', 0, False, str(error)))
        print_scene = {'kind': 'shots', 'credit': shot.get('credit'), 'note': shot.get('note')}
        for row in read_checks(middle, print_scene):
            checks.append((row[0].replace('text.', f'{name}.'), *row[1:]))
        filename = Path(shot['file']).name
        note = shot.get('note', '')
        if filename.startswith('shot-'):
            expected_note = 'RECONSTRUCTION or ILLUSTRATION'
            valid_note = 'RECONSTRUCTION' in note or 'ILLUSTRATION' in note
        elif filename.startswith(('white-', 'great-white-', 'lemon-')):
            species = 'LEMON SHARK' if filename.startswith('lemon-') else 'GREAT WHITE SHARK'
            other_species = 'GREAT WHITE SHARK' if species == 'LEMON SHARK' else 'LEMON SHARK'
            expected_note = f'LIVING; {species}'
            valid_note = note.startswith('LIVING') and species in note and other_species not in note
        else:
            expected_note = 'optional; no RECONSTRUCTION or ILLUSTRATION'
            valid_note = 'RECONSTRUCTION' not in note and 'ILLUSTRATION' not in note
        if not whale_note:
            checks.append((f'{name}.note', note or 'absent', expected_note, 0, valid_note))
        if not filename.startswith('shot-'):
            try:
                observed = note_words(middle)
                present = 'RECONSTRUCTION' in observed or 'ILLUSTRATION' in observed
                expected_absence = 'no RECONSTRUCTION or ILLUSTRATION' if note else 'absent'
                checks.append((f'{name}.note_absent', observed or 'absent', expected_absence, 0, not present))
            except (ImportError, OSError, RuntimeError) as error:
                checks.append((f'{name}.note_absent', None, 'readable top-right region', 0, False, str(error)))
    return checks
