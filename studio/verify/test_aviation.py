"""Good and seeded-defect cases for the aviation look, contain, page, drawing, card, transition, text and rights rules.

Fixtures are drawn here from the contract's numbers, not from the verifier's own models.
"""

import json
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

import hashlib

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from verify import aviation_frames, aviation_grid, aviation_shots, shots
from verify.fixture_fonts import font_path
from verify.media import frames
from verify.test_og22_encoded import encode
from verify.verify import verify_scene


NAVY = np.array([10, 21, 32], dtype=float)
LINE = np.array([140, 200, 255], dtype=float)
AMBER = np.array([255, 179, 65], dtype=float)
FRAME_LINE = NAVY + .5 * (LINE - NAVY)
SMALL_PRINT = (188, 190, 190)
CREDIT = 'STUDIO · OWN WORK'
NOT_APPLICABLE = ('audio.', 'container.', 'data.fresh')
WORDS = [{'text': 'go', 'start': 1.0}, {'text': 'here', 'start': 1.3}, {'text': 'mid', 'start': 2.0},
         {'text': 'turn', 'start': 3.0}]
CUES = {name: {'word': name} for name in ('go', 'here', 'mid', 'turn')}
PAGE_SIZE = (600, 800)
HIGHLIGHT = [100, 500, 400, 60]
MASKS = [[80, 580, 40, 40], [440, 640, 40, 40]]
DRAWINGS = {'test': {'steps': [{'name': 'block', 'box': [390, 390, 320, 220]},
                               {'name': 'rotor', 'box': [890, 390, 220, 220]},
                               {'name': 'not cued', 'box': [1200, 600, 100, 100]}]}}
FADE = 9
DARKEN = 12
ZOOM = 27


def row(rows, name):
    return next(item for item in rows if item[0] == name)


def opacity(coordinates, major_period=200, minor_period=40):
    major = (coordinates % major_period) < 2
    minor = (coordinates % minor_period == 0) & ~major
    return np.where(major, .11, np.where(minor, .045, 0.0))


def grid_image(period=40, additive=False):
    """The contract grid drawn independently; crossings take the brighter line unless additive."""
    vertical = opacity(np.arange(1920), minor_period=period)[None, :]
    horizontal = opacity(np.arange(1080), minor_period=period)[:, None]
    combined = 1 - (1 - vertical) * (1 - horizontal) if additive else np.maximum(vertical, horizontal)
    return np.clip(np.round(NAVY + combined[..., None] * (LINE - NAVY)), 0, 255).astype(np.uint8)


def texture(width, height, seed=4, dark_border=0):
    generator = np.random.default_rng(seed)
    cells = generator.integers(60, 200, size=(height // 8 + 1, width // 8 + 1, 3), dtype=np.uint8)
    picture = np.kron(cells, np.ones((8, 8, 1), dtype=np.uint8))[:height, :width].copy()
    if dark_border:
        picture[:dark_border] = NAVY
        picture[-dark_border:] = NAVY
        picture[:, :dark_border] = NAVY
        picture[:, -dark_border:] = NAVY
    return picture


def contain_frame(rectangle, picture, border=3, gutters='grid', inset=0):
    """Draw a contained file: rectangle on the grid, file letterboxed inside, frame line outside."""
    frame = grid_image()
    left, top, width, height = (int(round(value)) for value in rectangle)
    frame[top - border:top + height + border, left - border:left + width + border] = np.round(FRAME_LINE)
    frame[top:top + height, left:left + width] = grid_image()[top:top + height, left:left + width]
    if gutters == 'flat':
        frame[top:top + height, left:left + width] = NAVY
    scale = min(width / picture.shape[1], height / picture.shape[0])
    inner = (round(picture.shape[1] * scale), round(picture.shape[0] * scale))
    x, y = left + (width - inner[0]) // 2, top + (height - inner[1]) // 2
    frame[y:y + inner[1], x:x + inner[0]] = np.asarray(Image.fromarray(picture).resize(inner))
    if inset:
        grid = grid_image()
        for rows, columns in ((slice(y, y + inset), slice(x, x + inner[0])),
                              (slice(y + inner[1] - inset, y + inner[1]), slice(x, x + inner[0])),
                              (slice(y, y + inner[1]), slice(x, x + inset)),
                              (slice(y, y + inner[1]), slice(x + inner[0] - inset, x + inner[0]))):
            frame[rows, columns] = grid[rows, columns]
    return frame


def page_image(variant='plain'):
    image = Image.new('RGB', PAGE_SIZE, (255, 255, 255))
    draw = ImageDraw.Draw(image)
    if variant == 'columns':
        for x in range(60, 540, 50):
            draw.rectangle((x, 80, x + 40, 760), fill=(30, 30, 30))
    else:
        for y in range(80, 760, 40):
            draw.rectangle((60, y, 540, y + 14), fill=(20, 20, 20))
    for x, y, width, height in MASKS:
        draw.rectangle((x + 10, y + 10, x + width - 10, y + height - 10), fill=(0, 0, 0))
    if variant == 'amber_ink':
        draw.rectangle((60, 100, 90, 130), fill=(255, 179, 65))
    return image


def painted(image, leaks=()):
    page = np.asarray(image).astype(np.float32).copy()
    for position, (x, y, width, height) in enumerate(MASKS):
        if position not in leaks:
            page[y:y + height, x:x + width] = 255
    return page


def page_transform(index, first, cue, zoom=.08, highlight=True):
    """Contract geometry: fit in the box, linear pre-cue zoom about the highlight, zoom to centre, slow drift."""
    box_scale = min(1640 / PAGE_SIZE[0], 890 / PAGE_SIZE[1])
    anchor = ((HIGHLIGHT[0] + HIGHLIGHT[2] / 2, HIGHLIGHT[1] + HIGHLIGHT[3] / 2) if highlight
              else (PAGE_SIZE[0] / 2, PAGE_SIZE[1] / 2))
    fixed = (960 + (anchor[0] - PAGE_SIZE[0] / 2) * box_scale, 515 + (anchor[1] - PAGE_SIZE[1] / 2) * box_scale)
    final_scale = min(1500 / HIGHLIGHT[2], 820 / HIGHLIGHT[3])
    if cue is None or index < cue:
        progress = 0 if cue is None else (index - first) / (cue - first)
        scale, centre = box_scale * (1 + zoom * progress), fixed
    elif index < cue + ZOOM:
        progress = (index - cue) / ZOOM
        scale = box_scale * (1 + zoom) + (final_scale - box_scale * (1 + zoom)) * progress
        centre = (fixed[0] + (960 - fixed[0]) * progress, fixed[1] + (540 - fixed[1]) * progress)
    else:
        scale, centre = final_scale * (1 + .002 * (index - cue - ZOOM) / 30), (960, 540)
    return scale, centre[0] - anchor[0] * scale, centre[1] - anchor[1] * scale


def place(frame, page, transform):
    """Bilinear sampling of the page at screen pixel centres."""
    scale, left, top = transform
    rows = (np.arange(1080) + .5 - top) / scale - .5
    columns = (np.arange(1920) + .5 - left) / scale - .5
    valid_rows = (rows >= -.5) & (rows <= page.shape[0] - .5)
    valid_columns = (columns >= -.5) & (columns <= page.shape[1] - .5)
    rows, columns = np.clip(rows[valid_rows], 0, page.shape[0] - 1), np.clip(columns[valid_columns], 0, page.shape[1] - 1)
    r0, c0 = np.floor(rows).astype(int), np.floor(columns).astype(int)
    r1, c1 = np.minimum(r0 + 1, page.shape[0] - 1), np.minimum(c0 + 1, page.shape[1] - 1)
    fr, fc = (rows - r0)[:, None, None], (columns - c0)[None, :, None]
    top_row = page[np.ix_(r0, c0)] * (1 - fc) + page[np.ix_(r0, c1)] * fc
    bottom_row = page[np.ix_(r1, c0)] * (1 - fc) + page[np.ix_(r1, c1)] * fc
    frame[np.ix_(valid_rows, valid_columns)] = top_row * (1 - fr) + bottom_row * fr
    return frame


def page_frame(index, first, cue, defect=None, image=None):
    """One frame of a page shot drawn from the contract text; defect names one seeded fault."""
    image = image or page_image('amber_ink' if defect == 'amber_ink' else 'plain')
    zoom = .03 if defect == 'slow_zoom' else .08
    transform = page_transform(index, first, cue, zoom, highlight=cue is not None)
    scale, left, top = transform
    if defect == 'off_centre' and cue is not None and index >= cue + ZOOM:
        left += 40
    leaks = ()
    if defect == 'mask_leak' and index == first + 5:
        leaks = (0,)
    if defect == 'zoom_leak' and cue is not None and index == cue + 14:
        leaks = (0,)
    if defect == 'second_leak' and cue is not None and index == cue + ZOOM + 6:
        leaks = (1,)
    page = painted(image, leaks)
    cover = 0.0 if cue is None or index < cue else min(1.0, (index - cue) / DARKEN) * .62
    if cue is not None:
        x, y, width, height = HIGHLIGHT
        outside = np.ones(page.shape[:2], dtype=bool)
        outside[y:y + height, x:x + width] = False
        page[outside] = page[outside] * (1 - cover) + NAVY * cover
    frame = place(grid_image().astype(np.float32), page, (scale, left, top))
    ring = 0.0 if cue is None or index < cue else min(1.0, (index - cue) / DARKEN)
    if defect == 'early_amber' and cue - 10 <= index < cue:
        ring = 1.0
    if defect == 'ring_lost' and index >= cue + ZOOM + 3:
        ring = 0.0
    if defect == 'faint_ring' and index < cue + ZOOM:
        ring = min(ring, .8)
    if ring:
        hx, hy = left + HIGHLIGHT[0] * scale, top + HIGHLIGHT[1] * scale
        outer = (int(round(hx)) - 8, int(round(hy)) - 8, int(round(hx + HIGHLIGHT[2] * scale)) + 8,
                 int(round(hy + HIGHLIGHT[3] * scale)) + 8)
        band = np.zeros((1080, 1920), dtype=bool)
        band[max(0, outer[1]):outer[3], max(0, outer[0]):outer[2]] = True
        stroke = 4 if defect == 'thin_ring' and index >= cue + ZOOM else 6
        band[max(0, outer[1] + stroke):outer[3] - stroke, max(0, outer[0] + stroke):outer[2] - stroke] = False
        frame[band] = frame[band] * (1 - ring) + AMBER * ring
    return np.clip(np.round(frame), 0, 255).astype(np.uint8)


def drawing_frame(index, steps=(30, 90), defect=None, background=None):
    if defect == 'dim':
        drawn = drawing_frame(index, steps, None, background).astype(np.float32)
        base = (grid_image() if background is None else background).astype(np.float32)
        return np.clip(np.round(base * .5 + drawn * .5), 0, 255).astype(np.uint8)
    image = Image.fromarray(grid_image() if background is None else background)
    draw = ImageDraw.Draw(image)
    blue = (110, 180, 250)
    draw.rectangle((300, 300, 1500, 800), outline=blue, width=6)
    if defect == 'late_base' and index < 20:
        draw.rectangle((300, 300, 1500, 800), outline=(40, 60, 90), width=6)
    if not (defect == 'uncued_vanish' and index >= 50):
        draw.rectangle((1215, 615, 1285, 685), outline=blue, width=4)
    first = min(1.0, max(0.0, (index - steps[0]) / 15))
    if defect == 'no_step':
        first = 0.0
    if first:
        draw.rectangle((400, 400, 700, 600), fill=tuple(int(32 + (240 - 32) * first) for _ in range(3)))
    second_start = steps[1] - 20 if defect == 'early_step' else steps[1] - 1
    second = min(1.0, max(0.0, (index - second_start) / 15))
    if defect == 'flash':
        second = 1.0 if steps[1] <= index < steps[1] + 10 else 0.0
    if defect == 'vanish' and index >= steps[1] + 40:
        second = 0.0
    if second and defect != 'empty_step':
        draw.ellipse((900, 400, 1100, 600), outline=(255, 179, 65), width=8)
        angle = index * .4
        draw.line((1000, 500, 1000 + 90 * np.cos(angle), 500 + 90 * np.sin(angle)), fill=(255, 179, 65), width=6)
    return np.asarray(image)


def small_print(frame, credit=None, note=None):
    image = Image.fromarray(frame)
    draw = ImageDraw.Draw(image)
    font = ImageFont.truetype(str(font_path(bold=True)), 27)
    if credit:
        draw.text((110, 1000), credit, font=font, fill=SMALL_PRINT)
    if note:
        draw.text((1810 - draw.textlength(note, font=font), 62), note, font=font, fill=SMALL_PRINT)
    return np.asarray(image)


def rights_entry(path, name):
    return {'file': name, 'sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'licence': 'Own work',
            'author': 'Studio', 'source': 'test fixture', 'changes': 'none'}


def observe(observer, rendered, count):
    for index in range(count):
        observer.observe(rendered(index), index)
    return observer.checks()


class Folder(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory(dir=Path(__file__).parent)
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)

    def decoded(self, image):
        folder = self.root / f'encode{len(list(self.root.iterdir()))}'
        folder.mkdir()
        video = encode(folder, [Image.fromarray(image)])
        with closing(frames(video, limit=1)) as decoded:
            return next(decoded)

    def assert_pair(self, good, bad, name):
        self.assertTrue(row(good, name)[4], row(good, name))
        self.assertFalse(row(bad, name)[4], row(bad, name))


class GridTests(Folder):
    def test_grid_passes_and_wrong_period_or_bright_particle_fails(self):
        background = np.ones((1080, 1920), dtype=bool)
        good = aviation_grid.grid_checks(self.decoded(grid_image()), background, 'g')
        for name in ('g.grid.match', 'g.grid.luma', 'g.grid.base', 'g.grid.lines_x', 'g.grid.lines_y', 'g.grid.crossings'):
            self.assertTrue(row(good, name)[4], row(good, name))
        wrong = aviation_grid.grid_checks(self.decoded(grid_image(period=50)), background, 'g')
        self.assert_pair(good, wrong, 'g.grid.lines_x')
        particle = grid_image()
        particle[500:504, 500:504] = (120, 150, 170)
        self.assert_pair(good, aviation_grid.grid_checks(self.decoded(particle), background, 'g'), 'g.grid.luma')

    def test_additive_crossings_fail(self):
        background = np.ones((1080, 1920), dtype=bool)
        good = aviation_grid.grid_checks(self.decoded(grid_image()), background, 'g')
        bad = aviation_grid.grid_checks(self.decoded(grid_image(additive=True)), background, 'g')
        self.assert_pair(good, bad, 'g.grid.crossings')

    def test_drawing_covering_the_grid_with_a_solid_background_fails(self):
        shot = {'drawing': 'x', 'steps': [], 'note': 'SCHEMATIC'}
        scene = {'texts': []}
        good = aviation_frames.drawing_grid_rows(scene, shot, self.decoded(drawing_frame(60)), 'd')
        solid = drawing_frame(60).copy()
        solid[60:1020, 100:1820] = (70, 90, 120)
        bad = aviation_frames.drawing_grid_rows(scene, shot, self.decoded(solid), 'd')
        self.assert_pair(good, bad, 'd.grid.coverage')

    def test_drawing_on_flat_navy_fails_its_grid(self):
        shot = {'drawing': 'x', 'steps': [], 'note': 'SCHEMATIC'}
        scene = {'texts': []}
        good = aviation_frames.drawing_grid_rows(scene, shot, self.decoded(drawing_frame(60)), 'd')
        flat = np.broadcast_to(NAVY.astype(np.uint8), (1080, 1920, 3)).copy()
        bad = aviation_frames.drawing_grid_rows(scene, shot, self.decoded(drawing_frame(60, background=flat)), 'd')
        self.assert_pair(good, bad, 'd.grid.lines_x')


class ContainTests(Folder):
    def sampled(self, frame, picture, aspect=(4, 3)):
        source = self.root / 'source.png'
        Image.fromarray(picture).save(source)
        shot = {'file': 'assets/source.png', 'fit': 'contain', 'aspect': list(aspect)}
        observer = aviation_frames.SampledShot({'texts': []}, 0, shot, (0, 3),
                                               (source, (picture.shape[1], picture.shape[0])))
        decoded = self.decoded(frame)
        for index in range(3):
            observer.observe(decoded, index)
        return observer.checks()

    def test_contain_passes_and_cropped_picture_fails(self):
        rectangle = aviation_grid.contain_rectangle([4, 3])
        picture = texture(1440, 1080)
        good = self.sampled(contain_frame(rectangle, picture), picture)
        for name in ('frame_line', 'frame_line.width', 'contain.rectangle', 'contain.centre', 'contain.aspect',
                     'contain.filled', 'grid.lines_x'):
            self.assertTrue(row(good, f'shot.0.first.{name}')[4], row(good, f'shot.0.first.{name}'))
        cropped = self.sampled(contain_frame((100, 56, 1720, 968), picture), picture)
        self.assert_pair(good, cropped, 'shot.0.first.contain.rectangle')

    def test_one_pixel_border_fails(self):
        rectangle = aviation_grid.contain_rectangle([4, 3])
        picture = texture(1440, 1080)
        good = self.sampled(contain_frame(rectangle, picture), picture)
        thin = self.sampled(contain_frame(rectangle, picture, border=1), picture)
        self.assert_pair(good, thin, 'shot.0.first.frame_line.width')

    def test_letterbox_gutters_need_the_grid(self):
        rectangle = aviation_grid.contain_rectangle([4, 3])
        wide = texture(1920, 1080)
        good = self.sampled(contain_frame(rectangle, wide), wide)
        flat = self.sampled(contain_frame(rectangle, wide, gutters='flat'), wide)
        self.assertTrue(row(good, 'shot.0.first.contain.filled')[4], row(good, 'shot.0.first.contain.filled'))
        self.assert_pair(good, flat, 'shot.0.first.grid.lines_x')

    def test_dark_edged_picture_is_filled_and_a_shrunken_one_is_not(self):
        rectangle = aviation_grid.contain_rectangle([4, 3])
        night = texture(1440, 1080, dark_border=6)
        good = self.sampled(contain_frame(rectangle, night), night)
        measured = row(good, 'shot.0.first.contain.filled')[1]
        self.assertTrue(all(value is not None for value in measured.values()), measured)
        shrunk = self.sampled(contain_frame(rectangle, night, inset=12), night)
        self.assert_pair(good, shrunk, 'shot.0.first.contain.filled')

    def test_contain_reference_uses_the_displayed_size(self):
        stored = texture(1440, 1080)
        square = shots.contained_picture(stored, {'fit': 'contain'})
        wide = shots.contained_picture(stored, {'fit': 'contain', 'displaySize': (1920, 1080)})
        navy_rows = lambda picture: int((np.abs(picture.astype(float) - NAVY).max(axis=2) < 4).all(axis=1).sum())
        self.assertGreater(navy_rows(wide), navy_rows(square) + 20)

    def test_rotation_and_sample_aspect_set_the_displayed_size(self):
        rotated = {'width': 1920, 'height': 1080, 'side_data_list': [{'rotation': -90}]}
        self.assertEqual(aviation_frames.displayed_size(rotated), (1080, 1920.0))
        anamorphic = {'width': 1440, 'height': 1080, 'sample_aspect_ratio': '4:3'}
        self.assertEqual(aviation_frames.displayed_size(anamorphic), (1920.0, 1080))


class PageTests(Folder):
    @classmethod
    def setUpClass(cls):
        cls.cache = {}

    def page_rows(self, defect=None, cues=CUES):
        key = (defect, tuple(cues))
        if key in self.cache:
            return self.cache[key]
        assets = self.root / 'public' / 'assets'
        assets.mkdir(parents=True, exist_ok=True)
        page_image('amber_ink' if defect == 'amber_ink' else 'plain').save(assets / 'page.png')
        shot = {'page': 'assets/page.png', 'pageSize': list(PAGE_SIZE), 'highlight': HIGHLIGHT,
                'highlightCue': 'go', 'masks': MASKS}
        scene = {'kind': 'shots', 'cues': cues, 'shots': [shot], 'texts': []}
        observer = aviation_frames.AviationFrames(self.root, scene, (WORDS, 0), 70)
        rows = observe(observer, lambda index: page_frame(index, 0, 30, defect), 70)
        rows += aviation_shots.cue_checks(scene, (WORDS, 0))
        self.cache[key] = rows
        return rows

    def test_page_passes(self):
        rows = self.page_rows()
        names = ['page.first', 'page.third', 'page.two_thirds', 'page.before_cue', 'page.zoomed', 'page.drift',
                 'page.last', 'highlight.before', 'highlight.darken', 'highlight.centre', 'highlight.size',
                 'highlight.ring.zoomed', 'highlight.ring.last', 'mask.0', 'mask.1', 'grid.match']
        for name in names:
            self.assertTrue(row(rows, f'shot.0.{name}')[4], row(rows, f'shot.0.{name}'))

    def test_amber_frame_below_full_opacity_at_cue_plus_0_4_s_fails(self):
        self.assert_pair(self.page_rows(), self.page_rows('faint_ring'), 'shot.0.highlight.ring_opacity')

    def test_credit_is_read_when_the_highlight_cue_is_the_opaque_frame(self):
        assets = self.root / 'public' / 'assets'
        assets.mkdir(parents=True, exist_ok=True)
        page_image().save(assets / 'page.png')
        shot = {'page': 'assets/page.png', 'pageSize': list(PAGE_SIZE), 'masks': MASKS, 'cue': 'go',
                'highlight': HIGHLIGHT, 'highlightCue': 'here', 'credit': CREDIT}
        scene = {'kind': 'shots', 'cues': CUES, 'shots': [{'card': True}, shot], 'texts': []}

        def rows_for(credit):
            observer = aviation_frames.AviationFrames(self.root, scene, (WORDS, 0), 45)
            for item in observer.observers:
                if isinstance(item, aviation_frames.SampledShot):
                    item.samples = {}

            def rendered(index):
                if index < 30:
                    return grid_image()
                page = small_print(page_frame(index, 30, 39), CREDIT if credit else None)
                return fade(grid_image(), page, index, 30)

            return observe(observer, rendered, 45)

        self.assert_pair(rows_for(True), rows_for(False), 'shot.1.credit.read')

    def test_consecutive_cards_pass_and_a_dip_between_them_fails(self):
        scene = {'kind': 'shots', 'cues': CUES, 'shots': [{'card': True}, {'card': True, 'cue': 'go'}], 'texts': []}

        def rows_for(dip):
            observer = aviation_frames.AviationFrames(self.root, scene, (WORDS, 0), 45)
            for item in observer.observers:
                if isinstance(item, aviation_frames.SampledShot):
                    item.samples = {}

            def rendered(index):
                frame = grid_image()
                if 30 <= index < 39 and dip == 'dark':
                    return (frame * .4).astype(np.uint8)
                if 30 <= index < 39 and dip == 'dropout':
                    return np.broadcast_to(NAVY.astype(np.uint8), frame.shape).copy()
                return frame

            return observe(observer, rendered, 45)

        good = rows_for(None)
        self.assert_pair(good, rows_for('dark'), 'shot.1.transition.fade')
        self.assert_pair(good, rows_for('dropout'), 'shot.1.transition.grid')

    def test_invalid_page_size_is_reported_not_raised(self):
        shot = {'page': 'assets/page.png', 'pageSize': [600, 0], 'masks': MASKS}
        scene = {'kind': 'shots', 'cues': CUES, 'shots': [shot], 'texts': []}
        rows = aviation_frames.AviationFrames(self.root, scene, (WORDS, 0), 30).checks()
        self.assertFalse(row(rows, 'shot.0.page_geometry')[4], row(rows, 'shot.0.page_geometry'))

    def test_four_pixel_amber_frame_fails(self):
        self.assert_pair(self.page_rows(), self.page_rows('thin_ring'), 'shot.0.highlight.ring.last')

    def test_slow_pre_cue_zoom_fails(self):
        self.assert_pair(self.page_rows(), self.page_rows('slow_zoom'), 'shot.0.page.before_cue')

    def test_amber_frame_lost_during_drift_fails(self):
        self.assert_pair(self.page_rows(), self.page_rows('ring_lost'), 'shot.0.highlight.ring.last')

    def test_mask_leak_before_cue_fails(self):
        self.assert_pair(self.page_rows(), self.page_rows('mask_leak'), 'shot.0.mask.0')

    def test_mask_leak_during_zoom_fails(self):
        self.assert_pair(self.page_rows(), self.page_rows('zoom_leak'), 'shot.0.mask.0')

    def test_second_mask_leak_fails_on_its_own_row(self):
        rows = self.page_rows('second_leak')
        self.assertTrue(row(rows, 'shot.0.mask.0')[4], row(rows, 'shot.0.mask.0'))
        self.assert_pair(self.page_rows(), rows, 'shot.0.mask.1')

    def test_amber_before_cue_fails(self):
        self.assert_pair(self.page_rows(), self.page_rows('early_amber'), 'shot.0.highlight.before')

    def test_amber_ink_away_from_the_highlight_passes(self):
        rows = self.page_rows('amber_ink')
        self.assertTrue(row(rows, 'shot.0.highlight.before')[4], row(rows, 'shot.0.highlight.before'))

    def test_highlight_off_centre_fails(self):
        self.assert_pair(self.page_rows(), self.page_rows('off_centre'), 'shot.0.highlight.centre')

    def test_page_variants_without_cue_or_highlight_are_measured(self):
        assets = self.root / 'public' / 'assets'
        assets.mkdir(parents=True, exist_ok=True)
        page_image().save(assets / 'page.png')
        plain = {'page': 'assets/page.png', 'pageSize': list(PAGE_SIZE), 'masks': MASKS, 'cue': 'go'}
        scene = {'kind': 'shots', 'cues': CUES, 'shots': [{'card': True}, plain], 'texts': []}
        observer = aviation_frames.AviationFrames(self.root, scene, (WORDS, 0), 60)
        for item in observer.observers:
            if isinstance(item, aviation_frames.SampledShot):
                item.samples = {}

        def rendered(index):
            if index < 30:
                return grid_image()
            page = page_frame(index, 30, None).astype(np.float32)
            alpha = min(1.0, (index - 30) / FADE)
            return np.clip(np.round(grid_image() * (1 - alpha) + page * alpha), 0, 255).astype(np.uint8)

        rows = observe(observer, rendered, 60)
        self.assertTrue(row(rows, 'shot.1.page.first')[4], row(rows, 'shot.1.page.first'))
        unlit = dict(plain, highlightCue='go')
        data = aviation_shots.page_checks(self.root, {'shots': [unlit]})
        self.assertFalse(row(data, 'shot.0.highlight_declared')[4])
        observer = aviation_frames.AviationFrames(self.root, dict(scene, shots=[unlit]), (WORDS, 0), 60)
        rows = observe(observer, lambda index: page_frame(index, 0, None), 60)
        self.assertTrue(row(rows, 'shot.0.page.first')[4], row(rows, 'shot.0.page.first'))

    def test_misspelled_highlight_cue_fails(self):
        rows = self.page_rows(cues={'gone': {'word': 'go'}})
        self.assertFalse(row(rows, 'data.cue.shot.0.highlightCue')[4])
        self.assertFalse(row(rows, 'shot.0.highlight')[4])


class DrawingTests(Folder):
    def drawing_rows(self, defect=None, steps=(30, 90), words=WORDS, names=('go', 'turn'), drawing='test',
                     caption=None):
        (self.root / 'drawings.json').write_text(json.dumps(DRAWINGS), encoding='utf-8')
        shot = {'drawing': drawing, 'steps': list(names), 'note': 'SCHEMATIC'}
        texts = [] if caption is None else [{'text': caption, 'facts': [], 'cue': 'mid', 'at': [900, 420]}]
        scene = {'kind': 'shots', 'cues': CUES, 'shots': [shot], 'texts': texts}
        observer = aviation_frames.AviationFrames(self.root, scene, (words, 0), 160)
        observer.observers[0].middle = -1

        def rendered(index):
            frame = drawing_frame(index, steps, defect)
            if caption is not None and index >= 60:
                frame = frame.copy()
                frame[440:500, 905:1000] = 246
            return frame

        return observe(observer, rendered, 160)

    def test_caption_over_a_step_box_before_its_cue_passes(self):
        rows = self.drawing_rows(caption='AB')
        for name in ('shot.0.box.1.quiet', 'shot.0.box.1.quiet_coverage', 'shot.0.box.1.changes'):
            self.assertTrue(row(rows, name)[4], row(rows, name))

    def test_caption_hiding_most_of_a_step_box_fails_coverage(self):
        self.assert_pair(self.drawing_rows(caption='AB'), self.drawing_rows(caption='ABCDEFG'),
                         'shot.0.box.1.quiet_coverage')

    def test_drawing_step_with_continuing_motion_passes_and_early_step_fails(self):
        good = self.drawing_rows()
        self.assertTrue(row(good, 'shot.0.step.0.early')[4], row(good, 'shot.0.step.0.early'))
        self.assert_pair(good, self.drawing_rows('early_step'), 'shot.0.step.1.early')

    def test_steps_thirty_frames_apart_pass(self):
        words = [{'text': 'go', 'start': 1.0}, {'text': 'turn', 'start': 2.0}]
        rows = self.drawing_rows(steps=(30, 60), words=words)
        for name in ('shot.0.step.0.early', 'shot.0.step.1.early'):
            self.assertTrue(row(rows, name)[4], row(rows, name))

    def test_step_boxes_and_base_lines_pass(self):
        rows = self.drawing_rows()
        for name in ('drawing_defined', 'base', 'box.0.quiet', 'box.0.changes', 'box.1.quiet', 'box.1.changes'):
            self.assertTrue(row(rows, f'shot.0.{name}')[4], row(rows, f'shot.0.{name}'))

    def test_step_that_changes_nothing_in_its_box_fails(self):
        self.assert_pair(self.drawing_rows(), self.drawing_rows('empty_step'), 'shot.0.box.1.changes')

    def test_step_showing_early_in_its_box_fails(self):
        self.assert_pair(self.drawing_rows(), self.drawing_rows('early_step'), 'shot.0.box.1.quiet')

    def test_base_lines_fading_in_after_the_opaque_frame_fail(self):
        self.assert_pair(self.drawing_rows(), self.drawing_rows('late_base'), 'shot.0.base')

    def test_drawing_missing_from_the_registry_fails(self):
        self.assert_pair(self.drawing_rows(), self.drawing_rows(drawing='unlisted'), 'shot.0.drawing_defined')

    def cut_rows(self, defect=None):
        """A card, then a drawing whose first step shares the drawing's own cue."""
        (self.root / 'drawings.json').write_text(json.dumps(DRAWINGS), encoding='utf-8')
        shot = {'drawing': 'test', 'cue': 'go', 'steps': ['go'], 'note': 'SCHEMATIC'}
        scene = {'kind': 'shots', 'cues': CUES, 'shots': [{'card': True}, shot], 'texts': []}
        observer = aviation_frames.AviationFrames(self.root, scene, (WORDS, 0), 80)
        for item in observer.observers:
            if isinstance(item, aviation_frames.DrawingShot):
                item.middle = -1
            if isinstance(item, aviation_frames.SampledShot):
                item.samples = {}
        steps = (0, 10 ** 6) if defect == 'instant_step' else (30, 10 ** 6)
        return observe(observer, lambda index: grid_image() if index < 30 else drawing_frame(index, steps), 80)

    def test_first_step_on_the_shot_cue_that_changes_nothing_after_opaque_fails(self):
        self.assert_pair(self.cut_rows(), self.cut_rows('instant_step'), 'shot.1.box.0.changes')

    def test_drawing_at_half_opacity_fails_its_colours(self):
        good, dim = self.drawing_rows(), self.drawing_rows('dim')
        for label in ('opaque', 'middle', 'last'):
            self.assert_pair(good, dim, f'shot.0.palette.{label}')

    def test_step_vanishing_after_its_deadline_fails(self):
        self.assert_pair(self.drawing_rows(), self.drawing_rows('vanish'), 'shot.0.box.1.persists')

    def test_transient_flash_instead_of_a_step_fails(self):
        self.assert_pair(self.drawing_rows(), self.drawing_rows('flash'), 'shot.0.box.1.changes')

    def test_uncued_box_base_lines_vanishing_fail(self):
        self.assert_pair(self.drawing_rows(), self.drawing_rows('uncued_vanish'), 'shot.0.base')

    def test_step_cued_at_frame_zero_passes(self):
        words = [{'text': 'go', 'start': 0.0}, {'text': 'turn', 'start': 3.0}]
        rows = self.drawing_rows(steps=(0, 90), words=words)
        for name in ('shot.0.step.0.early', 'shot.0.box.0.quiet', 'shot.0.box.0.changes', 'shot.0.base'):
            self.assertTrue(row(rows, name)[4], row(rows, name))

    def test_unresolved_step_cue_fails(self):
        rows = self.drawing_rows(names=('go', 'missing'))
        self.assertFalse(row(rows, 'shot.0.step.1.early')[4], row(rows, 'shot.0.step.1.early'))


class EncodedHarness(unittest.TestCase):
    """Scenes drawn here, encoded to H.264 and measured through verify_scene, with valid rights and credits."""

    WORDS = [{'text': 'next', 'start': 1.004}, {'text': 'mark', 'start': 1.69}, {'text': 'step', 'start': 1.5}]

    @classmethod
    def setUpClass(cls):
        directory = tempfile.TemporaryDirectory(dir=Path(__file__).parent)
        cls.directory = directory
        cls.root = Path(directory.name)
        assets = cls.root / 'public' / 'assets'
        assets.mkdir(parents=True)
        page_image('columns').save(assets / 'first.png')
        page_image().save(assets / 'second.png')
        (cls.root / 'film').mkdir()
        film = encode(cls.root / 'film', [Image.fromarray(film_frame(index)) for index in range(120)])
        (assets / 'film.mp4').write_bytes(film.read_bytes())
        (assets / 'rights.json').write_text(json.dumps([
            rights_entry(assets / name, name) for name in ('first.png', 'second.png', 'film.mp4')]), encoding='utf-8')
        (cls.root / 'drawings.json').write_text(json.dumps(DRAWINGS), encoding='utf-8')
        voice = cls.root / 'build' / 'fixture' / 'voice'
        voice.mkdir(parents=True)
        (voice / 's.words.json').write_text(json.dumps(cls.WORDS), encoding='utf-8')
        cls.results = {}

    @classmethod
    def tearDownClass(cls):
        cls.directory.cleanup()

    def measure(self, key, scene, images):
        if key in self.results:
            return self.results[key]
        folder = self.root / f'frames_{len(self.results)}'
        folder.mkdir()
        video = encode(folder, [Image.fromarray(image) for image in images])
        out = self.root / 'out' / 'fixture'
        out.mkdir(parents=True, exist_ok=True)
        video.replace(out / 's.mp4')
        scene = dict(scene, id='s', kind='shots', look='aviation', narration='next mark step', holdSeconds=1,
                     cues={name: {'word': name} for name in ('next', 'mark', 'step')}, texts=[])
        episode = {'id': 'fixture', 'facts': {}, 'leadInSeconds': 0, 'scenes': [scene]}
        rows = [(item.check, item.measured, item.expected, item.tolerance, item.status == 'PASS', item.status)
                for item in verify_scene(self.root, episode, scene)]
        self.results[key] = rows
        return rows

    def assert_all_applicable_pass(self, rows):
        failing = [item for item in rows if not item[0].startswith(NOT_APPLICABLE) and not item[4]]
        self.assertEqual(failing, [])

    def assert_pair(self, good, bad, name):
        self.assertTrue(row(good, name)[4], row(good, name))
        self.assertFalse(row(bad, name)[4], row(bad, name))


def film_frame(index):
    """Moving footage: a 16:9 texture scrolling eight pixels a frame."""
    return np.roll(texture(1920, 1080, seed=9), 8 * index, axis=1)


def fade(outgoing, incoming, index, start, frames=FADE):
    alpha = min(1.0, max(0.0, (index - start) / frames))
    return np.clip(np.round(outgoing.astype(np.float32) * (1 - alpha) + incoming.astype(np.float32) * alpha),
                   0, 255).astype(np.uint8)


class EncodedPageTests(EncodedHarness):
    """Two pages: a cross-fade at a fractional cue, then highlight, zoom and drift."""

    NEXT, MARK, COUNT = 30, 51, 100

    def scene_rows(self, defect=None):
        first = page_image('columns')
        images = []
        for index in range(self.COUNT):
            outgoing = small_print(page_frame(index, 0, None, image=first), CREDIT)
            incoming = small_print(page_frame(index, self.NEXT, self.MARK,
                                              'zoom_leak' if defect == 'gap_and_leak' else None), CREDIT)
            if defect == 'gap_and_leak' and self.NEXT <= index < self.NEXT + FADE:
                outgoing = grid_image()
            start = self.NEXT - 6 if defect == 'early_start' else self.NEXT
            if defect == 'wipe' and self.NEXT <= index < self.NEXT + FADE:
                edge = 1920 * (index - self.NEXT) // FADE
                image = outgoing.copy()
                image[:, :edge] = incoming[:, :edge]
                images.append(image)
                continue
            images.append(fade(outgoing, incoming, index, start))
        scene = {'shots': [{'page': 'assets/first.png', 'pageSize': list(PAGE_SIZE), 'masks': MASKS, 'credit': CREDIT},
                           {'page': 'assets/second.png', 'pageSize': list(PAGE_SIZE), 'cue': 'next', 'credit': CREDIT,
                            'highlight': HIGHLIGHT, 'highlightCue': 'mark', 'masks': MASKS}]}
        return self.measure(('page', defect), scene, images)

    def test_good_scene_passes_every_applicable_row(self):
        self.assert_all_applicable_pass(self.scene_rows())

    def test_gap_during_fade_fails(self):
        self.assert_pair(self.scene_rows(), self.scene_rows('gap_and_leak'), 'shot.1.transition.gap')

    def test_mask_leak_during_zoom_fails_after_encoding(self):
        self.assert_pair(self.scene_rows(), self.scene_rows('gap_and_leak'), 'shot.1.mask.0')

    def test_fade_starting_before_the_cue_fails(self):
        self.assert_pair(self.scene_rows(), self.scene_rows('early_start'), 'shot.1.transition.start')

    def test_wipe_instead_of_a_cross_fade_fails(self):
        self.assert_pair(self.scene_rows(), self.scene_rows('wipe'), 'shot.1.transition.uniform')


class EncodedFrozenPageTests(EncodedHarness):
    """A page without a highlight cue: the general freeze rule must catch it standing still."""

    COUNT = 120

    def scene_rows(self, frozen):
        images = []
        for index in range(self.COUNT):
            page = page_frame(index, 0, None) if frozen else page_frame(index, 0, self.COUNT + 1)
            images.append(small_print(page, CREDIT))
        scene = {'shots': [{'page': 'assets/second.png', 'pageSize': list(PAGE_SIZE), 'masks': MASKS, 'credit': CREDIT}]}
        return self.measure(('frozen', frozen), scene, images)

    def test_page_held_still_for_four_seconds_fails_the_freeze_rule(self):
        self.assert_pair(self.scene_rows(False), self.scene_rows(True), 'picture.freeze')


class EncodedTransitionTests(EncodedHarness):
    """A page fading into a drawing or a card."""

    NEXT, STEP, COUNT = 30, 45, 90

    def scene_rows(self, kind, defect=None):
        first = page_image('columns')
        images = []
        for index in range(self.COUNT):
            outgoing = small_print(page_frame(index, 0, None, image=first), CREDIT)
            if kind == 'card':
                incoming = grid_image()
            else:
                incoming = small_print(drawing_frame(index, (self.STEP, 10 ** 6), defect), note='SCHEMATIC')
            if defect == 'gap' and self.NEXT <= index < self.NEXT + FADE:
                outgoing = grid_image()
            frames_long = {'slow': 15, 'cut': 1, 'late_cut': 1}.get(defect, FADE)
            start = {'cut': self.NEXT - 1, 'late_cut': self.NEXT + FADE - 1}.get(defect, self.NEXT)
            image = fade(outgoing, incoming, index, start, frames_long)
            if defect == 'dip' and self.NEXT <= index < self.NEXT + FADE:
                image = (image * .5 + np.array([120, 0, 120]) * .5).astype(np.uint8)
            images.append(image)
        second = ({'card': True, 'cue': 'next'} if kind == 'card' else
                  {'drawing': 'test', 'cue': 'next', 'steps': ['step'], 'note': 'SCHEMATIC'})
        scene = {'shots': [{'page': 'assets/first.png', 'pageSize': list(PAGE_SIZE), 'masks': MASKS, 'credit': CREDIT},
                           second]}
        return self.measure((kind, defect), scene, images)

    def test_good_drawing_scene_passes_every_applicable_row(self):
        self.assert_all_applicable_pass(self.scene_rows('drawing'))

    def test_good_card_scene_passes_every_applicable_row(self):
        self.assert_all_applicable_pass(self.scene_rows('card'))

    def test_gap_during_fade_into_a_drawing_fails(self):
        self.assert_pair(self.scene_rows('drawing'), self.scene_rows('drawing', 'gap'), 'shot.1.transition.gap')

    def test_missing_step_fails_after_encoding(self):
        self.assert_pair(self.scene_rows('drawing'), self.scene_rows('drawing', 'no_step'), 'shot.1.box.0.changes')

    def test_card_not_opaque_nine_frames_after_its_cue_fails(self):
        self.assert_pair(self.scene_rows('card'), self.scene_rows('card', 'slow'), 'shot.1.first.grid.match')

    def test_card_fade_that_dips_to_black_fails(self):
        self.assert_pair(self.scene_rows('card'), self.scene_rows('card', 'dip'), 'shot.1.transition.gap')

    def test_hard_cut_delayed_to_the_opaque_frame_fails(self):
        self.assert_pair(self.scene_rows('card'), self.scene_rows('card', 'late_cut'), 'shot.1.transition.blend')

    def test_hard_cut_to_a_card_fails(self):
        self.assert_pair(self.scene_rows('card'), self.scene_rows('card', 'cut'), 'shot.1.transition.fade')


class EncodedFilmTests(EncodedHarness):
    """Moving 16:9 footage contained in a 4:3 rectangle, fading into a card."""

    NEXT, COUNT = 30, 60

    def scene_rows(self, defect=None):
        rectangle = aviation_grid.contain_rectangle([4, 3])
        images = []
        for index in range(self.COUNT):
            gutters = 'flat' if defect == 'flat_gutters' else 'grid'
            film = small_print(contain_frame(rectangle, film_frame(index), gutters=gutters), CREDIT)
            images.append(fade(film, grid_image(), index, self.NEXT))
        scene = {'shots': [{'file': 'assets/film.mp4', 'fit': 'contain', 'credit': CREDIT},
                           {'card': True, 'cue': 'next'}]}
        return self.measure(('film', defect), scene, images)

    def test_good_scene_with_moving_footage_passes_every_applicable_row(self):
        self.assert_all_applicable_pass(self.scene_rows())

    def test_flat_gutters_fail_after_encoding(self):
        self.assert_pair(self.scene_rows(), self.scene_rows('flat_gutters'), 'shot.0.middle.grid.lines_x')


class DataTests(Folder):
    def test_card_length_and_extras(self):
        scene = {'kind': 'shots', 'cues': {'next': {'word': 'next'}},
                 'shots': [{'card': True}, {'file': 'assets/a.mp4', 'cue': 'next'}]}
        short = aviation_shots.card_checks(scene, aviation_shots.shot_frames(scene, [{'text': 'next', 'start': 5.9}], 0, 400))
        long = aviation_shots.card_checks(scene, aviation_shots.shot_frames(scene, [{'text': 'next', 'start': 6.1}], 0, 400))
        self.assert_pair(short, long, 'shot.0.card_length')
        shaded = dict(scene, shots=[{'card': True, 'shade': 0}, scene['shots'][1]])
        spans = aviation_shots.shot_frames(shaded, [{'text': 'next', 'start': 5.9}], 0, 400)
        self.assert_pair(short, aviation_shots.card_checks(shaded, spans), 'shot.0.card_extras')

    def test_texts_on_file_shots_and_thousands_separators(self):
        scene = {'kind': 'shots', 'look': 'aviation', 'cues': {}, 'shots': [{'file': 'assets/a.mp4'}],
                 'texts': [{'text': 'INSIDE THE CABIN', 'facts': []}, {'text': '21 THOUSAND RPM', 'facts': []}]}
        bad = dict(scene, texts=[{'text': 'ALL THE SEATS WERE FULL', 'facts': []}, {'text': '21,000 RPM', 'facts': []}])
        spans = aviation_shots.shot_frames(scene, [], 0, 100)
        good_rows = aviation_shots.text_checks(scene, ([], 0), spans, 100)
        bad_rows = aviation_shots.text_checks(bad, ([], 0), spans, 100)
        self.assert_pair(good_rows, bad_rows, 'text.0.words')
        self.assert_pair(good_rows, bad_rows, 'text.1.separators')
        for text in ('21 000 RPM', '21,000.5 RPM'):
            spaced = dict(scene, texts=[scene['texts'][0], {'text': text, 'facts': []}])
            self.assert_pair(good_rows, aviation_shots.text_checks(spaced, ([], 0), spans, 100), 'text.1.separators')

    def test_long_text_during_outgoing_film_fade_fails(self):
        words = [{'text': 'next', 'start': 2.0}]
        scene = {'kind': 'shots', 'look': 'aviation', 'cues': {'next': {'word': 'next'}},
                 'shots': [{'file': 'assets/a.mp4'}, {'card': True, 'cue': 'next'}],
                 'texts': [{'text': 'ALL THE SEATS WERE FULL', 'facts': [], 'cue': 'next'}]}
        spans = aviation_shots.shot_frames(scene, words, 0, 200)
        rows = aviation_shots.text_checks(scene, (words, 0), spans, 200)
        self.assertFalse(row(rows, 'text.0.words')[4], row(rows, 'text.0.words'))

    def test_government_credit(self):
        assets = self.root / 'public' / 'assets'
        assets.mkdir(parents=True)
        (assets / 'rights.json').write_text(json.dumps([
            {'file': 'report.png', 'author': 'NASA', 'licence': 'Gov public use permitted (NTRS)'},
            {'file': 'film.mp4', 'author': 'NASA/FAA', 'licence': 'Public domain (US government work)'}]),
            encoding='utf-8')
        good = {'shots': [{'page': 'assets/report.png', 'credit': 'NASA · GOV PUBLIC USE PERMITTED (NTRS)'},
                          {'file': 'assets/film.mp4', 'credit': 'NASA/FAA FILM · PUBLIC DOMAIN'}]}
        bad = {'shots': [{'page': 'assets/report.png', 'credit': 'NASA · NTRS'},
                         {'file': 'assets/film.mp4', 'credit': 'FAA FILM · PUBLIC DOMAIN'}]}
        good_rows = aviation_shots.government_checks(self.root, good)
        bad_rows = aviation_shots.government_checks(self.root, bad)
        self.assert_pair(good_rows, bad_rows, 'shot.0.gov_credit')
        self.assert_pair(good_rows, bad_rows, 'shot.1.gov_credit')

    def test_drawing_note_and_redrawn_credit(self):
        good = {'shots': [{'drawing': 'a', 'note': 'SCHEMATIC'},
                          {'drawing': 'b', 'note': 'REDRAWN', 'credit': 'AFTER NASA CR-168081 FIG. 12'}]}
        bad = {'shots': [{'drawing': 'a', 'note': 'DIAGRAM'},
                         {'drawing': 'b', 'note': 'REDRAWN', 'credit': 'FIG. 123'}]}
        good_rows = aviation_shots.drawing_checks(good)
        bad_rows = aviation_shots.drawing_checks(bad)
        self.assert_pair(good_rows, bad_rows, 'shot.0.drawing_note')
        self.assert_pair(good_rows, bad_rows, 'shot.1.redrawn_credit')

    def test_shot_is_exactly_one_kind_with_a_valid_value(self):
        good = aviation_shots.kind_checks({'shots': [{'card': True}]})
        for shot in ({'card': True, 'file': 'assets/a.mp4'}, {'card': 1}, {'page': ''}):
            self.assert_pair(good, aviation_shots.kind_checks({'shots': [shot]}), 'shot.0.kind')


if __name__ == '__main__':
    unittest.main()
