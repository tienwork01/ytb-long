# Studio contract

The renderer and the verifier are written by different authors. This file is the only thing they share.
The verifier measures the rendered MP4. It never imports renderer code and never trusts renderer self-reports.

## Paths, relative to `studio/`

| Path | Content |
|---|---|
| `episodes/<id>.json` | Episode data: facts, scenes. Schema below |
| `build/<id>/voice/<scene>.wav` | Narration, mono 24 kHz |
| `build/<id>/voice/<scene>.words.json` | `[{"text":"thirty-six","start":0.72,"end":1.44}]`, seconds inside the WAV |
| `out/<id>/<scene>.mp4` | Rendered scene |
| `build/<id>/props/<scene>.json` | What the renderer was given: its `scene`, `facts` and `words` equal the episode and voice files, and the MP4 is not older than it |
| `public/assets/rights.json` | One entry per file under `public/assets/` |
| `build/bodies/<body>.png` | Orthographic side silhouette of a 3D body at rest: white body without any fin or tail fin, black background. The image width equals the total length including the tail fin |

## Video

- 1920x1080, 30 fps constant, H.264, yuv420p, AAC 48 kHz.
- Narration starts at `leadInSeconds` (episode level).
- Scene frames = round((leadInSeconds + WAV seconds + scene.holdSeconds) * 30), tolerance 1 frame.
- During the last `holdSeconds - 0.5` seconds the audio is below -45 dBFS RMS. The rule does not apply when `holdSeconds` is 0.5 or less.
- Integrated loudness of the narration between -18 and -14 LUFS, true peak at or below -1 dBTP.

## Episode JSON

```json
{
  "id": "og16",
  "leadInSeconds": 0.4,
  "facts": {
    "spine_ft": {"value": 36, "unit": "ft", "basis": "inference", "source": "S4"}
  },
  "scenes": [
    {
      "id": "2-06",
      "kind": "lengths",
      "narration": "It was thirty-six feet.",
      "holdSeconds": 2,
      "pxPerFt": 40,
      "originX": 200,
      "texts": [{"text": "SPINE 36 FT", "facts": ["spine_ft"], "cue": "spine"}],
      "cues": {"spine": {"word": "thirty-six", "nth": 1}},
      "items": [
        {"id": "spine", "shape": "column", "fact": "spine_ft", "evidence": "fossil", "lane": [300, 460], "cue": "spine"}
      ]
    }
  ]
}
```

- A cue is the start of the nth occurrence (1-based) of a word in `words.json`, compared case-insensitively without surrounding punctuation. Cue time in the video = leadInSeconds + word start. A missing `cue` means visible from frame 0.
- An item is fully absent before its cue and fully drawn 1.2 s after it. Its first pixels appear within 0.25 s of the cue.
- `facts[*].source` is non-empty. `basis` is one of `measured`, `inference`, `arithmetic`, `illustrative`.
- `texts[*].at` is the `[x, y]` pixel position of the top-left corner of the text box; letters are about 60 px high boxes (cap height at least 40 px) on one line. The letters are absent before the cue and fully opaque 0.5 s after it. On `lengths` scenes a text never overlaps an item; on `radius` and `film` scenes only the contrast rule applies. A text never sits on an item, a photo or a pale part of a film: contrast between the letters and the pixels around them inside its box is at least 4.5:1.
- A text may carry `size` (font size in px, default 60, at least 48; cap height is about 0.7 of it, so the 40 px rule becomes "at least 33 px" for a text with `size`), `tone` and `until`. `tone` sets the letter colour: `plain` 246,248,249 (default), `quiet` 190,203,211, `accent` 246,205,142. The contrast rule is the same for all three. `until` is a cue: the text is fully opaque until that cue and fully absent 0.4 s after it. Two texts may use the same place when one ends at the cue where the other begins.
- `disclosure` and `credit` are small print (27 px, letter colour 188,190,190) at the top right and the bottom left. Small print and the ruler are never an item, and a text of any tone is never an item. They are exempt from the 40 px rule.
- Every number written in `texts[*].text` equals the value of one of the facts listed in that text's `facts`.

## Scene kinds

### lengths
Items share one scale. An item spans horizontally from `originX + offsetFt * pxPerFt` (offsetFt defaults to 0) for `facts[item.fact].value * pxPerFt` pixels.
All its pixels stay inside its vertical `lane` `[top, bottom]`. Three things share item colours and are never an item: texts and `marks` (near-white, close to `reference`), and the thin dashed placeholders inside a `column` item's lane (inference colour). Nothing else with an item colour is drawn inside a lane, except that a lane may enclose the lane of an item with a different `evidence`.
An item may carry `depth`: `{"finenessFact", "atFraction", "cue"}`. From its cue, complete 0.6 s later, a near-white vertical bar with end caps stands at `atFraction` of the item width, centred on the snout height, as long as item width / fineness. Like `marks`, it is never an item.
With `fromFact` the item is first drawn at that length, visible from frame 0, and starts stretching at its cue. The final length is reached 1.2 s after the cue.

### clips, on any kind
`clips` lists real footage shown full screen on top of the scene, one after another: `{"file", "cue", "until", "caption", "at", "credit", "grade"}`. `file` is under `public/` and needs a rights entry; `grade` is an optional CSS filter.
A clip starts to fade in at `cue`, is opaque 0.3 s later and starts to fade out at `until` (a clip followed by another stays under it until that one is opaque), gone 0.3 s after `until`. While it is opaque it hides items, texts, disclosure and ruler, and shows moving footage, its `caption` (a text, same rules, at `at`) and its `credit` (small print, bottom left). The credit names the author and the licence of the rights entry. Items and texts of the scene keep their cues; when a clip hides them at a measuring time, measure them after the last clip is gone.

An item may carry `body` (`plain` or `spine`): a translucent shaded picture of the animal under the outline, clipped by nothing but always inside the outline's bounding box plus 6 px. It is dim (never one of the item colours at full strength), so the dashed outline stays the only thing measured. The fossil pieces of a `column` are shaded from top to bottom between 244,204,136 and 192,142,74 around the fossil colour.

### shots, on any kind
`shots` lists full-screen pictures under the scene's items and texts, one after another: `{"file", "cue", "startAt", "credit", "note", "grade", "zoom", "focus", "focusTo", "shade"}`. `file` is under `public/` and needs a rights entry. The first shot has no `cue` and is visible from frame 0. Every later shot starts at its cue and is opaque 0.3 s later. A shot stays until the next one is opaque; the last one stays to the end. Videos start at `startAt` seconds of the file (default 0) and must still be moving at the end of their shot: a file shorter than needed, or a frozen picture, is a defect. Stills (`.jpg`, `.png`) zoom slowly.
Picture geometry: the file covers the 1920x1080 frame (CSS `object-fit: cover`) at `object-position` x% y%, then is scaled by `zoom` around that same x% y% point. `zoom` is `[from, to]` (default `[1, 1]`), `focus` is `[x, y]` in percent (default `[50, 50]`), `focusTo` is where the focus ends (default `focus`). Zoom and focus travel together from the start of the shot to 8 frames after the next shot's cue (or the end of the scene) with progress `(1 - cos(pi t)) / 2`. `shade` darkens part of the picture: `left` up to 86% on the left third fading out at 66% of the width, `bottom` (default) up to 88% at the bottom fading out at 46% of the height, `all` 74% everywhere, `none`. A shot with a `note` also has a soft dark corner at the top right: up to 62% on 3D pictures, up to 80% on real footage and photos.
`credit` (bottom left) and `note` (top right) are small print visible exactly while their shot is. A file whose rights licence is not "Own work" needs a `credit` that names the author and the licence of the rights entry ("CC0" matches "CC0 1.0"; a 1909 publication names the year instead). A file whose name starts with `shot-` is a 3D picture and needs a `note` containing "RECONSTRUCTION" or "ILLUSTRATION". Footage of a living animal (file name starts with `white-`, `lemon-` or `great-white-`) in `shots` needs a `note` that starts with "LIVING" and names the species ("GREAT WHITE SHARK" or "LEMON SHARK"). Any other real picture may carry a `note`; when it does, it must be readable as written, and it must not contain "RECONSTRUCTION" or "ILLUSTRATION".

### shots (kind)
A scene with only `shots` and `texts`. It has no items.

### graph
A scatter graph. The plot area is x 780 to 1780 and y 170 to 900, origin bottom left, x from 0 to `xMax`, y from 0 to `yMax`, both linear. `dots` are `[x, y]` data points drawn as reference-coloured discs of radius 11 px; without `dotsCue` they are visible from frame 0, else all are in place 2.2 s after it. `line` runs from the origin with the slope `facts[yFact] / facts[xFact]` in the inference colour, solid up to `solidUntilX` and dashed beyond, complete 1.1 s after `line.cue` (or from frame 0). `readout` rises in the fossil colour from `(facts[xFact], 0)` to the line and then runs left to the y axis, complete 2.2 s after its cue. `band` is a pale horizontal strip between two facts on the y axis, complete 0.7 s after its cue.

### radius
A photo with a measured radius swept into a circle. `centre` `[x, y]`, `pxPerMm`, `radiusFact` (mm).
The photo itself may contain any colour, including the item colours; only pixels that change after a cue belong to the line and the circle. The photo drifts slowly until 0.3 s before the cue `radius`, then stays still. Radius line in the fossil colour, from the cue `radius`. Dashed circle in the inference colour, complete 1.8 s after the cue `circle`.

### film
A 3D clip with labels. `bodies` lists `{"id", "finenessFact"}`. Fineness = image width / maximum body height, measured on `build/bodies/<body>.png`.

## Additions for og22

These rules add to the ones above. Nothing above changes for scenes that do not use them.

### lengths
- `evidence` may be `measured`: the length was recorded on a real animal. Drawing: one continuous, not dashed, outline 6 px wide in the `reference` colour. An item with this evidence normally carries `body: "plain"`; the picture inside is mid-grey, never an item colour at full strength.
- New shapes: `whale-side`, `whale-top`, `ichthyotitan`, `perucetus`. Their body pictures follow the same rule as `measured`, also under a dashed outline.
- `growth`: `[{"fact", "cue"}]` after `fromFact` and `fact`. The item keeps its length until each cue in turn, then stretches to that fact, reached 1.2 s after the cue.
- `drawSeconds` on an item replaces the 1.2 s in which it is fully drawn after its cue.
- Shape `bone-row` with `count`: `count` slots of equal width side by side, together as wide as the item. The first slot holds one solid bone in the fossil colour. Every other slot holds one dashed bone in the inference colour. Slots appear from left to right.
- `hideRuler: true` on the scene: no ruler is drawn.

### bars (kind)
Horizontal bars on one linear scale, dark blue background or `shots` below. `plot: [x0, x1]` in px stands for 0 and `max`. `bars`: `[{"id", "fact", "toFact", "fromFact", "cue", "evidence", "lane"}]`. All pixels of a bar stay inside its `lane` `[top, bottom]`, and the bar is as high as the lane.
- Without `toFact` the bar runs from x0 to its value: solid for `reference` and `fossil`, a dashed outline 6 px wide for `inference` and `faint`.
- With `toFact` it is a dashed box between the two values, and nothing is drawn between x0 and the first value except the thin guide in the small-print colour.
- Absent before the cue, fully drawn 1.2 s after it. `fromFact` works as on `lengths`.
- `benchmark: {"fact", "cue"}`: a vertical near-white line 5 px wide at that value, from 30 px above the first lane to 30 px below the last one, complete 0.7 s after its cue. It may cross a bar.
- A thin vertical line in the small-print colour stands at x0. Texts follow the `lengths` rules, and a text never overlaps a bar.

### tally (kind)
`groups`: `[{"id", "fact", "area": [x, y, w, h], "columns", "cue", "evidence", "drawSeconds"}]`. One group shows as many separate equal discs as its fact says, in rows of `columns`, row by row from the top left, all inside `area`. Neighbouring discs are at least 3 px apart. Solid discs for `fossil` and `reference`; rings for `inference`. Absent before the cue, all in place `drawSeconds` (default 1.2) after it. No other pixels of that colour inside the area.

### pulse (kind)
A heart trace. The baseline runs at y 560 from x 160 to 1760 and stands for `spanSeconds`. `start` is a cue. `beats` lists seconds after that cue. The pen moves at constant speed from the cue on; the trace, reference colour, 6 px, exists only left of the pen. Each beat is one spike that begins at x = 160 + 1600 * beat / spanSeconds, is at least 200 px high in total, at most 60 px wide, and is complete 0.4 s after its moment. Between spikes the trace stays within 12 px of the baseline.

### shots
Footage of a living blue whale has a file name that starts with `blue-whale-` and needs a `note` that starts with "LIVING" and contains "BLUE WHALE".

## Additions for og18

These rules add to the ones above. Nothing above changes for scenes that do not use them.

### lengths
- New shape `ship`: a sailing ship seen from the side. The hull is one closed part that spans the full item width, so the item length is the hull length. Three masts and their sails are separate parts above the hull; none reaches past either end of the hull. All parts stay inside the lane and use the item colour by the base rule for its `evidence` (solid for `reference` and `fossil`, dashed outline for `inference` and `faint`). A `ship` item is therefore several separate pieces of the item colour, the widest of which is the hull.
- New shape `sperm-whale`: one closed side silhouette, head at the left, that spans the full item width. It follows the base rule for its `evidence` like any other single-part shape.
- Neither shape carries a body picture unless the item sets `body`; when it does, the `whale-side` rule above applies.

## Colours (sRGB before encoding)

| Meaning | `evidence` | Colour | Drawing |
|---|---|---|---|
| Fossil exists | `fossil` | 224,176,104 | Solid fill. A reconstructed column also has dashed inference-coloured placeholders for missing pieces |
| Inferred from fossils | `inference` | 110,210,240 | Dashed outline only |
| Far extrapolation | `faint` | same hue at 50% opacity | Dashed outline only |
| Living or built thing used for scale | `reference` | 235,238,240 | Solid fill |

Background of `lengths`, `radius` and `graph` scenes is dark blue, luma under 60; `shots` scenes have no background rule. Text is near-white, bold, at least 40 px high, inside a 5% safe margin, contrast at least 4.5:1.

## Rights

`rights.json`: `[{"file","sha256","licence","author","source","changes"}]`. Every file under `public/assets/` has exactly one entry with a matching hash and no empty field.
