import subprocess
from io import BytesIO

import numpy as np
import soundfile as sf

from .media import run_remotion


SAMPLE_RATE = 48000
SHELF = (1.53512485958697, -2.69169618940638, 1.19839281085285, -1.69065929318241, 0.73248077421585)
HIGHPASS = (1.0, -2.0, 1.0, -1.99004745483398, 0.99007225036621)


def decode_audio(path):
    command = run_remotion("ffmpeg", ["-loglevel", "error", "-i", str(path), "-vn", "-ac", "2", "-ar", str(SAMPLE_RATE), "-c:a", "pcm_s24le", "-f", "wav", "-"])
    completed = subprocess.run(command, capture_output=True, check=True)
    samples, rate = sf.read(BytesIO(completed.stdout), dtype="float64", always_2d=True)
    if rate != SAMPLE_RATE or samples.shape[1] != 2:
        raise ValueError("decoded audio has wrong format")
    return samples


def biquad(samples, coefficients):
    b0, b1, b2, a1, a2 = coefficients
    output = np.empty_like(samples)
    previous_input_1 = previous_input_2 = 0.0
    previous_output_1 = previous_output_2 = 0.0
    for index, value in enumerate(samples):
        filtered = b0 * value + b1 * previous_input_1 + b2 * previous_input_2 - a1 * previous_output_1 - a2 * previous_output_2
        output[index] = filtered
        previous_input_2, previous_input_1 = previous_input_1, value
        previous_output_2, previous_output_1 = previous_output_1, filtered
    return output


def integrated_loudness(audio):
    weighted = np.column_stack([biquad(biquad(audio[:, channel], SHELF), HIGHPASS) for channel in range(audio.shape[1])])
    block = int(SAMPLE_RATE * 0.4)
    step = int(SAMPLE_RATE * 0.1)
    energies = np.array([np.mean(weighted[start:start + block] ** 2, axis=0).sum()
                         for start in range(0, len(weighted) - block + 1, step)])
    if not energies.size:
        return None
    loudness = -0.691 + 10 * np.log10(np.maximum(energies, 1e-20))
    absolute = energies[loudness >= -70]
    if not absolute.size:
        return None
    relative_gate = -0.691 + 10 * np.log10(absolute.mean()) - 10
    gated = energies[(loudness >= -70) & (loudness >= relative_gate)]
    return float(-0.691 + 10 * np.log10(gated.mean())) if gated.size else None


def true_peak(audio):
    taps = np.arange(-15, 17)
    peak = 0.0
    for phase in range(4):
        positions = taps - phase / 4
        kernel = np.sinc(positions) * np.kaiser(len(taps), 8)
        kernel /= kernel.sum()
        for channel in range(audio.shape[1]):
            filtered = np.convolve(audio[:, channel], kernel, mode="same")
            peak = max(peak, float(np.max(np.abs(filtered))))
    return 20 * np.log10(max(peak, 1e-12))


def rms_db(samples):
    if not samples.size:
        return None
    return float(20 * np.log10(max(np.sqrt(np.mean(samples ** 2)), 1e-12)))


def audio_checks(mp4, wav, lead_in, hold_seconds):
    voice, rate = sf.read(wav)
    duration = len(voice) / rate
    audio = decode_audio(mp4)
    narration = audio[int(lead_in * SAMPLE_RATE):int((lead_in + duration) * SAMPLE_RATE)]
    hold = audio[int((lead_in + duration + 0.5) * SAMPLE_RATE):]
    loudness = integrated_loudness(narration) if len(narration) else None
    peak = true_peak(audio) if len(audio) else None
    silence = rms_db(hold)
    narration_rms = rms_db(narration)
    return duration, [
        ("audio.wav", [rate, voice.ndim], [24000, 1], 0, rate == 24000 and voice.ndim == 1),
        ("audio.loudness", loudness if loudness is not None else 'absent', "-18 to -14 LUFS", 0, loudness is not None and -18 <= loudness <= -14),
        ("audio.true_peak", peak if peak is not None else 'absent', "<= -1 dBTP", 0, peak is not None and peak <= -1),
        ("audio.hold", 'not applicable' if hold_seconds <= .5 else silence if silence is not None else 'absent',
         'not applicable' if hold_seconds <= .5 else "< -45 dBFS", 0,
         hold_seconds <= .5 or (silence is not None and silence < -45)),
        ("audio.narration", narration_rms if narration_rms is not None and np.any(narration) else 'absent',
         "> -45 dBFS", 0, narration_rms is not None and narration_rms > -45),
    ]
