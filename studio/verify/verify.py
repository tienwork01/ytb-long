import argparse
import json
import subprocess
import sys
from collections import deque
from pathlib import Path

import numpy as np

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from verify.audio import audio_checks
from verify.aviation_frames import AviationFrames
from verify.aviation_shots import aviation_data_checks, aviation_scene
from verify.bars import bar_text_checks
from verify.clips import clip_checks, clip_windows, covered
from verify.data import cue_seconds, fact_checks, film_checks, fresh_checks, read_json, rights_checks, text_checks
from verify.depth import depth_before_checks, depth_checks
from verify.media import container_checks, frame_sample, frames, picture_checks, probe
from verify.length_drawings import custom_style, extended_length
from verify.overlays import needs_overlay, prepare_drawing
from verify.report import exit_code, result, write_report
from verify.reading import read_checks
from verify.scale import colour_mask, extent, lane_mask, length_checks, radius_checks, safe_margin_check, style_checks
from verify.shots import shot_checks, shot_schedule
from verify.graph import graph_checks
from verify.text_pixels import final_text_checks, text_measure, text_visible


ROOT = Path(__file__).resolve().parent.parent


def add(results, checks):
    results.extend(result(*check) for check in checks)


def unavailable(results, name, expected, detail):
    results.append(result(name, None, expected, 0, False, detail))


def scene_frames(path, scene, facts, words, lead_in, shot_times=None, observers=()):
    samples = []
    recent = deque(maxlen=5)
    previous = None
    first_seen = {item['id']: None for item in scene.get('items', [])}
    before = {}
    settled = {}
    depth_before = {}
    depth_at = {}
    text_first = {index: None for index, _ in enumerate(scene.get('texts', []))}
    text_half = {}
    radius_before = {}
    text_before = {}
    text_opaque_frames = {}
    text_gone = {}
    text_until_prior = {}
    shot_frames = {}
    final = None
    count = 0
    margin_peak = 0
    if scene['kind'] == 'radius':
        first_seen.update({'radius': None, 'circle': None})
    circle_complete = None
    windows = clip_windows(scene, words, lead_in)
    drawing = prepare_drawing(scene, facts, (words, lead_in)) if needs_overlay(scene) else None
    for count, frame in enumerate(frames(path), 1):
        index = count - 1
        sample, previous = frame_sample(frame, index, previous, recent[0] if len(recent) == 5 else None)
        recent.append(previous)
        samples.append(sample)
        final = frame.copy()
        if shot_times and index in shot_times:
            shot_frames[index] = frame.copy()
        if covered(index / 30, windows):
            continue
        if drawing is not None:
            drawing.observe(frame, index / 30)
        for observer in observers:
            observer.observe(frame, index)
        if scene['kind'] in ('lengths', 'radius', 'graph') and not scene.get('shots'):
            margin_peak = max(margin_peak, safe_margin_check(frame)[1])
        for text_index, entry in enumerate(scene.get('texts', [])):
            cue_time = cue_seconds(scene, words, lead_in, entry['cue']) if entry.get('cue') else 0
            if cue_time is not None and index / 30 < cue_time and entry.get('cue'):
                text_before[text_index] = frame.copy()
            if text_first[text_index] is None and text_visible(frame, entry, text_before.get(text_index)):
                text_first[text_index] = index / 30
            if cue_time is not None and index / 30 >= cue_time + .5 and text_index not in text_half:
                text_half[text_index] = text_measure(frame, entry, text_before.get(text_index))
                text_opaque_frames[text_index] = frame.copy()
            if entry.get('until') and text_index not in text_gone:
                until = cue_seconds(scene, words, lead_in, entry['until'])
                if until is not None and index / 30 < until:
                    text_until_prior[text_index] = frame.copy()
                if until is not None and index / 30 >= until + .4:
                    text_gone[text_index] = frame.copy()
        if scene['kind'] == 'lengths':
            for item in scene['items']:
                cue = item.get('cue')
                cue_time = cue_seconds(scene, words, lead_in, cue) if cue else None
                legacy = not extended_length(item)
                if legacy and cue_time is not None and 'fromFact' in item and index / 30 < cue_time:
                    before[item['id']] = frame.copy()
                if legacy and first_seen[item['id']] is None:
                    mask = lane_mask(frame, item, scene)
                    if item['evidence'] == 'inference':
                        for column in scene['items']:
                            if column is item or column.get('shape') != 'column':
                                continue
                            top = max(0, column['lane'][0] - item['lane'][0] - 2)
                            bottom = min(mask.shape[0], column['lane'][1] - item['lane'][0] + 2)
                            if top < bottom:
                                mask[top:bottom] = False
                    if 'fromFact' in item:
                        bounds = extent(mask)
                        initial = float(facts[item['fromFact']]['value']) * float(scene['pxPerFt'])
                        visible = bounds is not None and bounds[1] - bounds[0] > initial + 2
                    else:
                        visible = mask.any()
                    if visible:
                        first_seen[item['id']] = index / 30
                if legacy and cue_time is not None and index / 30 >= cue_time + 1.2 and item['id'] not in settled:
                    settled[item['id']] = frame.copy()
                if 'depth' in item:
                    depth_time = cue_seconds(scene, words, lead_in, item['depth']['cue']) if words is not None else None
                    if depth_time is not None and index / 30 < depth_time:
                        depth_before[item['id']] = frame.copy()
                    if depth_time is not None and index / 30 >= depth_time + .6 and item['id'] not in depth_at:
                        depth_at[item['id']] = frame.copy()
        elif scene['kind'] == 'radius':
            centre = np.asarray(scene['centre'])
            radius = float(facts[scene['radiusFact']]['value']) * scene['pxPerMm']
            x0, x1 = max(0, int(centre[0] - radius - 12)), min(frame.shape[1], int(centre[0] + radius + 13))
            y0, y1 = max(0, int(centre[1] - radius - 12)), min(frame.shape[0], int(centre[1] + radius + 13))
            region = frame[y0:y1, x0:x1]
            for cue, evidence in [('radius', 'fossil'), ('circle', 'inference')]:
                cue_time = cue_seconds(scene, words, lead_in, cue)
                if cue_time is not None and index / 30 < cue_time:
                    radius_before[cue] = frame.copy()
                prior = radius_before.get(cue)
                changed = np.ones(region.shape[:2], dtype=bool) if prior is None else np.max(np.abs(region.astype(np.int16) - prior[y0:y1, x0:x1].astype(np.int16)), axis=2) > 12
                if first_seen[cue] is None and (colour_mask(region, evidence) & changed).any():
                    first_seen[cue] = index / 30
            if first_seen['circle'] is not None and circle_complete is None:
                prior = radius_before.get('circle')
                changed = np.ones(region.shape[:2], dtype=bool) if prior is None else np.max(np.abs(region.astype(np.int16) - prior[y0:y1, x0:x1].astype(np.int16)), axis=2) > 12
                y, x = np.nonzero(colour_mask(region, 'inference') & changed)
                if x.size:
                    x += x0
                    y += y0
                    distances = np.hypot(x - centre[0], y - centre[1])
                    angles = np.arctan2(y[np.abs(distances - radius) < 3] - centre[1],
                                        x[np.abs(distances - radius) < 3] - centre[0])
                    coverage = np.count_nonzero(np.histogram(angles, bins=36, range=(-np.pi, np.pi))[0])
                    if coverage >= 24:
                        circle_complete = index / 30
        final = frame.copy()
    return samples, count, final, first_seen, before, margin_peak, circle_complete, settled, text_first, text_half, radius_before, text_before, depth_before, depth_at, text_opaque_frames, text_gone, text_until_prior, shot_frames, drawing


def sync_checks(scene, words, lead_in, first_seen):
    checks = []
    for item in scene.get('items', []):
        cue = item.get('cue')
        if not cue:
            continue
        expected = cue_seconds(scene, words, lead_in, cue)
        for start, end in clip_windows(scene, words, lead_in):
            if expected is not None and start is not None and end is not None and start <= expected < end + .3:
                expected = end + .3
        measured = first_seen[item['id']]
        if expected is None:
            checks.append((f"sync.{item['id']}", None, 'spoken cue', [-0.1, 0.25], False))
        else:
            checks.append((f"sync.{item['id']}", measured if measured is not None else 'absent', expected, [-0.1, 0.25],
                           measured is not None and expected - 0.1 <= measured <= expected + 0.25))
    return checks


def radius_timing_checks(scene, words, lead_in, first_seen, complete):
    checks = []
    for cue in ('radius', 'circle'):
        expected = cue_seconds(scene, words, lead_in, cue)
        measured = first_seen[cue]
        checks.append((f'sync.{cue}', measured if measured is not None else ('absent' if expected is not None else None), expected, [-0.1, 0.25],
                       expected is not None and measured is not None and expected - .1 <= measured <= expected + .25))
    expected = cue_seconds(scene, words, lead_in, 'circle')
    checks.append(('radius.complete', complete if complete is not None else ('absent' if expected is not None else None), None if expected is None else expected + 1.8, 1 / 30,
                   expected is not None and complete is not None and complete <= expected + 1.8 + 1 / 30))
    return checks


def text_timing_checks(scene, words, lead_in, first, half, gone, until_prior=None):
    checks = []
    for index, entry in enumerate(scene.get('texts', [])):
        cue = entry.get('cue')
        expected = cue_seconds(scene, words, lead_in, cue) if cue else 0
        for start, end in clip_windows(scene, words, lead_in):
            if expected is not None and start is not None and end is not None and start <= expected < end + .3:
                expected = end + .3
        seen = first[index]
        checks.append((f'text.{index}.cue', seen if seen is not None else ('absent' if expected is not None else None), expected, [-.1, .25],
                       expected is not None and seen is not None and expected - .1 <= seen <= expected + .25))
        measured = half.get(index)
        opacity = 'absent' if measured is None else measured['opacity']
        checks.append((f'text.{index}.opaque', opacity, '>= 230', 0,
                       measured is not None and opacity >= 230))
        if entry.get('until'):
            frame = gone.get(index)
            successor = any(other is not entry and other.get('at') == entry.get('at') and
                            other.get('cue') == entry['until'] for other in scene.get('texts', []))
            if successor and frame is not None:
                read = read_checks(frame, {'texts': [entry]})
                visible = bool(read and read[0][4])
            else:
                visible = frame is not None and text_visible(frame, entry)
            checks.append((f'text.{index}.until', 'visible' if visible else 'absent' if frame is not None else None,
                           'absent 0.4 s after until', 0, frame is not None and not visible))
            prior = (until_prior or {}).get(index)
            prior_opacity = text_measure(prior, entry)['opacity'] if prior is not None else 0
            checks.append((f'text.{index}.until_opaque', prior_opacity, '>= 230 before until', 0,
                           prior_opacity >= 230))
    return checks


def drawing_data_checks(scene, facts, timing, video_exists):
    try:
        drawing = prepare_drawing(scene, facts, timing)
        if scene['kind'] == 'lengths' and (video_exists or drawing is not None) and not scene['items']:
            raise ValueError('lengths needs at least one item')
    except (KeyError, TypeError, ValueError, IndexError) as error:
        return [('data.drawing', str(error), 'known scene kind and complete drawing data', 0, False)]
    if drawing is not None and not video_exists:
        return [('drawing.frames', 'absent', 'rendered MP4', 0, False)]
    return []


def legacy_length_scene(scene):
    items = [dict(item, fact=item['growth'][-1]['fact']) if item.get('growth') else item
             for item in scene['items'] if not custom_style(item)]
    return dict(scene, items=items, laneItems=scene['items'])


def stream_frames(info):
    stream = next(stream for stream in info['streams'] if stream['codec_type'] == 'video')
    if stream.get('nb_frames'):
        return int(stream['nb_frames'])
    return round(float(info['format']['duration']) * 30)


def verify_scene(root, episode, scene):
    results = []
    scene_id = scene['id']
    voice = root / 'build' / episode['id'] / 'voice' / f'{scene_id}.wav'
    words_path = root / 'build' / episode['id'] / 'voice' / f'{scene_id}.words.json'
    video = root / 'out' / episode['id'] / f'{scene_id}.mp4'
    words = None
    if words_path.exists():
        try:
            words = read_json(words_path)
            add(results, text_checks(scene, episode['facts'], words))
        except (OSError, ValueError, KeyError, TypeError) as error:
            unavailable(results, 'data.words', 'valid word timings', str(error))
    else:
        unavailable(results, 'data.words', 'word timings', str(words_path))
    invalid_drawing = drawing_data_checks(scene, episode['facts'], (words or [], episode['leadInSeconds']), video.exists())
    if invalid_drawing:
        add(results, invalid_drawing)
        return results
    add(results, fresh_checks(root, episode, scene, words))
    if words is None:
        add(results, fact_checks(episode['facts']))
    if scene['kind'] == 'film':
        add(results, film_checks(root, scene, episode['facts']))
    duration = None
    if voice.exists() and video.exists():
        try:
            duration, checks = audio_checks(video, voice, episode['leadInSeconds'], scene['holdSeconds'])
            add(results, checks)
        except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as error:
            try:
                streams = probe(video).get('streams', [])
            except (OSError, ValueError, subprocess.CalledProcessError):
                streams = []
            if any(stream.get('codec_type') == 'video' for stream in streams) and not any(
                    stream.get('codec_type') == 'audio' for stream in streams):
                add(results, [('audio.narration', 'absent', '> -45 dBFS', 0, False),
                              ('audio.loudness', 'absent', '-18 to -14 LUFS', 0, False)])
            else:
                unavailable(results, 'audio.decode', 'decodable WAV and AAC', str(error))
    else:
        unavailable(results, 'audio.files', 'WAV and MP4', f'{voice}; {video}')
    if not video.exists():
        unavailable(results, 'container.file', 'MP4', str(video))
        return results
    try:
        info = probe(video)
        shot_times = shot_schedule(scene, words, episode['leadInSeconds'], info) if scene.get('shots') else {}
        aviation = (AviationFrames(root, scene, (words, episode['leadInSeconds']), stream_frames(info))
                    if aviation_scene(scene) else None)
        samples, count, final, first_seen, before, margin_peak, circle_complete, settled, text_first, text_half, radius_before, text_before, depth_before, depth_at, text_opaque_frames, text_gone, text_until_prior, shot_frames, drawing = scene_frames(video, scene, episode['facts'], words or [], episode['leadInSeconds'], shot_times, [aviation] if aviation else ())
        if aviation is not None:
            add(results, aviation_data_checks(root, scene, (words, episode['leadInSeconds']), count - 1))
            add(results, aviation.checks())
        if drawing is not None:
            add(results, drawing.checks())
        expected_frames = round((episode['leadInSeconds'] + duration + scene['holdSeconds']) * 30) if duration is not None else None
        if expected_frames is None:
            unavailable(results, 'container.frame_count', 'voice duration', 'WAV unavailable')
        else:
            add(results, container_checks(info, count, expected_frames))
        transitions = [start for start, _ in clip_windows(scene, words or [], episode['leadInSeconds']) if start is not None]
        transitions += [time for index, time in shot_schedule(scene, words, episode['leadInSeconds'], info, times_only=True).items() if index] if scene.get('shots') else []
        add(results, picture_checks(samples, count, scene['holdSeconds'], transitions))
        if scene.get('clips'):
            add(results, clip_checks(root, video, scene, (words, episode['leadInSeconds'])))
        if scene.get('shots'):
            add(results, shot_checks(root, scene, (words, episode['leadInSeconds']), shot_frames, shot_times, info))
        if final is not None:
            if scene['kind'] in ('lengths', 'radius', 'graph') and not scene.get('shots'):
                add(results, [('safe_margin', margin_peak, 0, 0, margin_peak == 0)])
            for index, entry in enumerate(scene.get('texts', [])):
                opaque = text_opaque_frames.get(index)
                if opaque is None:
                    unavailable(results, f'text.{index}.read', entry['text'], 'no opaque frame')
                    continue
                single = dict(scene, texts=[entry], disclosure=None, credit=None)
                for row in final_text_checks(opaque, single, {0: text_half[index]}, {0: text_before.get(index)}):
                    add(results, [(row[0].replace('text.0.', f'text.{index}.'), *row[1:])])
                for row in read_checks(opaque, single, {0: text_before.get(index)}):
                    add(results, [(row[0].replace('text.0.', f'text.{index}.'), *row[1:])])
                if scene['kind'] == 'bars':
                    add(results, bar_text_checks(opaque, (scene, entry, index)))
            add(results, read_checks(final, dict(scene, texts=[])))
            if words is not None:
                add(results, text_timing_checks(scene, words, episode['leadInSeconds'], text_first, text_half, text_gone, text_until_prior))
            if scene['kind'] == 'graph':
                add(results, graph_checks(final, scene, episode['facts']))
            if scene['kind'] == 'lengths':
                legacy_items = [item for item in scene['items'] if not extended_length(item)]
                legacy_scene = dict(scene, items=legacy_items, laneItems=scene['items'])
                old_styles = legacy_length_scene(scene)
                add(results, length_checks(final, old_styles, episode['facts']))
                add(results, style_checks(final, old_styles))
                for item in scene['items']:
                    if 'depth' not in item:
                        continue
                    prior = depth_before.get(item['id'])
                    sampled = depth_at.get(item['id'])
                    if prior is None:
                        unavailable(results, f"depth.{item['id']}.before", 'pre-cue frame', 'none decoded')
                    else:
                        add(results, depth_before_checks(prior, scene, item, episode['facts']))
                    if sampled is None:
                        unavailable(results, f"depth.{item['id']}", 'frame 0.6 s after cue', 'none decoded')
                    else:
                        add(results, depth_checks(sampled, scene, item, episode['facts']))
                for item in legacy_items:
                    if item.get('cue'):
                        snapshot = settled.get(item['id'])
                        if snapshot is None:
                            unavailable(results, f"scale.{item['id']}.settled", 'frame 1.2 s after cue', 'none decoded')
                        else:
                            item_scene = dict(scene, items=[item], laneItems=scene['items'])
                            measured = next(row[1] for row in length_checks(snapshot, item_scene, episode['facts']) if row[0] == f"scale.{item['id']}")
                            expected = float(episode['facts'][item['fact']]['value']) * float(scene['pxPerFt'])
                            add(results, [(f"scale.{item['id']}.settled", measured, expected, expected * .015,
                                           isinstance(measured, (int, float)) and abs(measured - expected) <= expected * .015)])
                for item in legacy_items:
                    if 'fromFact' in item:
                        prior = before.get(item['id'])
                        if prior is None:
                            unavailable(results, f"scale.{item['id']}.before", 'pre-cue frame', 'none decoded')
                        else:
                            prior_scene = dict(scene, items=[item], laneItems=scene['items'])
                            add(results, length_checks(prior, prior_scene, episode['facts'], before=True))
                if words is not None:
                    add(results, sync_checks(legacy_scene, words, episode['leadInSeconds'], first_seen))
            elif scene['kind'] == 'radius':
                add(results, radius_checks(final, scene, episode['facts'], radius_before))
                if words is not None:
                    add(results, radius_timing_checks(scene, words, episode['leadInSeconds'], first_seen, circle_complete))
    except Exception as error:
        if needs_overlay(scene):
            add(results, [('drawing.frames', 'unavailable', 'measurable rendered frames', 0, False, str(error))])
        else:
            unavailable(results, 'container.decode', 'full error-free decode', str(error))
    return results


def verify_episode(path, scene_id=None):
    episode = read_json(path)
    root = path.resolve().parent.parent
    results = []
    scenes = [scene for scene in episode['scenes'] if scene_id is None or scene['id'] == scene_id]
    if not scenes:
        unavailable(results, 'episode.scene', scene_id, 'scene not found')
    for scene in scenes:
        try:
            results.extend(verify_scene(root, episode, scene))
        except Exception as error:
            unavailable(results, f"scene.{scene.get('id', 'unknown')}.exception", 'scene verification',
                        f'{type(error).__name__}: {error}')
    add(results, rights_checks(root))
    return results


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument('--episode', type=Path, required=True)
    parser.add_argument('--scene')
    parser.add_argument('--report', type=Path)
    options = parser.parse_args(argv)
    try:
        results = verify_episode(options.episode, options.scene)
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as error:
        results = [result('episode.data', None, 'valid episode JSON', 0, False, str(error))]
    if options.report:
        if not options.report.resolve().is_relative_to(ROOT / 'verify'):
            parser.error('--report must be inside verify/')
        write_report(options.report, results)
    for item in results:
        print(f'{item.status} {item.check}: measured={item.measured!r} expected={item.expected!r} tolerance={item.tolerance!r}' +
              (f' ({item.detail})' if item.detail else ''))
    return exit_code(results)


if __name__ == '__main__':
    if sys.platform == 'win32':
        for stream in (sys.stdout, sys.stderr):
            if not stream.isatty():
                stream.reconfigure(encoding='utf-8', errors=stream.errors)
    raise SystemExit(main())
