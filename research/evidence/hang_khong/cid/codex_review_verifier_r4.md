Static review of the supplied code. The Windows shell helper and its approval retry failed, so I could neither run the tests nor read or update `HANDOFF.md`.

## Round 3 follow-up

| Finding | Status | Evidence |
|---|---|---|
| Shot transitions | **Partly** | Tile opacity fits catch coarse wipes. The fit still lacks a pixel residual and can accept a cut delayed until opacity. `verify/aviation_frames.py:287–336` |
| Missing, late, or already visible drawing steps | **Partly** | The deadline comparison catches an unchanged box. A pre-existing step plus an unrelated 1% change still passes. `verify/aviation_drawing.py:78–110` |
| Page zoom and highlight timeline | **Partly** | Pre-cue and drift samples are denser. Geometry during the zoom still comes from detected amber. `verify/aviation_page.py:318–357,389–406` |
| Page mask leaks and coverage | **Partly** | The percentile rose to 99.9. The inset, skipped fade frames, and one-measurement minimum remain. `verify/aviation_page.py:278–294,363–376,541–551` |
| Grid coverage and additive crossings | **Partly** | Drawing grid failures propagate. Ordinary file shots still lack a grid observer, crossing checks cover major–major only, and hidden overlays still exclude pixels. `verify/aviation_frames.py:131–133,522–529`, `verify/aviation_grid.py:156–172`, `verify/aviation_overlays.py:25–39` |
| Contain fit, gutters, and stroke | **Partly** | Edge occupancy still substitutes for source registration, and 2 px or 4 px strokes still pass. `verify/aviation_grid.py:221–247,271–278` |
| Correct pages rejected by colour detection | **Partly** | Authentic amber near the highlight can still trigger the early-ring check or supply the zoom transform. `verify/aviation_page.py:382–399` |
| Drawing cue collisions and surplus cues | **Partly** | Endpoint capture survives a following cue. Data validation still checks surplus cues the drawing ignores. `verify/aviation_frames.py:53–62,100–105`, `verify/aviation_shots.py:82–100` |
| Dark imagery and rotated contain footage | **Resolved** | The reference still receives the rotation- and SAR-adjusted display size. `verify/shots.py:67–78`, `verify/aviation_frames.py:231–250` |
| Malformed kinds and attribution | **Partly** | Kind validation remains strict. `ARCHIVE FIG. 12` still qualifies, and some licences still collapse to `1909` or `CC0`. `verify/aviation_shots.py:26–38,118–142` |
| Integrated fixtures | **Resolved** | Missing-step and flat-gutter defects still reach the encoded `verify_scene` harness. `verify/test_aviation.py:624–638,758–759,790–791` |
| Drawing can erase all grid evidence | **Resolved** | The reported solid-background case still fails exposed-grid coverage. `verify/aviation_frames.py:167–182`, `verify/test_aviation.py:286–293` |
| Transient flash can substitute for a step | **Resolved** | The reported flash ending before the deadline still fails. A disappearance after the deadline is a separate gap below. `verify/aviation_drawing.py:90–110`, `verify/test_aviation.py:578–579` |
| Page variants can abort | **Partly** | The previous crash paths are handled. A cue without a highlight still fails data validation, and cue-less pages still get one placement sample. `verify/aviation_page.py:318–320,464–485`, `verify/aviation_shots.py:150–153` |
| Drawing step at scene frame 0 fails | **Resolved** | Both references start at or after opacity. `verify/aviation_frames.py:55–59`, `verify/aviation_drawing.py:52–55` |
| Base lines inside uncued boxes can disappear | **Resolved** | Only cued boxes are excluded from base tracking. `verify/aviation_frames.py:103–108`, `verify/test_aviation.py:581–582` |
| Fade can reject correct moving footage | **Partly** | Fade fitting uses time-matched references. The pre-cue check still compares rendered snapshots across a possible source cut. `verify/aviation_frames.py:279–294,338–350,418–433` |
| Four-pixel amber ring can pass | **Resolved** | The earlier 4 px reproduction remains covered by the width profile and regression fixture. `verify/aviation_page.py:156–179`, `verify/test_aviation.py:437–438` |
| Encoded good tests can ignore failing rows | **Resolved** | The good-scene assertions still require every applicable row to pass. `verify/test_aviation.py:641–643,688–689,749–753,787–788` |
| Frozen cue-less page passes | **Partly** | The new four-second fixture exercises `picture.freeze`. The page observer still measures placement once, and the accepted two-page fixture still freezes its first scan. `verify/aviation_page.py:318–320`, `verify/test_aviation.py:666–689,704–718` |
| Uniformly dim drawing passes | **Partly** | The palette check targets 50% opacity. A line at 88% opacity on navy still falls within the 32-channel tolerance. `verify/aviation_drawing.py:152–158,195–203`, `verify/test_aviation.py:573–576` |
| Wipe can pass as a page cross-fade | **Partly** | The new fixture covers one left-to-right wipe. A blinds wipe can produce the same average alpha in each tile. `verify/aviation_frames.py:300–336`, `verify/test_aviation.py:676–681,700–701` |
| Amber ring misses its opacity deadline | **Resolved** | The reported 80% ring now fails a dedicated cue + 12 opacity check. `verify/aviation_page.py:389–420`, `verify/test_aviation.py:393–394` |
| Required page credit can be absent | **Resolved** | Small print is checked at opacity independently of the highlight sample label. `verify/aviation_page.py:377–380,422–431`, `verify/test_aviation.py:396–418` |
| Consecutive valid cards fail | **Resolved** | Identical valid layers now take the shared-picture branch. That branch still misses the grid dropout below. `verify/aviation_frames.py:294–307` |
| A valid caption can fail a drawing’s quiet check | **Partly** | The short-caption fixture passes. A wide estimated rectangle can still fail coverage even when the glyphs leave most of the box visible. `verify/aviation_drawing.py:63–87,111–112`, `verify/test_aviation.py:519–526` |

## New findings

### HIGH

- **A valid eased fade fails, while a delayed hard cut passes.** `verify/aviation_frames.py:287–319`. An ease-out cubic is already at 99.86% on cue + 8 and fails the 95% cap. Holding the outgoing picture through cue + 8 and cutting at cue + 9 yields nine zero alphas and passes. Verify both endpoints and require visible blend progression where the layers are distinguishable. Check each frame’s residual against that blend.
- **A grid dropout between cards passes.** `verify/aviation_frames.py:294–307,387–405`. If the grid component unmounts during a card-to-card fade and leaves flat navy, the lines disappear below the thumbnail mismatch threshold. The gap check has no differing layers to compare. Run the grid profile checks on the shared background throughout the fade.
- **A correctly rendered page can fail when its highlight starts during the incoming fade.** `verify/aviation_page.py:422–430,459–462`. With a highlight cue at shot start + 3 frames, the first opaque frame is still zooming. The grid check uses the final transform, which can cover the whole screen and force a zero-background failure. Register the in-progress page at opacity and derive grid coverage from that geometry.
- **A correctly painted mask can fail where the amber stroke crosses it.** `verify/aviation_page.py:433–457,541–549`. A white mask that straddles the highlight boundary correctly has amber drawn over part of it, but the mask check expects only paper or darkened paper. Compare the mask against the registered composite, including the stroke where it overlaps.
- **Earlier drawing motion can be flagged as a later step starting early.** `verify/aviation_frames.py:53–91,112–115,122–138`. With degrader cues at frames 30, 90, and 110, the second step’s deadline is frame 126 and its motion-filter window is empty. Continuing fuel flow from step 1 can enter the full-frame change mask and be attributed to step 2 before frame 87. Scope the early check to the current step’s registered box and apply the earlier-box exclusions there.
- **A drawing step can vanish immediately after its deadline and pass.** `verify/aviation_drawing.py:90–110,122–126`, `verify/aviation_frames.py:74–85`. A rotor in a Remotion `Sequence` that ends one frame after cue + 36 passes the endpoint check. Its disappearance is then classified as motion, and its box is excluded from base tracking. Verify that settled step content persists, using a reference that accounts for the rotor’s intended motion.
- **A correct step that settles during the outgoing fade fails.** `verify/aviation_shots.py:51–62`, `verify/aviation_frames.py:139–145`, `verify/aviation_drawing.py:104–107`. With a step deadline at frame 126 and the next shot cued at 123, the drawing is still visible until frame 132. The observer stops at 123 and reports the deadline missing. Keep the outgoing layer observable through the fade using the expected composite or layer evidence.
- **A correct schematic using 2 px strokes can fail the palette check.** `verify/aviation_drawing.py:183–200`. Ordinary axis-aligned SVG strokes can have no pixel with four drawn neighbours, so a correctly coloured schematic fails the 500-pixel minimum. Measure thin strokes with an antialiasing-aware profile and verify their colour against the grid underneath.

### MEDIUM

- **Invalid page metadata can raise before its validation rows are emitted.** `verify/aviation_frames.py:511–514`, `verify/aviation_page.py:56–59,297–310`. A page declared with `pageSize: [600, 0]` raises during observer construction. Validate image dimensions and rectangles before constructing the observer, and emit a failure for the offending shot.

### LOW

- **The contain fixtures share the geometry calculation they are meant to check.** `verify/test_aviation.py:316–324,776–785`. If the verifier’s box height changes from 968 to 950, those fixtures shrink with it. Derive fixture geometry independently from the contract.

**Verdict — NO.**
