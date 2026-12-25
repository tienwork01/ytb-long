# Brief: independent verifier

Read `../CONTRACT.md`. Build `studio/verify/` only. Do not create or edit files outside `studio/verify/`. Do not read `studio/src/`, `studio/blender/` or `studio/voice/`: you must stay independent of the renderer.

## Deliver

1. `verify/verify.py`, run as
   `.venv/bin/python verify/verify.py --episode episodes/og16.json [--scene 2-06] [--report path.json]`
   Every check returns PASS, FAIL or INCONCLUSIVE with the measured value, the expected value and the tolerance.
   Exit 0 only when every check passes, 1 on any FAIL, 2 when there is no FAIL but something is INCONCLUSIVE (missing file, nothing found to measure). INCONCLUSIVE is never a pass.
2. `verify/test_verify.py` with `unittest`. Build small synthetic episodes and MP4s in a temporary directory. For every check: one good case passes and one case with a single seeded defect fails that check. A check nobody has seen fail proves nothing.

Split modules by responsibility (media reading, audio, scale and evidence style, data and rights, report). Python 3.12, numpy and soundfile only. No new dependencies, no network.

## Checks

- container: resolution, fps, codecs, frame count against the voice file, full decode without errors
- picture: no black or blank frame after 0.5 s; no frame-to-frame jump that looks like a dropped or corrupt frame inside a scene; longest frozen stretch reported, FAIL above holdSeconds + 1.5 s
- scale: measured pixel extent of each `lengths` item against its fact, tolerance 1.5%, at the end of the scene; with `fromFact` also before the cue
- evidence style: fossil and reference are filled, inference and faint are dashed outlines and not filled; faint is visibly dimmer than inference
- sync: first pixels of each item within 0.25 s of the spoken cue, and none earlier than 0.1 s before it
- lanes and safe margin: no text or item pixels in the outer 5% (background gradients and particles are allowed)
- radius: circle centre and radius against `pxPerMm` and the fact, tolerance 1.5%; dashed
- film: fineness of each body, tolerance 4%; all bodies the same length within 1%
- audio: loudness (BS.1770 gating), true peak with 4x oversampling, silence in the hold, narration present
- text data: numbers in `texts` match their facts, sources and basis present, spoken words in `words.json` equal `narration`
- rights: as in the contract

## Tools

- Decode with `npx remotion ffmpeg -loglevel error -i X -vf scale=W:H -pix_fmt rgb24 -c:v rawvideo -f image2pipe -` (the bundled build has no rawvideo muxer, blackdetect, freezedetect or ebur128). Probe with `npx remotion ffprobe`. Run both from `studio/`.
- RAM is tight (about 5 GB free): stream frames, never load a full 1080p scene.
- H.264 4:2:0 blurs colour edges. Choose tolerances by measuring synthetic encodes, not by guessing.

## Code rules

Small functions, one responsibility each, names that reveal intent, no magic numbers without a name, at most 4 positional arguments, no swallowed errors. No comments unless one line states a constraint the code cannot show.

## Finish

Run the tests and paste the real command output in your final message. List anything you could not verify.
