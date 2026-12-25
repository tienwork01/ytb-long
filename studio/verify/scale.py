import numpy as np
from PIL import Image, ImageFilter


COLOURS = {
    "fossil": np.array([224, 176, 104]),
    "inference": np.array([110, 210, 240]),
    "reference": np.array([235, 238, 240]),
}
COLOUR_DISTANCE = 42
SAFE_FRACTION = 0.05
MIN_DASH_AREA = 12


def component_boxes(mask):
    parent = []
    boxes = []
    previous = []

    def root(index):
        while parent[index] != index:
            parent[index] = parent[parent[index]]
            index = parent[index]
        return index

    for y, row in enumerate(mask):
        changes = np.diff(np.r_[False, row, False].astype(np.int8))
        current = []
        for start, end in zip(np.flatnonzero(changes == 1), np.flatnonzero(changes == -1)):
            index = len(parent)
            parent.append(index)
            boxes.append([int(start), int(end), y, y + 1, int(end - start)])
            current.append((int(start), int(end), index))
            for old_start, old_end, old_index in previous:
                if old_start <= end and start <= old_end:
                    parent[root(index)] = root(old_index)
        previous = current
    merged = {}
    for index, box in enumerate(boxes):
        representative = root(index)
        if representative not in merged:
            merged[representative] = box.copy()
        else:
            target = merged[representative]
            target[0] = min(target[0], box[0])
            target[1] = max(target[1], box[1])
            target[2] = min(target[2], box[2])
            target[3] = max(target[3], box[3])
            target[4] += box[4]
    return list(merged.values())


def substantial_mask(mask, min_area=MIN_DASH_AREA, min_width=3, min_height=1):
    kept = np.zeros_like(mask)
    for left, right, top, bottom, area in component_boxes(mask):
        if area >= min_area and right - left >= min_width and bottom - top >= min_height:
            kept[top:bottom, left:right] |= mask[top:bottom, left:right]
    return kept


def colour_mask(frame, evidence):
    if evidence == "faint":
        pixels = frame.astype(np.float32)
        neighbors = np.stack([np.roll(pixels, shift, axis=axis)
                              for axis, shift in ((0, 12), (0, -12), (1, 12), (1, -12))])
        background = np.median(neighbors, axis=0)
        expected = (background + COLOURS['inference']) / 2
        difference = np.max(np.abs(pixels - expected), axis=2)
        return (difference < 25) & (pixels[:, :, 1] > background[:, :, 1] + 25)
    target = COLOURS[evidence]
    return np.max(np.abs(frame.astype(np.int16) - target), axis=2) <= COLOUR_DISTANCE


def extent(mask):
    coordinates = np.nonzero(mask)
    if not coordinates[0].size:
        return None
    return [int(coordinates[1].min()), int(coordinates[1].max()) + 1,
            int(coordinates[0].min()), int(coordinates[0].max()) + 1]


def clear_visible_text(mask, frame, scene, lane_top):
    from .text_pixels import text_region_bounds

    for entry in scene.get('texts', []):
        if 'at' not in entry:
            continue
        top, bottom, left, right = text_region_bounds(frame, entry)
        if top == bottom or left == right or bottom <= lane_top or top >= lane_top + mask.shape[0]:
            continue
        mask[max(0, top - lane_top):min(mask.shape[0], bottom - lane_top),
             max(0, left - 2):min(mask.shape[1], right + 2)] = False


def clear_small_print(mask, frame, scene):
    from .reading import small_print_bounds

    for kind in ('disclosure', 'credit'):
        if not scene.get(kind):
            continue
        top, bottom, left, right = small_print_bounds(frame, kind)
        region = frame[top:bottom, left:right].astype(np.int16)
        red, green, blue = region.transpose(2, 0, 1)
        letters = (red >= 130) & (green - red <= 70) & (blue - green <= 50)
        expanded = Image.fromarray(letters.astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(5))
        mask[top:bottom, left:right] &= np.asarray(expanded) == 0


def lane_mask(frame, item, scene=None):
    top, bottom = item["lane"]
    mask = colour_mask(frame[top:bottom], item["evidence"])
    if scene is not None:
        clear_visible_text(mask, frame, scene, top)
    return substantial_mask(mask, min_width=1, min_height=3)


def measurement_mask(frame, item, scene, expected_start, expected_width):
    top, bottom = item['lane']
    mask = colour_mask(frame[top:bottom], item['evidence'])
    clear_visible_text(mask, frame, scene, top)
    allowance = max(4, int(expected_width * .05))
    mask[:, :max(0, int(expected_start) - allowance)] = False
    mask[:, min(mask.shape[1], int(expected_start + expected_width) + allowance):] = False
    return mask


def length_bounds(mask, item):
    if item.get('shape') != 'ship':
        return extent(mask)
    if item['evidence'] in ('inference', 'faint'):
        # The hull is below the rigging. Its dashed strokes need a shared bounding box.
        bands = list(row_runs(mask.any(axis=1)))
        if not bands:
            return None
        top, bottom = bands[-1]
        left, right, _, _ = extent(mask[top:bottom])
        return [left, right, top, bottom]
    hull = max((box for box in component_boxes(mask) if box[4] >= MIN_DASH_AREA),
               key=lambda box: (box[3], box[1] - box[0]), default=None)
    return hull[:4] if hull is not None else None


def length_checks(frame, scene, facts, before=False):
    checks = []
    for item in scene["items"]:
        if before and "fromFact" not in item:
            continue
        fact_name = item.get("fromFact") if before else item["fact"]
        value = float(facts[fact_name]["value"])
        scale = float(scene["pxPerFt"])
        expected = value * scale
        expected_start = scene["originX"] + item.get("offsetFt", 0) * scale
        mask = measurement_mask(frame, item, scene, expected_start, expected)
        bounds = length_bounds(mask, item)
        name = f"scale.{item['id']}{'.before' if before else ''}"
        measured = 'absent' if bounds is None else bounds[1] - bounds[0]
        checks.append((name, measured, expected, expected * 0.015,
                       bounds is not None and abs(measured - expected) <= expected * 0.015))
        checks.append((f"{name}.origin", 'absent' if bounds is None else bounds[0], expected_start,
                       max(2, expected * 0.015), bounds is not None and abs(bounds[0] - expected_start) <= max(2, expected * 0.015)))
        lane_bounds = extent(mask) if item.get('shape') == 'ship' else bounds
        bounds_y = 'absent' if lane_bounds is None else [lane_bounds[2] + item['lane'][0], lane_bounds[3] + item['lane'][0]]
        outside = colour_mask(frame, item['evidence'])
        outside[item['lane'][0]:item['lane'][1]] = False
        for other in scene.get('laneItems', scene['items']):
            if other is not item and (other['evidence'] == item['evidence'] or
                                      (item['evidence'] == 'reference' and other['evidence'] == 'measured') or
                                      (item['evidence'] == 'inference' and other.get('shape') == 'bone-row') or
                                      (item['evidence'] == 'faint' and other['evidence'] == 'inference')):
                top, bottom = other['lane']
                outside[top:bottom] = False
        for other in scene.get('laneItems', scene['items']):
            if other is not item and other.get('shape') == 'column':
                top, bottom = other['lane']
                outside[top:bottom] = False
        clear_visible_text(outside, frame, scene, 0)
        clear_small_print(outside, frame, scene)
        if item['evidence'] == 'reference':
            for mark in scene.get('marks', []):
                x0 = scene['originX'] + float(facts[mark['fromFact']]['value']) * scale
                x1 = scene['originX'] + float(facts[mark['toFact']]['value']) * scale
                outside[max(0, mark['y'] - 25):mark['y'] + 26, max(0, int(min(x0, x1)) - 3):int(max(x0, x1)) + 4] = False
        stray = substantial_mask(outside, min_area=24, min_width=6, min_height=3).any()
        checks.append((f"lane.{item['id']}", bounds_y if not stray else 'outside lane', item['lane'], 0,
                       bounds is not None and not stray))
    return checks


def style_checks(frame, scene):
    checks = []
    if scene["kind"] != "lengths":
        return checks
    inference_brightness = []
    faint_brightness = []
    for item in scene["items"]:
        mask = lane_mask(frame, item, scene)
        bounds = extent(mask)
        name = f"style.{item['id']}"
        if bounds is None:
            checks.append((name, 'absent', item["evidence"], "visible", False))
            if item["evidence"] in ("inference", "faint"):
                checks.append((f"{name}.dashes", 'absent', ">= 6 strokes", 0, False))
            continue
        evidence = item["evidence"]
        expected = "filled" if evidence in ("fossil", "reference") else "outline"
        shape = item.get('shape')
        hull = length_bounds(mask, item) if shape == 'ship' else None
        fill_bounds = hull if hull is not None and expected == 'filled' else bounds
        left, right, top, bottom = fill_bounds
        interior = mask[top + 3:bottom - 3, left + 3:right - 3]
        fill = float(interior.mean()) if interior.size else 0.0
        passed = fill > 0.35 if expected == "filled" else fill < 0.20
        checks.append((name, round(fill, 4), expected, "fill fraction 0.35/0.20", passed))
        if shape == 'ship':
            rigging = hull is not None and bounds[2] < hull[2]
            checks.append((f'{name}.rigging', rigging, 'separate rigging above hull', 0, rigging))
        if shape == 'sperm-whale' and expected == 'filled':
            pieces = sum(box[4] >= MIN_DASH_AREA for box in component_boxes(mask))
            checks.append((f'{name}.silhouette', pieces, 'one filled silhouette', 0, pieces == 1))
        if expected == "outline":
            components = [box for box in component_boxes(mask) if box[4] >= MIN_DASH_AREA]
            strokes = len(components)
            spanning = any(box[1] - box[0] >= .8 * (right - left) for box in components)
            checks.append((f"{name}.dashes", strokes, ">= 6 strokes", 0, strokes >= 6 and not spanning))
        top_lane, bottom_lane = item['lane']
        brightness = float(frame[top_lane:bottom_lane][mask].mean())
        if evidence == "inference":
            inference_brightness.append(brightness)
        if evidence == "faint":
            faint_brightness.append(brightness)
    if any(item['evidence'] == 'faint' for item in scene['items']):
        reference_brightness = min(inference_brightness) if inference_brightness else float(COLOURS['inference'].mean())
        ratio = max(faint_brightness) / reference_brightness if faint_brightness else 'absent'
        checks.append(("style.faint_dimness", ratio, "<0.65", 0, bool(faint_brightness) and ratio < 0.65))
    return checks


def centre_component(mask, centre):
    x, y = centre
    x, y = int(round(x)), int(round(y))
    nearby = mask[max(0, y - 5):y + 6, max(0, x - 5):x + 6]
    rows, columns = np.nonzero(nearby)
    if not rows.size:
        return np.zeros_like(mask)
    rows += max(0, y - 5)
    columns += max(0, x - 5)
    closest = np.argmin((rows - y) ** 2 + (columns - x) ** 2)
    y, x = int(rows[closest]), int(columns[closest])
    connected = np.zeros_like(mask)
    connected[y, x] = True
    pending = [(y, x)]
    while pending:
        row, column = pending.pop()
        for next_row in range(max(0, row - 1), min(mask.shape[0], row + 2)):
            for next_column in range(max(0, column - 1), min(mask.shape[1], column + 2)):
                if mask[next_row, next_column] and not connected[next_row, next_column]:
                    connected[next_row, next_column] = True
                    pending.append((next_row, next_column))
    return connected


def radius_checks(frame, scene, facts, before=None):
    circle_before = before.get('circle') if isinstance(before, dict) else before
    line_before = before.get('radius') if isinstance(before, dict) else before
    centre = np.asarray(scene["centre"])
    expected = float(facts[scene["radiusFact"]]["value"]) * float(scene["pxPerMm"])
    x0 = max(0, int(centre[0] - expected - 12))
    x1 = min(frame.shape[1], int(centre[0] + expected + 13))
    y0 = max(0, int(centre[1] - expected - 12))
    y1 = min(frame.shape[0], int(centre[1] + expected + 13))
    region = frame[y0:y1, x0:x1]
    changed = np.ones(region.shape[:2], dtype=bool) if circle_before is None else np.max(np.abs(region.astype(np.int16) - circle_before[y0:y1, x0:x1].astype(np.int16)), axis=2) > 12
    mask = colour_mask(region, "inference") & changed
    y, x = np.nonzero(mask)
    x += x0
    y += y0
    if not x.size:
        return [("radius", 'absent', expected, expected * 0.015, False),
                ("radius.centre", 'absent', centre.tolist(), expected * 0.015, False),
                ("radius.dashes", 'absent', ">= 6 transitions", 0, False),
                ("radius.line", 'absent', expected, expected * 0.015, False)]
    distance = np.hypot(x - centre[0], y - centre[1])
    measured = float(np.median(distance))
    annulus = np.abs(distance - expected) < max(3, expected * 0.015)
    centre_measured = [float((x.min() + x.max()) / 2), float((y.min() + y.max()) / 2)]
    angles = np.arctan2(y - centre[1], x - centre[0])
    bins = np.histogram(angles[annulus], bins=1440, range=(-np.pi, np.pi))[0]
    occupied = bins > 0
    empty = ~occupied
    if occupied.any():
        for start, end in row_runs(np.r_[empty, empty]):
            if start < 1440 and end - start <= 2:
                occupied[np.arange(start, end) % 1440] = True
    transitions = int(np.count_nonzero(occupied != np.roll(occupied, 1)))
    line_changed = np.ones(region.shape[:2], dtype=bool) if line_before is None else np.max(np.abs(region.astype(np.int16) - line_before[y0:y1, x0:x1].astype(np.int16)), axis=2) > 12
    fossil = centre_component(colour_mask(region, "fossil") & line_changed, centre - [x0, y0])
    fy, fx = np.nonzero(fossil)
    fx += x0
    fy += y0
    line_length = float(np.max(np.hypot(fx - centre[0], fy - centre[1]))) if fx.size else 'absent'
    return [
        ("radius", measured, expected, expected * 0.015, abs(measured - expected) <= expected * 0.015),
        ("radius.centre", centre_measured, centre.tolist(), expected * 0.015,
         np.linalg.norm(np.asarray(centre_measured) - centre) <= expected * 0.015),
        ("radius.dashes", transitions, ">= 6 transitions", 0, transitions >= 6),
        ("radius.line", line_length, expected, expected * 0.015,
         bool(fx.size) and abs(line_length - expected) <= expected * 0.015),
    ]


def safe_margin_check(frame):
    height, width = frame.shape[:2]
    margin_x = int(width * SAFE_FRACTION)
    margin_y = int(height * SAFE_FRACTION)
    strips = (frame[:margin_y], frame[height - margin_y:],
              frame[margin_y:height - margin_y, :margin_x],
              frame[margin_y:height - margin_y, width - margin_x:])
    count = sum(int(((np.min(strip, axis=2) > 190) | colour_mask(strip, 'fossil') |
                     colour_mask(strip, 'inference')).sum()) for strip in strips)
    return ("safe_margin", count, 0, 0, count == 0)


def row_runs(mask):
    changes = np.diff(np.r_[False, mask, False].astype(np.int8))
    return zip(np.flatnonzero(changes == 1), np.flatnonzero(changes == -1))
