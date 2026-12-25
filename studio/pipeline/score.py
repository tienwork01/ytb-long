from dataclasses import dataclass

import numpy as np

RATE = 48000
TAIL_SECONDS = 4.0
CHORD_SECONDS = 9.0
PLUCK_SECONDS = 0.39
PAD_PARTIALS = ((1, 1.0), (2, 0.42), (3, 0.20), (4, 0.09), (5, 0.05))


@dataclass(frozen=True)
class Mood:
    chords: tuple
    pad: float
    pluck: float


DARK = ((38, 45, 53, 57), (34, 46, 53, 58), (36, 43, 51, 55), (38, 45, 50, 57))
CURIOUS = ((38, 50, 57, 64), (43, 50, 59, 62), (36, 48, 55, 64), (41, 48, 57, 60))
WARM = ((41, 48, 57, 64), (36, 48, 55, 62), (38, 50, 57, 65), (34, 46, 58, 62))
TENSE = ((38, 45, 53, 60), (38, 46, 53, 58), (36, 43, 53, 57), (33, 45, 52, 57))
MOODS = {
    "0": Mood(DARK, 1.0, 0.0),
    "1": Mood(CURIOUS, 0.8, 0.35),
    "2": Mood(CURIOUS, 0.7, 0.75),
    "3": Mood(WARM, 0.7, 0.70),
    "4": Mood(DARK, 1.0, 0.15),
    "5": Mood(WARM, 0.9, 0.45),
    "6": Mood(TENSE, 0.8, 0.80),
    "7": Mood(CURIOUS, 0.8, 0.40),
    "8": Mood(WARM, 1.0, 0.30),
}


def pitch(note):
    return 440.0 * 2 ** ((note - 69) / 12)


def pad_note(note, seconds, pan):
    time = np.arange(int((seconds + TAIL_SECONDS) * RATE)) / RATE
    envelope = np.clip(time / 3.0, 0, 1) ** 1.5 * np.clip((seconds + TAIL_SECONDS - time) / TAIL_SECONDS, 0, 1) ** 1.5
    drift = 1 + 0.18 * np.sin(2 * np.pi * 0.11 * time + note)
    wave = np.zeros((len(time), 2))
    for channel, detune in enumerate((0.9985, 1.0015)):
        for multiple, level in PAD_PARTIALS:
            wave[:, channel] += level * np.sin(2 * np.pi * pitch(note) * detune * multiple * time + multiple * note)
    return wave * (envelope * drift)[:, None] * np.array([1 - pan, pan]) * 2


def pluck_note(note, level):
    time = np.arange(int(1.6 * RATE)) / RATE
    body = np.sin(2 * np.pi * pitch(note) * time) + 0.35 * np.sin(4 * np.pi * pitch(note) * time) * np.exp(-6 * time)
    return level * body * np.exp(-3.4 * time) * np.clip(time / 0.006, 0, 1)


def add_at(track, start_seconds, sound):
    start = int(start_seconds * RATE)
    piece = sound[: max(0, len(track) - start)]
    track[start : start + len(piece)] += piece if piece.ndim == 2 else piece[:, None]


def play_chapter(track, start, end, mood):
    generator = np.random.default_rng(int(start * 10) + 5)
    moment, index = start, 0
    while moment < end - 1:
        chord = mood.chords[index % len(mood.chords)]
        length = min(CHORD_SECONDS, end - moment)
        for voice, note in enumerate(chord):
            add_at(track, moment, 0.16 * mood.pad * pad_note(note, length, 0.3 + 0.4 * voice / 3))
        for beat in range(int(length / PLUCK_SECONDS) if mood.pluck else 0):
            if generator.random() < 0.62:
                add_at(track, moment + beat * PLUCK_SECONDS, pluck_note(chord[1 + beat % 3] + 12, 0.10 * mood.pluck * generator.uniform(0.6, 1.0)))
        moment, index = moment + length, index + 1


def reverberate(track):
    generator = np.random.default_rng(11)
    length = int(3.2 * RATE)
    decay = np.exp(-np.arange(length) / RATE * 2.1)
    size = 1 << int(np.ceil(np.log2(len(track) + length)))
    wet = np.zeros_like(track)
    for channel in range(2):
        noise = generator.standard_normal(length) * decay
        smoothed = np.convolve(noise, np.ones(24) / 24, mode="same")
        response = smoothed / np.sqrt(np.sum(smoothed**2))
        wet[:, channel] = np.fft.irfft(np.fft.rfft(track[:, channel], size) * np.fft.rfft(response, size), size)[: len(track)]
    return 0.65 * track + 0.5 * wet


def deep_hit(level=0.5):
    time = np.arange(int(2.2 * RATE)) / RATE
    sweep = 2 * np.pi * (46 * time + 26 * (1 - np.exp(-9 * time)) / 9)
    return level * np.sin(sweep) * np.exp(-2.6 * time) * np.clip(time / 0.012, 0, 1)


def timber_hit(level=0.7):
    """A deep thud with a short splintering crack on top, for a ship's hull being struck."""
    time = np.arange(int(1.2 * RATE)) / RATE
    crack = np.random.default_rng(18).standard_normal(len(time)) * np.exp(-38 * time)
    crack = np.convolve(crack, np.ones(6) / 6, mode="same")
    return deep_hit(level)[: len(time)] + level * 0.5 * crack


def compose(chapters, hits, seconds):
    track = np.zeros((int(seconds * RATE), 2))
    for name, start, end in chapters:
        play_chapter(track, start, end, MOODS[name])
    track = reverberate(track)
    for moment in hits:
        add_at(track, moment, deep_hit())
    return track
