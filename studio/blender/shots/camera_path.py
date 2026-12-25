from dataclasses import dataclass

import numpy as np

from creature.surface import smoothstep
from look import chosen_look

SETTLING_SECONDS = 1.5
SWAY = ((0.10, 0.9, 0.0), (0.08, 0.7, 1.0), (0.13, 1.1, 0.4))
AIM_SWAY = 0.35
USUAL_DISTANCE = 12.0
ROOM_AROUND = 1.28


@dataclass(frozen=True)
class CameraKey:
    seconds: float
    position: tuple
    aim: tuple


def around_whole_animal(keys, shift):
    if not chosen_look().natural:
        return keys
    along = np.array([shift, 0.0, 0.0])
    aims = [np.asarray(key.aim) for key in keys]
    return [CameraKey(key.seconds, tuple(aim + along + ROOM_AROUND * (np.asarray(key.position) - aim)), tuple(aim + along)) for key, aim in zip(keys, aims)]


def stepped_camera(keys, seconds):
    for before, after in zip(keys, keys[1:]):
        if seconds < after.seconds:
            share = smoothstep(0, 1, (seconds - before.seconds) / (after.seconds - before.seconds))
            return tuple(np.asarray(start) * (1 - share) + np.asarray(end) * share for start, end in ((before.position, after.position), (before.aim, after.aim)))
    return keys[-1].position, keys[-1].aim


def velocities(times, points):
    if len(times) == 1:
        return np.zeros_like(points)
    inner = (points[2:] - points[:-2]) / (times[2:] - times[:-2])[:, None]
    first = (points[1] - points[0]) / (times[1] - times[0])
    last = (points[-1] - points[-2]) / (times[-1] - times[-2])
    return np.vstack([first, inner, last])


def glide(times, points, seconds):
    speeds = velocities(times, points)
    if seconds >= times[-1]:
        return points[-1] + speeds[-1] * SETTLING_SECONDS * (1 - np.exp(-(seconds - times[-1]) / SETTLING_SECONDS))
    index = max(int(np.searchsorted(times, seconds, side="right")) - 1, 0)
    span = times[index + 1] - times[index]
    share = (seconds - times[index]) / span
    from_start = (1 + 2 * share) * (1 - share) ** 2 * points[index] + share * (1 - share) ** 2 * span * speeds[index]
    to_end = share**2 * (3 - 2 * share) * points[index + 1] + share**2 * (share - 1) * span * speeds[index + 1]
    return from_start + to_end


def gliding_camera(keys, seconds):
    times = np.array([key.seconds for key in keys], dtype=float)
    position = glide(times, np.array([key.position for key in keys], dtype=float), seconds)
    aim = glide(times, np.array([key.aim for key in keys], dtype=float), seconds)
    nearness = np.linalg.norm(position - aim) / USUAL_DISTANCE
    sway = nearness * np.array([size * np.sin(rate * seconds + start) for size, rate, start in SWAY])
    return position + sway, aim + AIM_SWAY * sway[[1, 2, 0]]
