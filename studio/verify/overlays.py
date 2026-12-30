from .bars import BAR_EVIDENCE, BarsDrawing
from .drawing import whole
from .length_drawings import LENGTH_EVIDENCE, LengthDrawing, check_length_item, extended_length, ruler_visible
from .pulse import PulseDrawing
from .tally import TALLY_EVIDENCE, TallyGroup


KINDS = {'lengths', 'radius', 'graph', 'shots', 'film', 'bars', 'tally', 'pulse'}
NEW_KINDS = {'bars', 'tally', 'pulse'}


def needs_overlay(scene):
    if scene['kind'] in NEW_KINDS:
        return True
    return scene['kind'] == 'lengths' and (scene.get('hideRuler') or any(
        extended_length(item) for item in scene.get('items', [])))


def check_entries(entries, evidence):
    ids = [entry['id'] for entry in entries]
    if not ids or len(set(ids)) != len(ids) or not all(ids):
        raise ValueError('items need non-empty, unique ids')
    for entry in entries:
        if entry['evidence'] not in evidence:
            raise ValueError(f"unknown evidence {entry['evidence']!r} for {entry['id']}")


def check_lanes(entries):
    for entry in entries:
        top, bottom = entry['lane']
        if whole(bottom) > 1080 or whole(top, minimum=0) >= bottom:
            raise ValueError(f"invalid lane for {entry['id']}")


def check_areas(groups):
    for group in groups:
        x, y, width, height = group['area']
        if whole(x, minimum=0) + whole(width) > 1920 or whole(y, minimum=0) + whole(height) > 1080:
            raise ValueError(f"invalid area for {group['id']}")


def prepare_drawing(scene, facts, timing):
    kind = scene['kind']
    if kind not in KINDS:
        raise ValueError(f'unknown scene kind {kind!r}')
    if kind == 'shots' and not scene.get('shots'):
        raise ValueError('shots needs at least one source shot')
    for shot in scene.get('shots', []):
        kinds = [kind for kind in ('file', 'page', 'drawing', 'card') if shot.get(kind)]
        if len(kinds) != 1:
            raise ValueError('a shot needs exactly one of file, page, drawing, card')
        if kinds[0] in ('file', 'page', 'drawing') and not isinstance(shot[kinds[0]], str):
            raise ValueError(f'shot {kinds[0]} must be text')
        if shot.get('note') is not None and not isinstance(shot['note'], str):
            raise ValueError('shot note must be text')
    if kind == 'lengths':
        for item in scene['items']:
            check_length_item(item)
        if scene['items']:
            check_entries(scene['items'], LENGTH_EVIDENCE)
            check_lanes(scene['items'])
            for item in scene['items']:
                facts[item['fact']]['value']
                if 'fromFact' in item:
                    facts[item['fromFact']]['value']
        if 'hideRuler' in scene and not isinstance(scene['hideRuler'], bool):
            raise ValueError('hideRuler must be true or false')
        return LengthDrawings(scene, facts, timing) if needs_overlay(scene) else None
    if kind == 'tally':
        check_entries(scene['groups'], TALLY_EVIDENCE)
        check_areas(scene['groups'])
        return TallyDrawing(scene, facts, timing)
    if kind == 'bars':
        check_entries(scene['bars'], BAR_EVIDENCE)
        check_lanes(scene['bars'])
        x0, x1 = scene['plot']
        if not 0 <= x0 < x1 <= 1920:
            raise ValueError('plot must be an increasing interval within the frame')
        return BarsDrawing(scene, facts, timing)
    if kind == 'pulse':
        return PulseDrawing(scene, timing)
    return None


class LengthDrawings:
    def __init__(self, scene, facts, timing):
        self.scene = scene
        self.items = [LengthDrawing(scene, item, (facts, timing))
                      for item in scene['items'] if extended_length(item)]
        self.ruler = None
        self.observed = False

    def observe(self, frame, moment):
        self.observed = True
        for item in self.items:
            item.observe(frame, moment)
        if self.scene.get('hideRuler') and self.ruler is None and ruler_visible(frame, self.scene):
            self.ruler = moment

    def checks(self):
        rows = [row for item in self.items for row in item.checks()]
        if self.scene.get('hideRuler'):
            measured = 'no frame' if not self.observed else 'absent' if self.ruler is None else self.ruler
            rows.append(('lengths.ruler', measured, 'absent', 0, self.observed and self.ruler is None))
        return rows


class TallyDrawing:
    def __init__(self, scene, facts, timing):
        self.groups = [TallyGroup(scene, group, (facts, timing)) for group in scene['groups']]

    def observe(self, frame, moment):
        for group in self.groups:
            group.observe(frame, moment)

    def checks(self):
        return [row for group in self.groups for row in group.checks()]
