---
name: ocean-shot-look
description: Plan, sample and render a 3D ocean shot for Ocean Giants so it does not look like a toy model. Use before writing, changing or rendering any Blender shot, and when choosing between Blender, real footage and AI clips for a scene.
---

# Ocean shot look

Run everything from `studio/`. The biggest waste on OG16 was rendering whole shots before anyone had agreed on the picture.

## 1. Choose the source first

| The scene shows | Use |
|---|---|
| A living animal, whole and close | Real licensed footage, then a Gemini clip |
| People, places, history | Licensed photo or film, then a ChatGPT painting |
| Inside a body, exact size, comparison, a fossil's place in a body | Blender |
| Numbers, maps, charts | Remotion |

Blind reviewers gave the final Blender look 6 to 7 out of 10 for realism as a labelled illustration, and the first drafts 3 to 5. Do not ask Blender to pass for footage.

## 2. Write the shot

- Open-water shots get the `natural` look by default, fossils keep `classic` (museum light is added later). New open-water shots go into `IN_OPEN_WATER` in `blender/look.py`.
- Keep the whole animal, tail included, inside the frame: `around_whole_animal` in `shots/camera_path.py`. Reviewers called a cropped tail a blocking fault.
- Keep a grey back and a pale belly. Too much water colour on the skin lost a blind review against the old shot.
- Vary direction, distance and depth of the animals. Reviewers called identical side-on sharks clones.
- Do not place an animal in a strict side profile unless the scene measures it.
- Move the camera with keys only. `gliding_camera` keeps speed through every key.
- Fade a solid body to a see-through one with `shots/cross_fade.py`. Blended skin draws buried fin roots and stripes on top.
- Build materials with `fade_into_water` and `worn_skin.py`, never with `Window` coordinates.

## 3. Sample, look, approve, render

```bash
uv run python pipeline/shots3d/sample.py SHOT --frames N --make
uv run python pipeline/shots3d/sample.py SHOT --frames N --approve
uv run python pipeline/shots3d/finish_shot.py SHOT N
```

1. `--make` takes 2 to 3 minutes and writes three stills and a two-second clip to `build/shot-samples/SHOT/`. It fails when the background stands still.
2. Look at both files and fix what you can see yourself.
3. The user handed approval to independent review on 24/12/2026 and does not want to be asked per sample. When the picture changes during the shot (a fade, a cut-away, a reveal), add a sheet of that moment: the three stock stills missed dark fin roots in the body-fades fade. Send the sample and the version in use today, unnamed as A and B, to Codex and to a fresh agent with the same brief. Ask each for BLOCKING and MINOR faults and a choice of A, B or NEITHER.
   Run `--approve` only when both choose the new sample. The agent that made the shot never counts as a reviewer. After a fix, make a new sample and use fresh reviewers. After three failed rounds keep the old shot and tell the user.
4. `finish_shot.py` refuses to render without an approval for the same look, length and code. Any change in `blender/` voids it: finish the code first, then sample.
5. Old frames in `build/shots3d/SHOT` belong to the classic look. Move the folder to `build/backup/` before a natural render.

Make all samples of an episode in one batch and review them together. Full HD costs about 3 to 4 seconds a frame on the GTX 1650 Ti.

## 4. After any change to the look

```bash
uv run python blender/test_natural_look.py
```

Render one classic frame and compare it with the backup in `build/backup/blender-truoc-natural-20261224`: a difference above 1 grey level is a defect.

## Known limits

- The look check measures only whether the water moves. It can pass when a large animal fills the frame. It says nothing about beauty.
- The approval code has no automatic test. Only its refusals were seen working.
- Shark bodies are simple, fin rays end in a straight cut, and the spine looks like a hose.
