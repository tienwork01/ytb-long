"""Pixel geometry checks for the contract scatter graph."""

import numpy as np

from .scale import colour_mask


LEFT, RIGHT = 780, 1780
TOP, BOTTOM = 170, 900
PLOT_TOLERANCE = .015


def graph_point(scene, x, y):
    return (LEFT + x / scene['xMax'] * (RIGHT - LEFT),
            BOTTOM - y / scene['yMax'] * (BOTTOM - TOP))


def near(mask, x, y, radius=15):
    x, y = round(x), round(y)
    region = mask[max(0, y - radius):min(mask.shape[0], y + radius + 1),
                  max(0, x - radius):min(mask.shape[1], x + radius + 1)]
    return bool(region.any())


def graph_checks(frame, scene, facts):
    checks = []
    reference = colour_mask(frame, 'reference')
    inference = colour_mask(frame, 'inference')
    fossil = colour_mask(frame, 'fossil')
    tolerance = max(RIGHT - LEFT, BOTTOM - TOP) * PLOT_TOLERANCE
    for index, (x, y) in enumerate(scene.get('dots', [])):
        px, py = graph_point(scene, x, y)
        region = reference[max(0, round(py - 16)):round(py + 17), max(0, round(px - 16)):round(px + 17)]
        rows, columns = np.nonzero(region)
        measured = 'absent' if not rows.size else [float(columns.mean() + round(px - 16)),
                                                    float(rows.mean() + round(py - 16))]
        error = float(np.hypot(measured[0] - px, measured[1] - py)) if rows.size else float('inf')
        checks.append((f'graph.dot.{index}', measured, [round(px, 2), round(py, 2)], tolerance,
                       rows.size >= 20 and error <= tolerance))
    line = scene.get('line')
    if line:
        slope = float(facts[line['yFact']]['value']) / float(facts[line['xFact']]['value'])
        end_x = min(float(scene['xMax']), float(scene['yMax']) / slope)
        matched = []
        for x in np.linspace(end_x * .12, end_x * .95, 12):
            px, py = graph_point(scene, x, slope * x)
            matched.append(near(inference, px, py, round(tolerance)))
        end = graph_point(scene, end_x, slope * end_x)
        checks.append(('graph.line.slope', sum(matched), '>= 10 of 12 expected points', tolerance,
                       sum(matched) >= 10))
        checks.append(('graph.line.end', near(inference, *end, round(tolerance)), [round(v, 2) for v in end],
                       tolerance, near(inference, *end, round(tolerance))))
    readout = scene.get('readout')
    if readout:
        x = float(facts[readout['xFact']]['value'])
        y = float(facts[readout['yFact']]['value'])
        corner = graph_point(scene, x, y)
        vertical = [near(fossil, *graph_point(scene, x, y * fraction), round(tolerance))
                    for fraction in (.2, .5, .8)]
        horizontal = [near(fossil, *graph_point(scene, x * fraction, y), round(tolerance))
                      for fraction in (.2, .5, .8)]
        checks.append(('graph.readout', [sum(vertical), sum(horizontal), near(fossil, *corner, round(tolerance))],
                       '3 vertical, 3 horizontal, corner', tolerance,
                       all(vertical) and all(horizontal) and near(fossil, *corner, round(tolerance))))
    band = scene.get('band')
    if band:
        low = float(facts[band['fromFact']]['value'])
        high = float(facts[band['toFact']]['value'])
        x = LEFT + .8 * (RIGHT - LEFT)
        _, upper = graph_point(scene, 0, high)
        _, lower = graph_point(scene, 0, low)
        column = frame[TOP:BOTTOM, round(x)].astype(np.float32)
        brightness = column.mean(axis=1)
        centre = brightness[round(upper) - TOP + 5:round(lower) - TOP - 5]
        above = brightness[max(0, round(upper) - TOP - 25):round(upper) - TOP - 5]
        below = brightness[round(lower) - TOP + 5:min(len(brightness), round(lower) - TOP + 25)]
        level = float(np.median(centre)) if centre.size else 0
        background = max(float(np.median(above)) if above.size else 0,
                         float(np.median(below)) if below.size else 0)
        bright = brightness > background + 8
        middle = round((upper + lower) / 2) - TOP
        if 0 <= middle < len(bright) and bright[middle]:
            first = middle
            last = middle
            while first > 0 and bright[first - 1]:
                first -= 1
            while last + 1 < len(bright) and bright[last + 1]:
                last += 1
            measured = [first + TOP, last + TOP]
            accurate = abs(measured[0] - upper) <= tolerance and abs(measured[1] - lower) <= tolerance
        else:
            measured = 'absent'
            accurate = False
        checks.append(('graph.band', measured, [round(upper, 2), round(lower, 2)], tolerance,
                       level >= background + 8 and accurate))
    return checks
