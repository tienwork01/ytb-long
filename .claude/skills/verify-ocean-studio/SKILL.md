---
name: verify-ocean-studio
description: Build a scene of an Ocean Giants episode from its JSON and prove the rendered MP4 is right (scale, evidence style, voice sync, text, audio, rights). Use before calling any scene, episode or change to studio/ done.
---

# Verify the Ocean Giants studio

The product is an MP4, not code. A scene is VERIFIED only when the verifier measured the rendered file and exited 0, and a person or a fresh agent looked at frames from it. Otherwise report NOT VERIFIED (a check failed) or INCONCLUSIVE (a check could not run). A green unit test is not evidence about a scene: the first verifier passed its ten own tests and crashed on the first real video.

Run everything from `studio/`. `CONTRACT.md` is the only thing the renderer and the verifier share.

## Launch

No server. Dependencies are pinned in `package.json` and `pyproject.toml`; Blender 5.3 comes from the system.

```bash
.venv/bin/python voice/synthesize.py --episode episodes/og16.json          # WAV + word timings
blender --background --factory-startup --python-exit-code 1 --python blender/render_silhouettes.py -- --episode og16   # only when a body changes
.venv/bin/python pipeline/render.py --episode og16 --scene 2-06             # out/og16/2-06.mp4
```

`--scene` can repeat; leave it out for the whole episode. A film scene took about 9 minutes for 14 seconds on the GTX 1650 Ti; the flat scenes under a minute.

## Doctor

```bash
npx tsc --noEmit && npx remotion versions && .venv/bin/python -m unittest verify.test_verify
```

## Drive

```bash
.venv/bin/python pipeline/verify_scenes.py --episode og16                    # every scene that has not passed yet, four at a time
.venv/bin/python -m verify.verify --episode episodes/og16.json --scene 2-06   # one scene, no record: 0 pass, 1 fail, 2 inconclusive
.venv/bin/python pipeline/ready_scenes.py --episode og16                     # passed, not verified, or why it is stale
.venv/bin/python pipeline/red/red_test.py                                        # renders known defects; every line must say CAUGHT
```

`assemble.py` joins the full episode only when `verify_scenes.py` recorded a pass for each exact MP4. Changing a video or the verifier voids the pass.

`data.fresh` fails when the JSON, facts or word timings changed after the last render: render again. A long static stretch (`picture.freeze`) means the scene needs another beat tied to a spoken word, not a busier background.

Run `red_test.py` after any change in `verify/` (about 13 minutes). A check nobody has seen fail proves nothing.

## Evidence

- Keep the verifier output and at least one frame per cue. Look at the frames: the verifier cannot judge beauty, whether the wording is good, or whether a shark looks like a toy.
- For looks, give a fresh agent anonymous frames next to competitor frames and ask for flaws. Never tell it which set is ours.
- When a check fails, decide first whether the scene or the ruler is wrong, by eye, on the frame. Fix the wrong one. Never widen a tolerance to get green.
- The renderer author does not edit `verify/`, and the verifier author does not read `src/`, `blender/`, `voice/` or `pipeline/`.

## Cleanup

Nothing keeps running. `build/red/` is scratch. Keep `out/` and the reports. Old frame folders in `build/<episode>/film/<scene>-<fingerprint>/` are safe to delete once the scene is final; ask before deleting.

## Known blind spots

See `features/README.md`. Say them out loud in every report.
