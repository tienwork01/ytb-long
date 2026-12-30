## Round 1 disposition

| Finding | Status | Round 2 evidence |
|---|---|---|
| Shot transitions | **Partly resolved** | Card duration now uses the next cue or the scene’s last frame (`verify/aviation_shots.py:51–62,104–114`). The fade checks still accept a hard cut to grid at a card cue. They measure distance from the blend segment, so its fully incoming endpoint passes on every fade frame (`verify/aviation_frames.py:239–277,291–308`). |
| Missing, late, or already visible drawing steps | **Partly resolved** | A wholly unchanged box now fails. A step already present in the baseline can still pass if later motion changes 1% of the box. The verifier has no independent step reference (`verify/aviation_drawing.py:58–85`, `verify/aviation_frames.py:62–77`). |
| Page zoom and highlight timeline | **Partly resolved** | Named cues must resolve, and sampled frames are compared with the scan. The incoming fade, exact cue scale, and gaps between drift and ring samples remain unchecked (`verify/aviation_shots.py:82–100`, `verify/aviation_page.py:242–283,340–362`). |
| Page mask leaks and coverage | **Partly resolved** | Masks now get separate rows. The incoming fade and zoom frames without a detectable ring are skipped. The inset and percentile can miss edge leaks, and one measured frame can satisfy a mask’s coverage requirement (`verify/aviation_page.py:202–218,268–301,403–413`). |
| Grid coverage and additive crossings | **Partly resolved** | Drawings get a midpoint check and major–major crossings get a median check. Ordinary file shots have no grid observer, mixed and minor crossings lack dedicated checks, and overlay exclusions apply even when the overlay is absent (`verify/aviation_frames.py:104–109,340–349`, `verify/aviation_grid.py:156–172`, `verify/aviation_overlays.py:17–35`). |
| Contain fit, gutters, and stroke | **Partly resolved** | The gutter area enters the pooled grid check and a one-pixel stroke fails. Edge occupancy does not verify source landmarks, and the stroke check accepts two or four pixels and a broad colour range (`verify/aviation_frames.py:183–189`, `verify/aviation_grid.py:189–204,221–247,271–278`). |
| Correct pages rejected by colour detection | **Partly resolved** | Sampled geometry uses the scan. Early amber ink near the highlight still counts as a premature ring, and zoom measurements still depend on amber detection (`verify/aviation_page.py:285–307,340–367`). |
| Drawing cue collisions and surplus cues | **Partly resolved** | The next cue no longer truncates endpoint capture, and frame checks slice cues to the drawing’s defined steps. Data validation still rejects an unresolved surplus cue (`verify/aviation_frames.py:44–47,85–98`, `verify/aviation_shots.py:82–100`). |
| Dark imagery and rotated contain footage | **Partly resolved** | Dark source edges can be skipped, and aviation geometry handles rotation and sample aspect ratio. The legacy contain reference still fits the decoded raster dimensions, so anamorphic footage can be compared against the wrong fit (`verify/aviation_grid.py:221–237`, `verify/aviation_frames.py:197–216`, `verify/shots.py:67–81`). |
| Text during outgoing file fades and decimal separators | **Resolved** | The file window includes the outgoing fade and the scene’s final frame. The regex catches `21,000.5 RPM` (`verify/aviation_shots.py:23,195–220`). |
| Malformed kinds and attribution | **Partly resolved** | `card: 1`, `shade: 0`, and `FIG. 123` alone fail. Any report-like word plus any figure number still passes, and some page licences are reduced to `1909` or `CC0` (`verify/aviation_shots.py:26–38,104–110,118–142,160–166`). |
| Integrated fixtures | **Partly resolved** | Independent grid pixels, letterboxed frames, and fractional-cue MP4 transitions are covered. The gutter defect still bypasses `verify_scene`, and the encoded drawing cases do not seed a missing step (`verify/test_aviation.py:42–53,259–294,433–591`). |

## New findings

### HIGH

- **A drawing can erase all grid evidence and pass** (`verify/aviation_frames.py:143–148`, `verify/aviation_grid.py:123–131`). A schematic on a bright solid background can leave fewer than 5,000 near-grid pixels. `grid_checks` then returns two failures, and the caller discards both. Use an independent drawing mask and require grid match, luma, and measurable coverage on the exposed background.
- **A transient flash can substitute for a completed step** (`verify/aviation_drawing.py:68–84`, `verify/aviation_frames.py:62–70`). Omit the degrader’s short-chain flow, flash 2% of its box after the cue, then restore the box before cue + 36. The accumulated change passes and the legacy endpoint check treats zero added pixels as success. Require step-specific evidence at cue + 36, using features that remain identifiable during motion.

### MEDIUM

- **Page variants can abort verification** (`verify/aviation_page.py:232–266,335–346`). A correct second page with no highlight cue is sampled at its opaque frame, where `before_transform` returns `None`. A page with a zoom cue but no highlight can similarly reach `zoomed(None, ...)`. Model the cue-less and page-centred variants explicitly and verify their placement and motion.
- **A step cued at scene frame 0 fails despite satisfying its box rule** (`verify/aviation_frames.py:37–48,62–65,111–114`). A first-shot degrader step can change after frame 0 and finish by frame 36, yet the legacy check demands frame −4. Use the shot’s opaque frame as the same-cue reference and verify completion with the step’s own evidence.
- **Base lines inside uncued boxes can disappear** (`verify/aviation_frames.py:87–92`, `verify/aviation_drawing.py:91–106`). With no cue for the compressor step, its base lines can vanish after opacity while the rest of the schematic remains fixed. The whole box is excluded from the base check. Keep uncued boxes in the base check and use independent base-line regions for active boxes.
- **The fade check can reject correct moving footage** (`verify/aviation_frames.py:291–307`). A red-lit subject moving into view during a correct film-to-card fade can fall far off the RGB segment from the last pre-cue frame to navy. Compare with the outgoing source at each fade frame and verify the incoming opacity against that frame’s expected composite.
- **A four-pixel amber ring can pass** (`verify/aviation_page.py:21–27,109–119,364–388`). During drift, a ring painted only across the four-pixel probe band satisfies the sampled stroke and clear bands. Measure both stroke edges and contiguous width against the registered highlight.

### LOW

- **The encoded “good” tests can succeed with failing verification rows** (`verify/test_aviation.py:477–498,513,561–591`). The page fixtures omit mandatory credits, and the drawing fixture ends at frame 59 with its step deadline at frame 81. The tests assert selected rows only. Supply valid rights and rendered credits, extend the drawing through its deadline, and assert that every applicable row passes.

This was a static review of the supplied code. The Windows shell helper failed to launch, and the approval request to retry failed. I could not run the tests or read or update `HANDOFF.md`.
