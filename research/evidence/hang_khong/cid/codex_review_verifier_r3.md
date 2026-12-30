Static review of the supplied code. The Windows shell helper failed to launch, and the approval retry failed. I could not run the tests or read or update `HANDOFF.md`.

## Round 1 items carried forward

| Finding | Status | Round 3 evidence |
|---|---|---|
| Shot transitions | **Partly** | The hard cut at the cue now fails. The fade fit still checks a single pooled alpha, so spatially wrong fades can pass. `verify/aviation_frames.py:275–295,326–336` |
| Missing, late, or already visible drawing steps | **Partly** | The deadline frame must now differ from the baseline. A step already present in that baseline can still pass if unrelated pixels change by 1%. `verify/aviation_drawing.py:59–85` |
| Page zoom and highlight timeline | **Partly** | The cue frame has an explicit scan comparison. Incoming fade geometry still lacks a per-frame check, and drift and ring checks still leave gaps. `verify/aviation_page.py:317–356,362–377` |
| Page mask leaks and coverage | **Partly** | Masks are checked across more frames. The incoming fade and zoom frames without detectable amber are skipped. The inset and percentile can still hide leaks, and one measurement can satisfy a mask. `verify/aviation_page.py:277–293,362–399,514–524` |
| Grid coverage and additive crossings | **Partly** | Drawing grid failures now propagate. Ordinary file shots still lack a grid observer, crossing checks cover only major–major intersections, and configured overlays are excluded even while hidden. `verify/aviation_frames.py:155–170,475–485`, `verify/aviation_grid.py:156–172`, `verify/aviation_overlays.py:17–35` |
| Contain fit, gutters, and stroke | **Partly** | Flat gutters now have encoded coverage. The fit check still measures edge occupancy rather than source landmarks, and the stroke still accepts 2 or 4 px. `verify/test_aviation.py:675–690`, `verify/aviation_grid.py:189–204,221–247,271–278` |
| Correct pages rejected by colour detection | **Partly** | Scan registration covers sampled geometry. Authentic amber ink near the highlight can still trigger the premature-ring failure, and zoom measurements still depend on amber detection. `verify/aviation_page.py:379–399,443–463` |
| Drawing cue collisions and surplus cues | **Partly** | Endpoint capture still survives the next step cue. Data validation still rejects an unresolved surplus cue that the drawing ignores. `verify/aviation_frames.py:49–58,96–110`, `verify/aviation_shots.py:82–100` |
| Dark imagery and rotated contain footage | **Resolved** | The legacy contain reference now receives the rotation- and SAR-adjusted display size. Edge occupancy still skips dark source bands. `verify/aviation_frames.py:219–238`, `verify/shots.py:67–78,249–252`, `verify/aviation_grid.py:229–237` |
| Malformed kinds and attribution | **Partly** | Kind validation still rejects malformed values. `ARCHIVE FIG. 12` still passes as a report identifier, and some licence strings still collapse to `1909` or `CC0`. `verify/aviation_shots.py:26–38,118–142,163–169` |
| Integrated fixtures | **Resolved** | Both the missing drawing step and flat gutters now reach `verify_scene` through encoded fixtures. `verify/test_aviation.py:549–563,657–658,689–690` |

## Round 2 findings

| Finding | Status | Round 3 evidence |
|---|---|---|
| Drawing can erase all grid evidence | **Resolved** | The bright solid-background case now fails exposed-grid coverage, and the grid failures are returned. `verify/aviation_frames.py:155–170` |
| Transient flash can substitute for a step | **Resolved** | A flash that has cleared by cue + 36 fails the endpoint comparison. `verify/aviation_drawing.py:69–85`, `verify/test_aviation.py:503–504` |
| Page variants can abort | **Partly** | Both paths avoid the reported exception. A cue without a highlight still fails data validation, and cue-less pages get one placement sample. `verify/aviation_page.py:317–341,443–453`, `verify/aviation_shots.py:150–153` |
| Drawing step at scene frame 0 fails | **Resolved** | Both step references now start at or after opacity. `verify/aviation_frames.py:48–55`, `verify/aviation_drawing.py:40–57` |
| Base lines inside uncued boxes can disappear | **Resolved** | Only cued boxes are excluded from the base check. The reported disappearance has a regression test. `verify/aviation_frames.py:98–104`, `verify/test_aviation.py:506–507` |
| Fade can reject correct moving footage | **Partly** | Fade and segment checks now use a time-matched file reference. The pre-cue check still compares rendered snapshots, so a source cut just before the cue can look like an early fade. `verify/aviation_frames.py:267–309,338–359,369–386` |
| Four-pixel amber ring can pass | **Resolved** | The width profile rejects the reported solid 4 px stroke. `verify/aviation_page.py:137–178`, `verify/test_aviation.py:386–387` |
| Encoded good tests can ignore failing rows | **Resolved** | The fixtures supply rights and credits, run past the step deadline, and assert every applicable row. `verify/test_aviation.py:537–539,566–568,589–608,623–652` |

## New findings

### HIGH

- **A frozen cue-less page passes.** The encoded good scene itself holds its first scan at a fixed scale. The observer checks one frame and never measures subsequent motion. Register the scan at multiple points in the shot and verify continuing zoom about the prescribed anchor. `verify/aviation_page.py:317–319,338–341,362–377`, `verify/test_aviation.py:120–129,591–608`
- **A uniformly dim drawing passes.** Render a first-shot schematic at 50% opacity for its entire shot. Its bright strokes still clear the base-pixel threshold, then every frame matches the dim opaque-frame baseline. Compare base strokes at opacity against an independently authored full-opacity reference. `verify/aviation_drawing.py:104–121`
- **A wipe can pass as a page cross-fade.** A left-to-right wipe between overlapping scans can produce a steadily increasing pooled alpha without exposing bare grid. Validate each fade frame against a spatially uniform blend of the two registered pages, using one fitted alpha and per-region residuals. `verify/aviation_frames.py:275–295,311–336`
- **The amber ring can miss its opacity deadline.** An amber ring at 80% opacity on paper can still clear colour detection at cue + 12. That frame checks page darkening only, so a ring that reaches full opacity at cue + 27 passes. Measure ring opacity against the registered scan at cue + 12. `verify/aviation_page.py:86–87,386–399,469–482`
- **A required rendered page credit can be absent.** If a later page’s highlight cue equals its opaque frame, that sample is called `cue`. Only a sample called `first` triggers the small-print check. A valid credit string can therefore accompany a render with no credit. Schedule an independent credit check at opacity regardless of the highlight schedule. `verify/aviation_page.py:317–329,443–468`

### MEDIUM

- **Consecutive valid cards fail.** Their grid layers are identical, so the fade fit has zero usable pixels and reports failure. Verify the shared grid composite and use an independently instrumented opacity witness to check timing when the layers are visually identical. `verify/aviation_frames.py:275–295`
- **A valid caption can fail a drawing’s quiet check.** A caption appearing over the degrader’s step box before its cue changes enough pixels to trigger the drawing check even when the schematic is correct. Isolate the drawing layer, or identify the actual caption pixels and require measurable drawing coverage in the rest of the box. `verify/aviation_frames.py:116–133`, `verify/aviation_drawing.py:59–72`
