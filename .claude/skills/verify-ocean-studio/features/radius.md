# A radius swept into a circle on a fossil photo

## Sub-features
Slow push-in, measured line, assumed circle, source credit.

## How to get to it (user POV)
The viewer sees the real fossil, then the measured line, then the assumed circle.

## Driving it with the pipeline
Cut the photo with `blender/cut_out_photo.py`, record the change and the new hash in `public/assets/rights.json`, and set `photoCentre`, `photoPxPerMm` (from the scale bar in the photo) and `radiusFact`. Cues must be named `radius` and `circle`. Proof: `radius*`, `sync.*`, `rights.*` pass.

## Gotchas
- The photo must be still before the line starts, or the line drifts off the bone.
- Only use photos whose licence was read on the publisher's page.
