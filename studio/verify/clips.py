"""Checks for footage laid over any scene kind."""

import subprocess

import numpy as np

from .data import cue_seconds, read_json
from .media import probe, run_remotion
from .reading import read_checks
from .text_pixels import final_text_checks


SIZE = (320, 180)


def clip_windows(scene, words, lead_in):
    windows = []
    for clip in scene.get('clips', []):
        try:
            start = cue_seconds(scene, words, lead_in, clip['cue']) if words is not None else None
            end = cue_seconds(scene, words, lead_in, clip['until']) if words is not None else None
        except (KeyError, TypeError, ValueError):
            start = end = None
        windows.append((start, end))
    return windows


def covered(time, windows):
    return any(start is not None and end is not None and start <= time < end + .3
               for start, end in windows)


def decoded_frame(path, seconds):
    command = run_remotion('ffmpeg', [
        '-loglevel', 'error', '-i', str(path), '-ss', str(max(0, seconds)),
        '-frames:v', '1', '-vf', f'scale={SIZE[0]}:{SIZE[1]}',
        '-pix_fmt', 'rgb24', '-c:v', 'rawvideo', '-f', 'image2pipe', '-'])
    completed = subprocess.run(command, capture_output=True, check=True)
    if len(completed.stdout) != SIZE[0] * SIZE[1] * 3:
        raise ValueError(f'no frame at {seconds:.3f} s in {path}')
    return np.frombuffer(completed.stdout, dtype=np.uint8).reshape(SIZE[1], SIZE[0], 3)


def similarity(frame, source):
    # Keep the caption, credit and bottom gradient out of the footage comparison.
    left = frame[18:125, 18:302].astype(np.float32)
    right = source[18:125, 18:302].astype(np.float32)
    left = left.mean(axis=2)
    right = right.mean(axis=2)
    left -= left.mean()
    right -= right.mean()
    denominator = np.linalg.norm(left) * np.linalg.norm(right)
    return float(np.sum(left * right) / denominator) if denominator else 0.0


def clip_checks(root, video, scene, timing):
    checks = []
    words, lead_in = timing
    windows = clip_windows(scene, words, lead_in)
    ledger = root / 'public' / 'assets' / 'rights.json'
    rights = read_json(ledger) if ledger.exists() else []
    for index, clip in enumerate(scene.get('clips', [])):
        name = f'clip.{index}'
        start, end = windows[index]
        matching = [entry for entry in rights if entry.get('file') == clip.get('file', '').removeprefix('assets/')]
        licence = (matching[0].get('licence', '').split(',', 1)[0].split(';', 1)[0].strip()
                   if len(matching) == 1 else '')
        author = matching[0].get('author', '') if len(matching) == 1 else ''
        expected = [author, licence]
        valid = bool(all(expected)) and all(part.casefold() in clip.get('credit', '').casefold() for part in expected)
        checks.append((f'{name}.attribution', clip.get('credit', 'absent'), expected, 0, valid))
        if start is None or end is None or end <= start:
            for suffix in ('cue', 'end', 'match', 'moves', 'caption.read', 'caption.height',
                           'caption.contrast', 'credit.read'):
                checks.append((f'{name}.{suffix}', None if words is None else 'invalid cue window',
                               'valid clip window', 0, False))
            continue
        source = root / 'public' / clip.get('file', '')
        try:
            full = decoded_frame_full(video, (start + end) / 2)
            caption_scene = {'kind': 'film', 'texts': [{'text': clip.get('caption', ''),
                                                       'at': clip.get('at', [0, 0])}],
                             'credit': clip.get('credit', '')}
            for row in final_text_checks(full, caption_scene) + read_checks(full, caption_scene):
                check = row[0].replace('text.0.', f'{name}.caption.').replace('text.credit.', f'{name}.credit.')
                checks.append((check, *row[1:]))
            if not clip.get('credit'):
                checks.append((f'{name}.credit.read', 'absent', 'clip credit', 0, False))
        except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
            for suffix in ('caption.read', 'caption.height', 'caption.contrast', 'credit.read'):
                checks.append((f'{name}.{suffix}', None, 'decodable clip frame', 0, False, str(error)))
        if not source.is_file():
            for suffix in ('cue', 'end', 'match', 'moves'):
                checks.append((f'{name}.{suffix}', 'source absent', str(source), 0, False))
            continue
        middle = (start + end) / 2
        later = min(end - .35, middle + .35)
        try:
            duration = float(next(stream['duration'] for stream in probe(source)['streams']
                                  if stream['codec_type'] == 'video'))
            source_middle = decoded_frame(source, middle - start)
            output_middle = decoded_frame(video, middle)
            source_later = decoded_frame(source, later - start)
            output_later = decoded_frame(video, later)
            entry_match = similarity(decoded_frame(video, start + .4), decoded_frame(source, .4))
            exit_match = similarity(decoded_frame(video, end - .1),
                                    decoded_frame(source, end - start - .1))
            before = decoded_frame(video, max(0, start - .12))
            after = decoded_frame(video, end + .4)
            source_before = decoded_frame(source, 0)
            source_after = decoded_frame(source, min(duration - .05, end + .4 - start))
        except (OSError, ValueError, subprocess.CalledProcessError) as error:
            for suffix in ('cue', 'end', 'match', 'moves'):
                checks.append((f'{name}.{suffix}', None, 'decodable clip frames', 0, False, str(error)))
            continue
        match = similarity(output_middle, source_middle)
        before_match = similarity(before, source_before)
        after_match = similarity(after, source_after)
        checks.extend([
            (f'{name}.cue', [round(before_match, 3), round(entry_match, 3)],
             'source absent before cue; source correlation >= 0.85 by cue + 0.4 s', 0,
             before_match < .7 and entry_match >= .85),
            (f'{name}.end', [round(exit_match, 3), round(after_match, 3)],
             'source present before until; absent after until + 0.4 s', 0,
             exit_match >= .7 and after_match < .7),
            (f'{name}.match', round(match, 3), '>= 0.7 source correlation', 0, match >= .7),
        ])
        motion = float(np.mean(np.abs(output_middle.astype(np.int16) - output_later.astype(np.int16))))
        source_motion = float(np.mean(np.abs(source_middle.astype(np.int16) - source_later.astype(np.int16))))
        checks.append((f'{name}.moves', round(motion, 3), 'moving footage', 0,
                       motion >= .5 and source_motion >= .5 and similarity(output_later, source_later) >= .7))

    return checks


def decoded_frame_full(path, seconds):
    command = run_remotion('ffmpeg', [
        '-loglevel', 'error', '-i', str(path), '-ss', str(max(0, seconds)),
        '-frames:v', '1', '-vf', 'scale=1920:1080', '-pix_fmt', 'rgb24',
        '-c:v', 'rawvideo', '-f', 'image2pipe', '-'])
    completed = subprocess.run(command, capture_output=True, check=True)
    if len(completed.stdout) != 1920 * 1080 * 3:
        raise ValueError(f'no frame at {seconds:.3f} s in {path}')
    return np.frombuffer(completed.stdout, dtype=np.uint8).reshape(1080, 1920, 3)
