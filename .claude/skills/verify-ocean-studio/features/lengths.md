# Things compared at one scale

## Sub-features
Solid bones, dashed guesses, faint far guesses, solid references, a length that grows into another, a difference mark, a ruler.

## How to get to it (user POV)
The viewer hears a length and sees the thing drawn at that length on the same ruler as everything else.

## Driving it with the pipeline
Add a scene with `kind: "lengths"` to the episode JSON. Each item names a fact, an evidence class, a lane and a cue word. New silhouettes go in `src/shapes/hand-drawn.json`; no component changes. Render, then verify. Proof: `scale.*`, `lane.*`, `style.*` and `sync.*` all pass.

## Gotchas
- The renderer refuses a shape taller than its lane. Make the lane bigger or lower `pxPerFt`.
- Near-white references and near-white text look the same to the verifier. Keep them apart.
