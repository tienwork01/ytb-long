import numpy as np

from creature.surface import Surface, grid_faces, smoothstep

ALONG_STEPS = 260
ACROSS_STEPS = 90
ROOT_START = 0.70
SERRATIONS = 84


def half_width(along):
    blade = 0.43 * np.clip(along / ROOT_START, 0, 1) ** 0.86
    into_root = np.clip((along - ROOT_START) / (1 - ROOT_START), 0, 1)
    return np.maximum(blade + 0.05 * np.sin(np.pi * into_root**0.7) - 0.05 * into_root**3, 0.004)


def face(side):
    along, across = np.meshgrid(np.linspace(0, 1, ALONG_STEPS), np.linspace(-1, 1, ACROSS_STEPS), indexing="ij")
    rounded = np.sqrt(np.clip(1 - across**2, 0, 1))
    edge = ROOT_START - 0.16 * (1 - np.abs(across)) + 0.05
    root = smoothstep(0.0, 0.05, along - edge)
    bulge = 0.055 + 0.075 * smoothstep(0, 0.75, along)
    thickness = bulge * rounded ** (1.0 - 0.45 * root) * (0.55 if side > 0 else 1.0)
    thickness = thickness * np.sqrt(np.clip(1 - np.clip((along - 0.80) / 0.20, 0, 1) ** 3, 0, 1)) * np.clip(along / 0.05, 0, 1) ** 0.5
    lobes = 0.03 * np.sin(np.pi * np.abs(across) ** 1.5) - 0.075 * (1 - across**2) ** 2 - 0.13 * np.abs(across) ** 5
    height = -(along + lobes * smoothstep(ROOT_START - 0.08, 1.0, along))
    serrated = 0.006 * np.sin(2 * np.pi * SERRATIONS * along) * np.abs(across) ** 24 * (along < ROOT_START)
    vertices = np.stack([across * (half_width(along) + serrated), side * thickness, height], axis=-1).reshape(-1, 3)
    neck = 1 - smoothstep(0.0, 0.055, np.abs(along - (ROOT_START - 0.16 * (1 - np.abs(across)) + 0.03)))
    faces = grid_faces(ALONG_STEPS, ACROSS_STEPS, wrap=False)
    return vertices, faces if side > 0 else faces[:, ::-1], root.ravel(), neck.ravel()


def build_tooth():
    front, back = face(-1), face(1)
    return Surface(
        np.concatenate([front[0], back[0]]),
        np.concatenate([front[1], back[1] + len(front[0])]),
        np.concatenate([front[2], back[2]]),
        np.concatenate([front[3], back[3]]),
    )
