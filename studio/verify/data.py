import hashlib
import json
import re

import numpy as np
import soundfile as sf


NUMBER = re.compile(r"(?<![\w.])-?\d+(?:\.\d+)?(?![\w.])")


def read_json(path):
    with open(path, encoding="utf-8") as source:
        return json.load(source)


def fresh_checks(root, episode, scene, words):
    scene_id = scene['id']
    props = root / 'build' / episode['id'] / 'props' / f'{scene_id}.json'
    video = root / 'out' / episode['id'] / f'{scene_id}.mp4'
    name = f'data.fresh.{scene_id}'
    expected = 'matching scene, facts and words; MP4 at least as new as props'
    if not props.exists():
        return [(name, None, expected, 0, False)]
    if words is None or not video.exists():
        return [(name, None, expected, 0, False)]
    try:
        values = read_json(props)
    except (OSError, ValueError, TypeError) as error:
        return [(name, f'invalid props: {error}', expected, 0, False)]
    matching = isinstance(values, dict) and all(values.get(key) == value for key, value in
                                                     (('scene', scene), ('facts', episode['facts']), ('words', words)))
    recent = video.stat().st_mtime_ns >= props.stat().st_mtime_ns
    measured = {'scene': values.get('scene') == scene, 'facts': values.get('facts') == episode['facts'],
                'words': values.get('words') == words, 'mp4_newer': recent} if isinstance(values, dict) else 'invalid props'
    return [(name, measured, expected, 0, matching and recent)]


def normalized_word(word):
    return word.strip(".,!?;:'\"()[]{} ").casefold()


def cue_seconds(scene, words, lead_in, cue_name):
    cue = scene["cues"][cue_name]
    matches = [word for word in words if normalized_word(word["text"]) == normalized_word(cue["word"])]
    if len(matches) < cue.get("nth", 1):
        return None
    return lead_in + matches[cue.get("nth", 1) - 1]["start"]


def text_checks(scene, facts, words):
    checks = []
    spoken = " ".join(normalized_word(word["text"]) for word in words)
    narration = " ".join(normalized_word(word) for word in scene["narration"].split())
    checks.append(("data.words", spoken, narration, 0, spoken == narration))
    for index, entry in enumerate(scene.get("texts", [])):
        values = [float(facts[name]["value"]) for name in entry["facts"]]
        numbers = [float(number) for number in NUMBER.findall(entry["text"])]
        checks.append((f"data.text.{index}", numbers, values, 0,
                       all(any(number == value for value in values) for number in numbers)))
    return checks + fact_checks(facts)


def fact_checks(facts):
    checks = []
    for name, fact in facts.items():
        valid = bool(fact.get("source")) and fact.get("basis") in {"measured", "inference", "arithmetic", "illustrative"}
        checks.append((f"data.fact.{name}", [fact.get("source"), fact.get("basis")], "source and valid basis", 0, valid))
    return checks


def rights_checks(root):
    asset_root = root / "public" / "assets"
    ledger = asset_root / "rights.json"
    if not ledger.exists():
        return [("rights.ledger", None, "rights.json", 0, False)]
    entries = read_json(ledger)
    by_name = {}
    for entry in entries:
        by_name.setdefault(entry.get("file"), []).append(entry)
    files = {path.relative_to(asset_root).as_posix(): path for path in asset_root.rglob("*") if path.is_file() and path != ledger}
    checks = []
    for name in sorted(set(files) | set(by_name)):
        matches = by_name.get(name, [])
        actual = hashlib.sha256(files[name].read_bytes()).hexdigest() if name in files else None
        complete = len(matches) == 1 and all(matches[0].get(key) for key in ("file", "sha256", "licence", "author", "source", "changes"))
        good = complete and actual == matches[0]["sha256"]
        checks.append((f"rights.{name}", {"entries": len(matches), "sha256": actual},
                       "one complete entry with matching sha256", 0, good))
    return checks


def film_checks(root, scene, facts):
    checks = []
    lengths = []
    for body in scene["bodies"]:
        path = root / "build" / "bodies" / f"{body['id']}.png"
        if not path.exists():
            checks.append((f"film.{body['id']}", None, "body silhouette", 0, False))
            continue
        from .media import image_pixels
        pixels = image_pixels(path)
        mask = pixels.mean(axis=2) > 127
        y, x = np.nonzero(mask)
        if not x.size:
            checks.append((f"film.{body['id']}", 'absent', "white silhouette", 0, False))
            continue
        length = pixels.shape[1]
        height = int(y.max() - y.min() + 1)
        lengths.append(length)
        measured = length / height
        expected = float(facts[body["finenessFact"]]["value"])
        checks.append((f"film.{body['id']}", measured, expected, expected * 0.04,
                       abs(measured - expected) <= expected * 0.04))
    if lengths:
        spread = (max(lengths) - min(lengths)) / max(lengths)
        checks.append(("film.equal_length", spread, 0, 0.01, spread <= 0.01))
    return checks
