# A 3D clip with labels

## Sub-features
Swimming bodies built from a fineness ratio, camera keys tied to spoken words, depth bars, labels.

## How to get to it (user POV)
Two animals of equal length swim side by side while the narrator names each body plan.

## Driving it with the pipeline
`bodies` lists the finenesses, `film` the camera keys and depth bars. Export silhouettes first. Preview before the long render: `blender ... --python blender/render_film.py -- --episode og16 --scene 7-06 --frames 400 --step 130 --out <empty folder>`. Proof: `film.*` and `text.*` pass, and the preview frames look right.

## Gotchas
- Stay out of close-ups: two blind judges called the close-up head a toy.
- Frames are cached by a fingerprint of the data and the Blender code, so a stopped render resumes and a changed scene starts fresh.
