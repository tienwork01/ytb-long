from dataclasses import dataclass, replace

import numpy as np

from creature.surface import Surface, grid_faces, smoothstep
from look import chosen_look

FIN_SPAN_STEPS = 40
FIN_CHORD_POINTS = 28
BURIED_SHARE = 0.34


@dataclass(frozen=True)
class FinPlan:
    root: tuple
    direction: tuple
    root_chord: float
    span: float
    sweep: float
    tip_chord: float
    dark_tip: float = 0.0
    thickness: float = 0.09
    root_shadow: float = 0.0
    contact_span: tuple = (0.20, 0.46)
    droop: float = 0.0


def fin_outline(plan, span_fraction):
    leading = plan.sweep * span_fraction**1.15
    chord = (plan.root_chord - plan.tip_chord) * (1 - span_fraction) ** 0.72 + plan.tip_chord
    hollow = 1 - 0.20 * np.sin(np.pi * np.clip((span_fraction - 0.12) / 0.80, 0, 1))
    rounding = np.sqrt(np.clip(1 - np.clip((span_fraction - 0.84) / 0.16, 0, 1) ** 2, 0, 1))
    flare = 0.30 * plan.root_chord * (1 - smoothstep(0.0, 0.34, span_fraction))
    chord = chord * hollow
    return leading - 0.7 * flare + chord * (1 - rounding) * 0.5, chord * rounding + flare


def airfoil():
    turn = np.linspace(0, 2 * np.pi, FIN_CHORD_POINTS, endpoint=False)
    along = 0.5 * (1 - np.cos(turn))
    profile = 2.6 * np.sqrt(along) * (1 - along) ** 1.05
    return along, np.sign(np.sin(turn)) * profile


def is_paired_fin(plan):
    return plan.root[1] != 0 and plan.root[0] < 0.5


def shoulder(span_fraction):
    return 2.5 * np.exp(-((span_fraction / 0.10) ** 1.2))


def build_fin(plan):
    natural = chosen_look().natural and is_paired_fin(plan)
    reach = np.linspace(-BURIED_SHARE if natural else 0, 1, FIN_SPAN_STEPS)
    span_fraction = np.clip(reach, 0, 1)
    leading, chord = fin_outline(plan, span_fraction)
    along, profile = airfoil()
    direction = np.asarray(plan.direction, dtype=float)
    direction /= np.linalg.norm(direction)
    normal = np.cross(direction, (1.0, 0.0, 0.0))
    offset_x = leading[:, None] + chord[:, None] * along[None, :]
    swelling = 1 + 1.9 * (1 - smoothstep(0.0, 0.40, span_fraction)) + (shoulder(span_fraction) if natural else 0)
    sinking = 1 - np.clip(-reach / BURIED_SHARE, 0, 1) ** 1.5
    offset_normal = (chord * swelling * sinking)[:, None] * plan.thickness * 0.5 * profile[None, :]
    spread = (plan.span * reach)[:, None, None] * direction
    spread = spread - np.array([0.0, 0.0, plan.droop * plan.span]) * (span_fraction**2)[:, None, None]
    vertices = np.asarray(plan.root) + spread + offset_x[..., None] * (1.0, 0.0, 0.0) + offset_normal[..., None] * normal
    upper_side = np.where(offset_normal * normal[2] >= 0, 1.0, 0.25) if abs(normal[2]) > 0.3 else np.ones_like(offset_x)
    if natural:
        upper_side = upper_side * smoothstep(0.02, 0.60, span_fraction)[:, None]
    tip = plan.dark_tip * smoothstep(0.78, 0.98, span_fraction)[:, None] * np.ones_like(offset_x)
    root_shadow = -1.0 if natural else plan.root_shadow
    contact = root_shadow * (1 - smoothstep(*plan.contact_span, span_fraction))[:, None] * np.ones_like(offset_x)
    return Surface(vertices.reshape(-1, 3), grid_faces(FIN_SPAN_STEPS, FIN_CHORD_POINTS, wrap=True)[:, ::-1], upper_side.ravel(), (tip + contact).ravel())


def pectoral_plan(depth, side):
    return FinPlan(root=(0.245, side * 0.17 * depth, -0.24 * depth), direction=(0, side * 0.80, -0.6), root_chord=0.092, span=0.198, sweep=0.115, tip_chord=0.018, dark_tip=0.7, thickness=0.10, root_shadow=0.75)


def pelvic_plan(depth, side):
    return FinPlan(root=(0.60, side * 0.14 * depth, -0.29 * depth), direction=(0, side * 0.6, -0.8), root_chord=0.045, span=0.04, sweep=0.03, tip_chord=0.01, root_shadow=0.5)


def fade_at_root(plans):
    long_fade, short_fade = (0.10, 0.34), (0.02, 0.16)
    return [replace(plan, root_shadow=-1.0, contact_span=long_fade if plan.root_shadow > 0.6 else short_fade) if plan.root[2] else plan for plan in plans]


def fin_plans(depth):
    return [
        FinPlan(root=(0.345, 0, 0.44 * depth), direction=(0, 0, 1), root_chord=0.128, span=0.112, sweep=0.094, tip_chord=0.018, thickness=0.11),
        FinPlan(root=(0.742, 0, 0.17 * depth), direction=(0, 0, 1), root_chord=0.026, span=0.022, sweep=0.02, tip_chord=0.007),
        FinPlan(root=(0.752, 0, -0.17 * depth), direction=(0, 0, -1), root_chord=0.026, span=0.022, sweep=0.02, tip_chord=0.007),
        FinPlan(root=(0.862, 0, 0), direction=(0, 0, 1), root_chord=0.075, span=0.148, sweep=0.116, tip_chord=0.022, thickness=0.12),
        FinPlan(root=(0.862, 0, 0), direction=(0, 0, -1), root_chord=0.075, span=0.122, sweep=0.090, tip_chord=0.018, thickness=0.12),
        *(pectoral_plan(depth, side) for side in (-1, 1)),
        *(pelvic_plan(depth, side) for side in (-1, 1)),
    ]
