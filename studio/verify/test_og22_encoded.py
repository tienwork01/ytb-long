import subprocess
import tempfile
import unittest
from pathlib import Path

from verify.media import frames, run_remotion
from verify.test_og22 import (FACTS, bar_frame, bars_samples, bars_scene, body_frame, checks, disc_frame,
                              length_scene, pulse_samples, PULSE_SCENE, tally_scene)
from verify.verify import verify_scene


def encode(directory, images, fps=30):
    for index, image in enumerate(images):
        image.save(directory / f'frame_{index:02d}.png')
    video = directory / 'scene.mp4'
    subprocess.run(run_remotion('ffmpeg', ['-loglevel', 'error', '-framerate', str(fps),
                                           '-i', str(directory / 'frame_%02d.png'), '-c:v', 'libx264',
                                           '-crf', '20', '-pix_fmt', 'yuv420p', str(video)]),
                   check=True, capture_output=True)
    return video


class EncodedDrawingTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory(dir=Path(__file__).parent)
        self.addCleanup(directory.cleanup)
        self.directory = Path(directory.name)

    def decode(self, images):
        size = images[0].size
        return list(frames(encode(self.directory, images), *size))

    def test_measured_outline_in_normal_scene_verification(self):
        video = encode(self.directory, [body_frame(size=(1920, 1080))])
        root = self.directory
        out = root / 'out' / 'fixture'
        out.mkdir(parents=True)
        video.rename(out / 'scene.mp4')
        scene = dict(length_scene(), id='scene', narration='', holdSeconds=0, hideRuler=True)
        episode = {'id': 'fixture', 'facts': FACTS, 'leadInSeconds': 0}
        rows = {row.check: row for row in verify_scene(root, episode, scene)}
        names = ('style.animal.final', 'style.animal.stroke.final', 'style.animal.body.final',
                 'scale.animal.final', 'lengths.ruler')
        for name in names:
            self.assertEqual(rows[name].status, 'PASS', rows[name])
        bad = dict(scene, items=[dict(scene['items'][0], fact='20')])
        rows = {row.check: row for row in verify_scene(root, episode, bad)}
        self.assertEqual(rows['scale.animal.final'].status, 'FAIL')

    def test_encoded_range_bar_and_benchmark(self):
        samples = bars_samples(bar_frame(120, ['range'], 120))
        images = [image for _, image in samples]
        decoded = self.decode(images)
        rows = checks(bars_scene(), zip((time for time, _ in samples), decoded))
        self.assertTrue(all(row.status == 'PASS' for row in rows.values()), rows)

    def test_encoded_tally_rings_count_exactly(self):
        fit, short = self.decode([disc_frame(style='inference'), disc_frame(range(6), 'inference')])
        scene = tally_scene('inference')
        rows = checks(scene, [(1, fit), (1.6, fit)])
        self.assertTrue(all(row.status == 'PASS' for row in rows.values()), rows)
        rows = checks(scene, [(1, short), (1.6, short)])
        self.assertEqual(rows['tally.discs.final'].status, 'FAIL')

    def test_encoded_pulse_preserves_pen_and_spikes(self):
        samples = pulse_samples()
        decoded = self.decode([image for _, image in samples])
        rows = checks(PULSE_SCENE, zip((time for time, _ in samples), decoded))
        self.assertTrue(all(row.status == 'PASS' for row in rows.values()), rows)


if __name__ == '__main__':
    unittest.main()
