import numpy as np

from look import chosen_look

WAVES_PER_BODY = 0.95
LARGEST_ROLL = np.radians(2.5)
CLEAR_OF_TRUNK, PECTORAL_REACH = 0.12, 0.08


def uneven_beat(phase):
    return phase + 0.05 * np.sin(2 * np.pi * 0.31 * phase) + 0.03 * np.sin(2 * np.pi * 0.47 * phase + 1.0)


def rolled(vertices, phase):
    roll = LARGEST_ROLL * np.sin(2 * np.pi * 0.23 * phase)
    x, y, z = vertices.T
    return np.stack([x, y * np.cos(roll) - z * np.sin(roll), y * np.sin(roll) + z * np.cos(roll)], axis=1)


def bent_pectorals(vertices, phase):
    x, y, z = vertices.T
    reach = np.clip((np.abs(y) - CLEAR_OF_TRUNK) / PECTORAL_REACH, 0, 1) * (x < 0.5)
    drop = 0.020 + 0.010 * np.sin(2 * np.pi * 0.6 * phase)
    return np.stack([x, y, z - drop * reach**1.6], axis=1)


def undulate_body(vertices, phase):
    if chosen_look().natural:
        return rolled(wave_through(vertices, uneven_beat(phase)), phase)
    return wave_through(vertices, phase)


def swim(vertices, phase):
    return undulate_body(bent_pectorals(vertices, phase) if chosen_look().natural else vertices, phase)


def wave_through(vertices, phase):
    x = vertices[:, 0]
    amplitude = 0.012 + 0.012 * x + 0.075 * x**3
    amplitude_slope = 0.012 + 0.225 * x**2
    wave = 2 * np.pi * (WAVES_PER_BODY * x - phase)
    centre = amplitude * np.sin(wave)
    slope = amplitude_slope * np.sin(wave) + amplitude * np.cos(wave) * 2 * np.pi * WAVES_PER_BODY
    scale = 1 / np.sqrt(1 + slope**2)
    lateral = vertices[:, 1]
    return np.stack([x - lateral * slope * scale, centre + lateral * scale, vertices[:, 2]], axis=1)
