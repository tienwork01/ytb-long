import numpy as np

from .scale import colour_mask, component_boxes


def bar_length(frame, scene, item, facts):
    depth = item['depth']
    width = float(facts[item['fact']]['value']) * float(scene['pxPerFt'])
    x = scene['originX'] + item.get('offsetFt', 0) * scene['pxPerFt'] + width * depth['atFraction']
    lane_top, lane_bottom = item['lane']
    left, right = max(0, round(x) - 25), min(frame.shape[1], round(x) + 26)
    mask = colour_mask(frame[lane_top:lane_bottom, left:right], 'reference')
    boxes = component_boxes(mask)
    if not boxes:
        return 'absent'
    left, right, top, bottom, _ = max(boxes, key=lambda box: box[4])
    rows = mask[top:bottom, left:right].sum(axis=1)
    stem_width = np.median(rows[rows > 0])
    caps = np.flatnonzero(rows > stem_width * 2)
    if not caps.size:
        return 'absent'
    groups = np.split(caps, np.flatnonzero(np.diff(caps) > 1) + 1)
    if len(groups) < 2:
        return 'absent'
    return float(groups[-1].mean() - groups[0].mean())


def depth_checks(frame, scene, item, facts):
    width = float(facts[item['fact']]['value']) * float(scene['pxPerFt'])
    expected = width / float(facts[item['depth']['finenessFact']]['value'])
    measured = bar_length(frame, scene, item, facts)
    return [(f"depth.{item['id']}", measured, expected, expected * .03,
             measured != 'absent' and abs(measured - expected) <= expected * .03)]


def depth_before_checks(frame, scene, item, facts):
    measured = bar_length(frame, scene, item, facts)
    return [(f"depth.{item['id']}.before", measured, 'absent', 0, measured == 'absent')]
