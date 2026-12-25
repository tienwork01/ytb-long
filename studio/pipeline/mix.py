import numpy as np
import soundfile

from cue_times import cue_seconds
from scene_props import STUDIO
from score import RATE, add_at, compose, deep_hit, timber_hit

BED_RMS_DB = -34.0
DUCK_DEPTH = 0.45
QUIET_SCENES = {"og16": {"2-06": None}, "og22": {"3-02": "hundred#1", "5-13": None}, "og18": {"0-05": "hits#1"}}
IMPACTS = {"og18": {"0-05": "hits#1"}}
HEARTBEAT_LEVELS = ((0.0, 0.42), (0.27, 0.26))
VOICE_RATE = 24000


def narration(episode, rows, total):
    track = np.zeros(int(total * RATE))
    for scene, start, _ in rows:
        voice, rate = soundfile.read(STUDIO / "build" / episode["id"] / "voice" / f"{scene['id']}.wav")
        if rate != VOICE_RATE:
            raise ValueError(f"{scene['id']} is {rate} Hz, expected {VOICE_RATE}")
        spectrum = np.fft.rfft(voice)
        doubled = np.fft.irfft(np.pad(spectrum, (0, len(voice) * 2 // 2 + 1 - len(spectrum))), len(voice) * 2) * 2
        begin = int((start + episode["leadInSeconds"]) * RATE)
        track[begin : begin + len(doubled)] += doubled[: len(track) - begin]
    return track


def chapters_of(rows):
    names = sorted({scene["id"].split("-")[0] for scene, _, _ in rows})
    spans = {name: [(start, end) for scene, start, end in rows if scene["id"].startswith(f"{name}-")] for name in names}
    return [(name, spans[name][0][0], spans[name][-1][1]) for name in names]


def hits_of(episode, rows):
    accents = ((scene, start, text) for scene, start, _ in rows for text in scene["texts"] if text.get("tone") == "accent" and text.get("cue"))
    return [start + cue_seconds(episode, scene, text["cue"]) for scene, start, text in accents]


def add_heartbeats(track, episode, rows):
    for scene, start, _ in rows:
        for beat in scene.get("beats", []):
            moment = start + cue_seconds(episode, scene, scene["start"]) + beat
            for delay, level in HEARTBEAT_LEVELS:
                add_at(track, moment + delay, deep_hit(level))


def quiet_start(episode, scene, start):
    cue = QUIET_SCENES[episode["id"]][scene["id"]]
    return start + cue_seconds(episode, scene, cue) if cue else start


def smooth(values, seconds):
    width = int(seconds * RATE)
    summed = np.cumsum(np.concatenate([np.zeros(width), values, np.zeros(width)]))
    return ((summed[width:] - summed[:-width]) / width)[width // 2 : width // 2 + len(values)]


def mix(episode, rows):
    total = rows[-1][2]
    voice = narration(episode, rows, total)
    bed = compose(chapters_of(rows), hits_of(episode, rows), total)
    bed *= 10 ** (BED_RMS_DB / 20) / np.sqrt(np.mean(bed**2))
    speaking = np.clip(smooth((np.abs(voice) > 0.01).astype(float), 0.6) * 2, 0, 1)
    level = 1 + (1 - speaking) * DUCK_DEPTH
    for scene, start, end in rows:
        if scene["id"] in QUIET_SCENES.get(episode["id"], {}):
            level[int(quiet_start(episode, scene, start) * RATE) : int(end * RATE)] = 0
    edges = np.clip(np.minimum(np.arange(len(voice)) / (2 * RATE), (len(voice) - np.arange(len(voice))) / (3 * RATE)), 0, 1)
    mixed = voice[:, None] + bed * (np.clip(smooth(level, 0.8), 0, 2) * edges)[:, None]
    add_heartbeats(mixed, episode, rows)
    for scene, start, _ in rows:
        cue = IMPACTS.get(episode["id"], {}).get(scene["id"])
        if cue:
            add_at(mixed, start + cue_seconds(episode, scene, cue), timber_hit(0.35))
    return mixed
