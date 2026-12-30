# Aviation verifier: known limits

Each line names a correct render the verifier would still fail (it fails safe), or a gap it leaves open.

## Correct renders that would fail

- Eased fade: an ease-out that is above 95% opacity on the frame before the opaque frame fails `transition.fade`, whose cap assumes a roughly linear 9-frame fade.
- Highlight cued during the incoming fade: the page is still zooming on its first opaque frame, but the grid and placement checks assume the pre-cue or final geometry there.
- Mask straddling the amber stroke: the mask check allows only paper or darkened paper, so amber drawn correctly over part of a mask counts as a leak.
- Steps cued close together: when a later step's cue falls before an earlier step's cue + 1.2 s, the earlier step's continuing motion can enter the later step's whole-frame early check (`step.N.early`).
- 2 px strokes: lines thinner than 3 px have no inner pixels, so a drawing made only of them fails the palette check's 500-pixel minimum.
- Step deadline during the outgoing fade: a step whose cue + 1.2 s falls after the next shot's cue is reported as missing its deadline frame, because each shot is observed only until the next one starts.
- Long caption estimate: the caption rectangle is estimated from text length, so a wide caption over a step box can fail `quiet_coverage` even when its letters leave most of the box visible.
- Amber ink in a scan: long amber runs near the highlight before its cue count as an early frame, and during the zoom they can feed the page position taken from the amber frame.
- Unresolved surplus step cue: a misspelled cue on a step the drawing ignores still fails, by decision (it is a data defect).
- Page with `highlightCue` but no `highlight`: fails data validation even though nothing would be drawn.
- Credits naming the year: a licence reduced to "1909" (as the base contract allows) or "CC0" is accepted, and "ARCHIVE FIG. 12" counts as naming a report and figure.

## Round-1 items left partly resolved

- Page zoom and highlight timeline: geometry during the 0.9 s zoom comes from the detected amber frame, not from the scan; drift is sampled every 30 frames, not every frame.
- Page masks: frames of the incoming fade and zoom frames where the amber frame is too faint to find are not measured; a mask visible on only one frame passes on that one measurement; the 2 px inset can hide a leak along the mask edge.
- Grid: ordinary cover-fit file shots get no grid check (nothing is exposed); only major-major crossings are measured, since minor crossings cannot be told apart after encoding; text rectangles are excluded even before their cue.
- Contain: the fill test checks edge occupancy against the source, not registered landmarks; the frame-line width accepts 2 to 4 px.
- Drawing steps: a step already visible in its pre-step frame passes if anything else in its box changes by 1%; whole-frame early checks can still attribute earlier motion to a later step (see above).
- Fades from moving footage: the pre-cue start check compares rendered frames, so a source cut just before the cue can look like an early fade.
- Cue-less pages: placement is registered once, at the first opaque frame; continuing motion is left to `picture.freeze`.
- Palette: a line at about 88% opacity on navy still falls within the 32-level colour tolerance.
- Fade uniformity: a fine blinds wipe can give every 4x3 region the same average opacity; the per-pixel blend residual catches coarse ones only where the two shots differ.
- Contain fixtures in the tests derive their rectangle from the verifier's own `contain_rectangle`, so a change to the 1720x968 box would move them too.
