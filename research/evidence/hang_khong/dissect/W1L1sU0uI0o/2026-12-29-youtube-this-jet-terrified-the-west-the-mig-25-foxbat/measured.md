<!-- measured.md · plates 2.0 · rendered 2026-12-29T10:11:03 from timeline.json measured 2026-12-29T09:59:01 · source 1280×720 16:9 at 30 fps, 600.00 s · deliverable 1920×1080 -->
<!-- Each block between "measured:KEY plate=N" markers is pasted verbatim into plate N of the blueprint by `dissect.py assemble`. Blocks with plate=0 are for the writer only. -->

<!-- measured:facts plate=0 -->
Timing facts at 30 fps (18000 frames, 0–17999). Every inferred statement about cuts, holds, fades or brightness must agree with these.
- Hard cuts at frames 7669, 12932, 15061, 17018.
- Fade from black over 6 f into shot 2 at frame 2442.
- Fade from black over 5 f into shot 3 at frame 3040.
- Inside shot 1, frame 1526: dip to dark over 13 f: drops to 0% of the light, then the next picture comes up.
- Inside shot 3, frame 5736: focus pull over 20 f: goes out of focus (edge sharpness x0.4).
- Inside shot 3, frame 6348: focus pull over 16 f: goes out of focus (edge sharpness x0.5).
- Inside shot 3, frame 6658: focus pull over 62 f: comes into focus (edge sharpness x3.0).
- Inside shot 3, frame 6938: focus pull over 16 f: goes out of focus (edge sharpness x0.6).
- Inside shot 3, frame 7136: focus pull over 52 f: comes into focus (edge sharpness x2.2).
- Inside shot 3, frame 7434: focus pull over 18 f: goes out of focus (edge sharpness x0.4).
- Inside shot 3, frame 7611: cut: hard cut that v1 did not split on.
- Inside shot 4, frame 8029: cut: hard cut that v1 did not split on.
- Inside shot 4, frame 8743: dip to dark over 13 f: drops to 3% of the light, then the next picture comes up.
- Inside shot 4, frame 8875: focus pull over 66 f: comes into focus (edge sharpness x1.9).
- Inside shot 4, frame 8947: dip to dark over 14 f: drops to 3% of the light, then the next picture comes up.
- Inside shot 4, frame 9335: focus pull over 60 f: comes into focus (edge sharpness x1.7).
- Inside shot 4, frame 9397: focus pull over 32 f: goes out of focus (edge sharpness x0.6).
- Inside shot 4, frame 11524: dip to dark over 15 f: drops to 0% of the light, then the next picture comes up.
- Inside shot 5, frame 13269: dip to dark over 14 f: drops to 0% of the light, then the next picture comes up.
- Inside shot 5, frame 13376: focus pull over 60 f: comes into focus (edge sharpness x1.6).
- Inside shot 5, frame 14206: dip to dark over 15 f: drops to 0% of the light, then the next picture comes up.
- Inside shot 6, frame 15149: focus pull over 50 f: comes into focus (edge sharpness x1.6).
- Inside shot 6, frame 16375: focus pull over 34 f: goes out of focus (edge sharpness x0.6).
- The last shot starts at frame 17018 (567.27 s).
- No fade to black at the end.
- Brightness steps: darker at frame 1526, darker at frame 1534, brighter at frame 1541, brighter at frame 1931, darker at frame 2441, darker at frame 2449, brighter at frame 2456, darker at frame 3041, brighter at frame 3056, darker at frame 4789, darker at frame 7624, darker at frame 8749.
<!-- /measured:facts -->

<!-- measured:aspect plate=0 -->
**Aspect conversions (computed from the measured boxes):** a centre crop of the reference frame, checked against its text boxes and moving elements.

| to | deliver at | a centre crop keeps | measured boxes kept | boxes a crop loses | phone minimum | so |
|---|---|---|---|---|---|---|
| 9:16 | 1080×1920 | middle 31.6% of the width (cut 34.2% each side) | 13 of 107 | "CuriosityStream", "/ Fighter-Interceptors", "McDonnell Douglas", "F-4E Phantom" … | 22 px cap | re-lay out: a crop loses too much |
| 1:1 | 1080×1080 | middle 56.2% of the width (cut 21.9% each side) | 40 of 107 | "/ Fighter-Interceptors", "McDonnell Douglas", "F-4E Phantom", "Mikoyan-Gurevich" … | 22 px cap | re-lay out: a crop loses too much |
<!-- /measured:aspect -->

<!-- measured:hook_sheet plate=3 -->
**Hook sheet (measured):** `sheets/hook.jpg`: the opening at 0.25 s steps, each tile labelled with its time and frame. Read it next to this table.
<!-- /measured:hook_sheet -->

<!-- measured:shots plate=4 -->
### Shots (measured)

7 shots · 6 transitions · 600.00 s = 18000 frames at 30 fps (frames 0–17999) · shot length median 70.97 s (shortest 19.93, longest 175.43). Frames are at 30 fps, first and last inclusive: a shot "33–70 · 38 f" is a Remotion `<Sequence from={33} durationInFrames={38}>`; at another frame rate, use the seconds.

| # | in–out (s) | frames @30 (first–last · count) | dur (s) | transition in | changes inside | scales (inferred) |
|---|---|---|---|---|---|---|
| 1 | 0.00–81.40 | 0–2441 · 2442 f | 81.40 | start | f1526 dip to dark over 13 f | {{scales:1}} |
| 2 | 81.40–101.33 | 2442–3039 · 598 f | 19.93 | fade from black · 6 f | – | {{scales:2}} |
| 3 | 101.33–255.63 | 3040–7668 · 4629 f | 154.30 | fade from black · 5 f | f5736 focus pull over 20 f · f6348 focus pull over 16 f · f6658 focus pull over 62 f · f6938 focus pull over 16 f · f7136 focus pull over 52 f … | {{scales:3}} |
| 4 | 255.63–431.07 | 7669–12931 · 5263 f | 175.43 | cut | f8029 cut · f8743 dip to dark over 13 f · f8875 focus pull over 66 f · f8947 dip to dark over 14 f · f9335 focus pull over 60 f … | {{scales:4}} |
| 5 | 431.07–502.03 | 12932–15060 · 2129 f | 70.97 | cut | f13269 dip to dark over 14 f · f13376 focus pull over 60 f · f14206 dip to dark over 15 f | {{scales:5}} |
| 6 | 502.03–567.27 | 15061–17017 · 1957 f | 65.23 | cut | f15149 focus pull over 50 f · f16375 focus pull over 34 f | {{scales:6}} |
| 7 | 567.27–600.00 | 17018–17999 · 982 f | 32.73 | cut | – | {{scales:7}} |

`scales`: **fixed** = keep this shot's length when the film gets longer or shorter · **scales** = stretch or shrink it with the length · **optional** = drop it for the 15 s cut.

**Measurement notes:** timeline measured over the first 600 s of 791 s (--timeline-minutes) · 8 hidden cuts / dips / reframes inside shots (luma-normalised frame difference): S1 dip_to_dark at 50.867 s (f1526), S3 cut at 253.700 s (f7611), S4 cut at 267.633 s (f8029), S4 dip_to_dark at 291.433 s (f8743), S4 dip_… · text read with tesseract (less accurate than Apple Vision: upright boxes only, misses stylised type) · S1: 47 text items read; the 40 largest are kept · S3: 117 text items read; the 40 largest are kept · S4: 888 text items read; the 40 largest are kept
<!-- /measured:shots -->

<!-- measured:sheets plate=4 -->
**Frame sheets (measured):** `sheets/shots-01.jpg, sheets/shots-02.jpg, sheets/shots-03.jpg` …: one labelled frame per shot, from the middle of the shot (labels `S<n> m:ss.s f<frame>`; `+` = just after a change inside the shot) · `sheets/timeline-01.jpg` … `timeline-04.jpg`: the whole film at 6.25 s steps (labels `S<n> m:ss.s f<frame>`) · `sheets/transitions-NN.jpg` (4 pages): 14 consecutive frames around each cut and change: f1526 dip to dark, f2442 fade from black, f3040 fade from black, f5736 focus pull, f6658 focus pull, f7611 cut, f8029 cut, f8743 dip to dark, f8947 dip to dark, f11524 dip to dark, f13269 dip to dark, f14206 dip to dark, the change frame outlined (labels `S<n> m:ss.sss f<frame>`). Ship them with this blueprint: a builder rebuilding the film should look at the shot and transition sheets before writing any code.
<!-- /measured:sheets -->

<!-- measured:camera plate=5 -->
### Camera and motion (measured)

Per shot, measured on the frames. "Camera move" names the camera's move; the numbers are the image's motion: pan in % of frame width (x) or height (y) per second, +x = content moves right (so a pan left), +y = content moves down; zoom per second > 1 = content grows (push in). "Over the shot" is the total, with px at 1920×1080. Speed is the move through the shot, about one character per 0.5 s (▁ still → █ its peak), then the peak in % of width per second. Cadence: "ones" = a new picture every frame, "twos" = each picture held two frames. Blur is relative to this film (0 = its sharpest shots, 1 = its blurriest); motion = share of the frame changing, 0–1. "?" = confidence under 0.5: a hint, check the sheets. The labels describe how the image moves, not where a 3D camera went: an object flying toward a still camera can read as a push in.

| # | camera move | pan x · y (%/s) | zoom (/s) | over the shot | ease | speed · peak | cadence | blur | motion | conf |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | pan right (shake 6.5%/s) | −2.2 · −0.8 | ×0.995 | x −179.7% (−3450 px) · y −66.9% (−723 px) · ×0.66 scale · roll +23.8° | irregular | ▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁ · 147%/s | ones | 0.54 | 0.11 | 0.95 |
|  | ↳ 0.00–0.53 s: static | +0.0 · +0.0 | ×1.000 | none | hold |  |  |  |  |  |
|  | ↳ 0.53–1.00 s: static | +0.0 · +0.0 | ×1.000 | none | hold |  |  |  |  |  |
|  | ↳ 1.07–2.20 s: complex | −1.0 · +0.8 | ×1.019 | x −1.1% (−22 px) · y +0.9% (+10 px) · ×1.02 scale · roll +0.9° | ease-out |  |  |  |  |  |
|  | ↳ 2.20–2.47 s: pan left | +4.5 · +0.1 | ×1.023 | x +1.2% (+23 px) | irregular |  |  |  |  |  |
|  | ↳ 2.47–3.13 s: complex | −0.1 · −1.5 | ×1.022 | y −1.0% (−11 px) · ×1.01 scale · roll +0.5° | linear |  |  |  |  |  |
|  | ↳ 3.13–4.20 s: complex | +1.3 · +0.2 | ×1.022 | x +1.4% (+26 px) · ×1.02 scale · roll +0.8° | linear |  |  |  |  |  |
| 2 | complex (shake 4.1%/s) | −1.2 · −2.9 | ×1.022 | x −23.1% (−443 px) · y −56.9% (−614 px) · ×1.54 scale · roll −1.3° | ease-in-out | ▁▁▁▁▁▂▁▁▁▁▁▁▁▁▁▁ · 77%/s | ones | 0.23 | 0.17 | 0.79 |
|  | ↳ 81.87–85.33 s: static | +0.0 · +0.0 | ×1.000 | none | hold |  |  |  |  |  |
|  | ↳ 85.33–86.13 s: complex | −2.8 · +2.9 | ×0.933 | x −2.2% (−43 px) · y +2.3% (+25 px) · ×0.95 scale | ease-in-out |  |  |  |  |  |
|  | ↳ 86.13–86.87 s: complex | +0.7 · −2.6 | ×1.033 | x +0.5% (+10 px) · y −1.9% (−20 px) · ×1.02 scale · roll −1.4° | linear |  |  |  |  |  |
|  | ↳ 86.87–88.27 s: static | +0.0 · +0.0 | ×1.000 | none | hold |  |  |  |  |  |
|  | ↳ 88.27–88.73 s: pan right | −41.2 · −0.7 | ×0.998 | x −19.2% (−369 px) | irregular |  |  |  |  |  |
|  | ↳ 88.73–94.33 s: tilt down | +0.0 · −8.8 | ×1.026 | y −49.1% (−530 px) · ×1.16 scale | linear |  |  |  |  |  |
| 3 | handheld (shake 2.4%/s) | −0.3 · −0.4 | ×1.002 | x −48.2% (−925 px) · y −61.6% (−665 px) · ×1.33 scale · roll +2.9° | irregular | ▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁ · 218%/s | ones | 0.52 | 0.11 | 0.98 |
| 4 | complex (shake 6.2%/s) | −2.2 · +0.4 | ×0.973 | x −385.7% (−7405 px) · y +70.1% (+757 px) · ×0.01 scale · roll +47.2° | irregular | ▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁ · 275%/s | ones | 0.56 | 0.19 | 0.77 |
|  | ↳ 255.63–256.17 s: complex | −12.6 · +8.3 | ×0.784 | x −6.7% (−129 px) · y +4.5% (+48 px) · ×0.88 scale · roll −0.7° | linear |  |  |  |  |  |
|  | ↳ 256.17–256.43 s: complex | −11.8 · +7.7 | ×0.798 | x −3.2% (−61 px) · y +2.0% (+22 px) · ×0.94 scale · roll +0.6° | linear |  |  |  |  |  |
|  | ↳ 256.43–267.30 s: pull out | −0.1 · +0.8 | ×0.870 | x −0.7% (−13 px) · y +8.3% (+90 px) · ×0.22 scale · roll −2.4° | irregular |  |  |  |  |  |
|  | ↳ 267.97–269.23 s: complex | +2.0 · +0.5 | ×0.971 | x +2.5% (+48 px) · y +0.6% (+6 px) · ×0.96 scale | linear |  |  |  |  |  |
|  | ↳ 269.23–270.37 s: pull out | +0.7 · −0.1 | ×0.940 | x +0.8% (+16 px) · ×0.93 scale | ease-in |  |  |  |  |  |
|  | ↳ 270.37–279.17 s: pan right | −4.2 · −0.4 | ×1.011 | x −36.8% (−706 px) · y −3.6% (−39 px) · ×1.10 scale | linear |  |  |  |  |  |
| 5 | handheld (shake 5.7%/s) | −0.8 · +0.0 | ×1.017 | x −53.6% (−1028 px) · y +2.2% (+23 px) · ×3.30 scale · roll −7.4° | irregular | ▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁ · 152%/s | ~26 fps | 0.64 | 0.11 | 0.92 |
| 6 | complex (shake 5.0%/s) | −0.8 · −1.8 | ×0.996 | x −49.9% (−957 px) · y −119.3% (−1288 px) · ×0.77 scale · roll +11.0° | irregular | ▁▁▁▁▂▁▁▁▁▁▁▁▃▁▁▁ · 89%/s | ~26 fps | 0.51 | 0.17 | 0.60 |
|  | ↳ 502.03–502.57 s: static | +0.0 · +0.0 | ×1.000 | none | hold |  |  |  |  |  |
|  | ↳ 502.57–506.43 s: pull out | +0.3 · +2.3 | ×0.813 | x +1.2% (+23 px) · y +8.9% (+96 px) · ×0.45 scale | irregular |  |  |  |  |  |
|  | ↳ 506.43–509.23 s: static | +0.0 · +0.0 | ×1.000 | none | hold |  |  |  |  |  |
|  | ↳ 509.23–510.17 s: complex | +2.7 · +4.9 | ×0.999 | x +2.5% (+48 px) · y +4.6% (+49 px) · roll +0.6° | ease-out |  |  |  |  |  |
|  | ↳ 510.17–513.17 s: pan left | +3.7 · +1.0 | ×1.012 | x +11.2% (+214 px) · y +3.1% (+34 px) · ×1.04 scale · roll +0.5° | irregular |  |  |  |  |  |
|  | ↳ 513.17–517.17 s: pan right | −9.3 · +0.5 | ×0.963 | x −37.4% (−718 px) · y +2.0% (+22 px) · ×0.86 scale · roll +0.8° | irregular |  |  |  |  |  |
| 7 | push in (shake 5.0%/s) | −0.9 · +2.0 | ×1.067 | x −31.0% (−596 px) · y +64.3% (+695 px) · ×8.28 scale · roll −8.6° | irregular | ▁▁▁▁▁▁▁▁▁▁▁▁▁▁▄▁ · 173%/s | ones | 0.44 | 0.50 | 0.90 |
|  | ↳ 567.27–569.00 s: pan right | −9.1 · −0.5 | ×1.074 | x −15.7% (−302 px) · y −0.9% (−10 px) · ×1.13 scale · roll −1.5° | ease-in |  |  |  |  |  |
|  | ↳ 569.00–569.33 s: complex | −21.4 · −7.0 | ×1.708 | x −7.1% (−137 px) · y −2.3% (−25 px) · ×1.20 scale · roll −1.5° | linear |  |  |  |  |  |
|  | ↳ 569.33–571.73 s: complex | −9.6 · −0.9 | ×1.120 | x −23.1% (−444 px) · y −2.2% (−24 px) · ×1.31 scale · roll −1.4° | irregular |  |  |  |  |  |
|  | ↳ 571.73–572.40 s: complex | −13.7 · −2.0 | ×1.344 | x −9.1% (−175 px) · y −1.3% (−14 px) · ×1.22 scale | linear |  |  |  |  |  |
|  | ↳ 572.40–573.27 s: complex | −10.7 · −1.5 | ×1.119 | x −9.2% (−178 px) · y −1.3% (−14 px) · ×1.10 scale · roll +1.4° | irregular |  |  |  |  |  |
|  | ↳ 573.27–573.67 s: complex | −4.8 · −3.9 | ×1.138 | x −1.9% (−37 px) · y −1.6% (−17 px) · ×1.05 scale · roll −0.9° | ease-in-out |  |  |  |  |  |

**Focus (measured):** shot 1 0.00–50.87 s: sharp inside 0 · 0 · 100 · 100, no defocus (deep focus) · shot 1 51.30–81.40 s: sharp inside 0 · 0 · 100 · 100, no defocus (deep focus) · shot 2: sharp inside 0 · 0 · 100 · 100, no defocus (deep focus) · shot 3 101.33–253.70 s: sharp inside 0 · 0 · 100 · 100, no defocus (deep focus) · shot 3 253.70–255.63 s: sharp inside 0 · 14 · 100 · 86, no defocus (deep focus) · shot 4 255.63–267.63 s: sharp inside 0 · 0 · 100 · 100, no defocus (deep focus) · shot 4 267.63–291.43 s: sharp inside 0 · 0 · 100 · 100, no defocus (deep focus) · shot 4 291.87–298.23 s: sharp inside 17 · 0 · 67 · 100, no defocus (deep focus) · shot 4 298.70–384.13 s: sharp inside 0 · 0 · 100 · 100, no defocus (deep focus) · shot 4 384.13–384.63 s: sharp inside 17 · 0 · 67 · 100, no defocus (deep focus) · shot 4 384.63–431.07 s: sharp inside 0 · 0 · 100 · 100, no defocus (deep focus) · shot 5 431.07–442.30 s: sharp inside 0 · 0 · 83 · 100, no defocus (deep focus). Box = x · y · w · h % of the frame. In 2D, blur the layers outside the box by that many px; in 3D, set the focus distance on the box and open the aperture until the background blur matches.

**Biggest moves:** shot 7: push in ×8.28 over 32.73 s, irregular · shot 4: complex over 175.43 s, irregular · shot 1: pan right, content −179.9% of width over 81.40 s, irregular.
**Locked-off shots:** 0 of 7.
**Animation cadence:** a new picture every frame (on ones): 27.9 unique frames per second of 30 while things move (held-frame share 0.07, 7824 moving frames). Match it, or the motion will feel smoother or choppier than the reference.
<!-- /measured:camera -->

<!-- measured:transitions plate=5 -->
### Transitions (measured)

6 transitions: 4 cuts · 2 fades from black (5–6 f). Frames are at 30 fps; a transition of n frames lasts n ÷ 30 s. Hard cuts are reliable; the blur types (whip versus zoom) are the weakest labels, so read their confidence and check the sheets.

| into # | at (s) | frame @30 | type | length | conf |
|---|---|---|---|---|---|
| 2 | 81.40 | 2442 | fade from black | 6 f · 0.20 s | 0.56 |
| 3 | 101.33 | 3040 | fade from black | 5 f · 0.17 s | 0.77 |
| 4 | 255.63 | 7669 | cut | 0 f | 1.00 |
| 5 | 431.07 | 12932 | cut | 0 f | 1.00 |
| 6 | 502.03 | 15061 | cut | 0 f | 1.00 |
| 7 | 567.27 | 17018 | cut | 0 f | 1.00 |

**Changes inside shots** (the picture changes without a cut: a reframe, a hand-off behind black, a mask):

| shot | at (s) | frame @30 | change |
|---|---|---|---|
| 1 | 50.87 | 1526 | dip to dark over 13 f: drops to 0% of the light, then the next picture comes up |
| 3 | 191.20 | 5736 | focus pull over 20 f: goes out of focus (edge sharpness x0.4) |
| 3 | 211.60 | 6348 | focus pull over 16 f: goes out of focus (edge sharpness x0.5) |
| 3 | 221.93 | 6658 | focus pull over 62 f: comes into focus (edge sharpness x3.0) |
| 3 | 231.27 | 6938 | focus pull over 16 f: goes out of focus (edge sharpness x0.6) |
| 3 | 237.87 | 7136 | focus pull over 52 f: comes into focus (edge sharpness x2.2) |
| 3 | 247.80 | 7434 | focus pull over 18 f: goes out of focus (edge sharpness x0.4) |
| 3 | 253.70 | 7611 | cut: hard cut that v1 did not split on |
| 4 | 267.63 | 8029 | cut: hard cut that v1 did not split on |
| 4 | 291.43 | 8743 | dip to dark over 13 f: drops to 3% of the light, then the next picture comes up |
| 4 | 295.83 | 8875 | focus pull over 66 f: comes into focus (edge sharpness x1.9) |
| 4 | 298.23 | 8947 | dip to dark over 14 f: drops to 3% of the light, then the next picture comes up |
| 4 | 311.17 | 9335 | focus pull over 60 f: comes into focus (edge sharpness x1.7) |
| 4 | 313.23 | 9397 | focus pull over 32 f: goes out of focus (edge sharpness x0.6) |
| 4 | 384.13 | 11524 | dip to dark over 15 f: drops to 0% of the light, then the next picture comes up |
| 5 | 442.30 | 13269 | dip to dark over 14 f: drops to 0% of the light, then the next picture comes up |
| 5 | 445.87 | 13376 | focus pull over 60 f: comes into focus (edge sharpness x1.6) |
| 5 | 473.53 | 14206 | dip to dark over 15 f: drops to 0% of the light, then the next picture comes up |
| 6 | 504.97 | 15149 | focus pull over 50 f: comes into focus (edge sharpness x1.6) |
| 6 | 545.83 | 16375 | focus pull over 34 f: goes out of focus (edge sharpness x0.6) |
<!-- /measured:transitions -->

<!-- measured:type plate=6 -->
### Type (measured)

Sizes are **cap height** (the height of a capital letter) in px at the 1080p deliverable, 1920×1080. Font size ≈ cap ÷ 0.71 for a typical sans (Inter 0.73, Geist 0.71, SF Pro 0.70, Instrument Sans 0.72): check your own font's cap-height ratio. Cap heights are estimated from text-recognition boxes (median error about 11% on real text; text under about 13 px at 1080p and non-Latin scripts are not read). Box = x · y · w · h as % of the frame, from the top-left.

| text | shot | on screen (s) | cap px | ≈ font px | cap % of height | box x·y·w·h % | position |
|---|---|---|---|---|---|---|---|
| "/ Fighter-Interceptors" | 1 | 21.0–27.0 | 65 | 92 | 6.0 | 1 · 3 · 40 · 14 | left, top (inside 5% of the edge) |
| "FOXBAT ig" | 1 | 46.0–48.0 | 276 | 389 | 25.6 | 5 · 33 · 88 · 36 | centre, middle |
| "Strategic Bomber Development" | 1 | 69.0–75.5 | 54 | 76 | 5.0 | 17 · 8 · 40 · 8 | centre, top |
| "1946 → 1956 (counting)" | 2 | 89.0–101.0 | 41 | 58 | 3.8 | 28 · 13 · 5 · 3 | left, top |
| "‘Mikoyan-Gurevich MiG-25" | 3 | 171.5–231.0 | 39 | 55 | 3.6 | 0 · 0 · 31 · 9 | left, top (inside 5% of the edge) |
| "In 2nd Place?" | 4 | 369.5–383.5 | 94 | 132 | 8.7 | 7 · 51 · 35 · 10 | left, middle |
| "est plane" | 4 | 370.0–375.0 | 74 | 104 | 6.9 | 60 · 53 · 20 · 10 | right, middle |
| "Russia has best" | 4 | 371.0–379.5 | 71 | 100 | 6.6 | 25 · 31 · 33 · 14 | centre, upper |
| "U.S. Aircraft" | 4 | 377.0–383.5 | 93 | 131 | 8.6 | 6 · 5 · 30 · 10 | left, top |
| "Viets claim" | 4 | 377.0–383.5 | 64 | 90 | 5.9 | 29 · 58 · 22 · 12 | centre, lower third |
| "Ottest fj" | 4 | 378.5–383.5 | 70 | 99 | 6.5 | 24 · 65 · 17 · 10 | left, lower third |
| "as thought" | 7 | 581.0–585.0 | 99 | 139 | 9.2 | 0 · 12 · 22 · 14 | left, top (inside 5% of the edge) |
| "useless P" | 7 | 581.0–584.5 | 83 | 117 | 7.7 | 60 · 57 · 22 · 9 | right, lower third |
| "«The MIG-25" | 7 | 582.0–589.5 | 98 | 138 | 9.1 | 0 · 25 · 29 · 11 | left, upper (inside 5% of the edge) |
| "Russ MIG behind U.S. technology" | 7 | 584.0–595.5 | 76 | 107 | 7.0 | 10 · 64 · 81 · 11 | centre, lower third |
| "d useless" | 7 | 586.0–590.5 | 87 | 123 | 8.1 | 50 · 31 · 23 · 9 | centre, upper |
| "defector’s MIG" | 7 | 588.5–596.0 | 135 | 190 | 12.5 | 41 · 55 · 43 · 14 | centre, lower third |
| "no match for U.S. jets" | 7 | 590.5–596.0 | 120 | 169 | 11.1 | 19 · 71 · 66 · 16 | centre, lower third |

Plus 89 smaller or briefer text items, cap 14–105 px, mostly labels inside interfaces: all in the timeline JSON.

**Type scale (cap px):** 276 · 120–135 · 64–99 · 54 · 39–41 (5 levels) among the text above.

Left out: 15 reads that are not clean words or were seen in a single frame ("lopment", "Boeing B-52", "Boeing"…): blurred, moving or partly hidden text the recognizer misread. They stay in the timeline JSON, not in the type scale.

**Phone minimum: cap height ≥ 2% of frame width = 38 px at 1920×1080.** Why: in a phone feed the film fills the screen width, about 390 pt, and 2% of that is 7.8 pt, the cap height of 11 pt text, Apple's smallest recommended text size. Words the viewer must read go at or above it; smaller text can only be decoration. **Below it in the reference:** 62 of the smaller items. Size these up in your version, or treat them as decoration.
<!-- /measured:type -->

<!-- measured:palette plate=6 -->
### Palette by shot (measured)

Colours measured on the frames, with their share of the frame; luma 0 = black, 1 = white. These are the reference's brand colours: map them onto {{BRAND_BG}} and {{BRAND_ACCENTS}} by role (background, surface, accent), don't reuse them as the format. Neighbouring shots with the same palette share a row.

| # | luma mean · p95 | colours (share of frame) | highlights (bright pixels) |
|---|---|---|---|
| 1 | 0.65 · 0.88 | `#CDD9DE` 56% · `#9F9B95` 19% · `#050505` 11% · `#373D47` 8% · `#9C6136` 5% | `#F1F5F7` ≈6710 K 53% · `#E8E2DA` ≈5970 K 46% |
| 2 | 0.52 · 0.87 | `#C6DAE3` 42% · `#050404` 23% · `#A46136` 16% · `#9F9B96` 13% · `#62402F` 7% | `#EDF3F5` ≈6790 K 67% · `#F9EBE4` ≈5780 K 29% |
| 3–4 | 0.59 · 0.88 | `#DFDBE0` 35% · `#8698A4` 25% · `#292B29` 23% · `#E0BE7A` 12% · `#895E40` 5% | `#F9F9F8` ≈6450 K 53% · `#D9E4EA` ≈7230 K 36% · `#859092` ≈7270 K 11% |
| 5–6 | 0.41 · 0.77 | `#0B090A` 30% · `#D9E9F1` 25% · `#6B7270` 21% · `#BBAEA3` 17% · `#9E534C` 6% | `#E9F0F3` ≈6890 K 67% · `#575151` ≈5890 K 17% · `#C0BFBD` ≈6360 K 16% |
| 7 | 0.58 · 0.89 | `#DADEDF` 40% · `#B5B1AC` 27% · `#0B0B0A` 16% · `#77726D` 12% · `#A4683B` 5% | `#F5F6F6` ≈6520 K 63% · `#D2DDDC` ≈6890 K 33% |

**Whole film (time-weighted):** `#C9D8DE` 36% · `#8698A4` 17% · `#060607` 14% · `#292B29` 7% · `#A3614D` 6% · `#E0BE7A` 4%.
<!-- /measured:palette -->

<!-- measured:brightness plate=6 -->
### Brightness curve (measured)

Mean luma per 5 s, one character each, grouped in tens; p95 = the bright highlights. Scale: ▁ = 0 (black) → █ = 1.0 (white); luma runs 0–1.

```text
      0s         50s        100s       150s       200s       250s       300s       350s       400s       450s       500s       550s
mean  ▇▇▇▆▇▇▆▅▅▆ ▃▃▃▇▆▆▃▄▆▆ ▄▃▃▅▆▅▅▇▇▇ ▇▇▄▄▆▇▇▇▅▅ ▆▇▅▄▅▇▅▅▇▅ ▅▄▄▅▄▄▃▄▃▃ ▃▃▃▄▄▆▇▇▇▆ ▆▂▅▇▆▆▅▃▆▆ ▇▆▅▆▇▇▄▃▃▂ ▃▃▄▆▅▂▅▆▆▇ ▄▂▃▂▃▃▂▂▂▂ ▄▆▇▄▃▃▆▇▆▆
p95   ███▇██▇▇█▇ ▆█▇███▆▇██ ▇▇▇███████ ██▆▆████▇▇ ██▇▇█████▇ ▆██▆▇▇▅▆▆▅ ▆▆▆█▇█████ █▅▇███▇▇██ ██▇▇▇█▆▅▆▅ ▇▇▇█▆▃████ ▆▄▆▅▆▆▆▄▆▄ ▇██▆▇▇████
```

**Curve facts:** average 0.55 · darkest 0.00 at 355.0 s · brightest 0.93 at 253.8 s · sudden changes at 31.00 s (darker by 0.20), 51.00 s (darker by 0.49), 64.50 s (brighter by 0.25), 81.50 s (darker by 0.63), 101.50 s (darker by 0.73), 116.00 s (brighter by 0.21), 159.75 s (darker by 0.28), 253.50 s (brighter by 0.22).
<!-- /measured:brightness -->

<!-- measured:speech plate=7 -->
### Speech timing (measured)

Each spoken phrase (split at pauses of 0.25 s or more and at punctuation) with its times and frames at 30 fps, from the transcript's word timings. Captions and cuts in a narration-led film land on these; the words are truncated here (the full transcript is in data/transcript.txt, for reference only).

| # | time (s) | frames @30 | shot | words | words/s | starts with |
|---|---|---|---|---|---|---|
| 1 | 2.74–6.10 | 82–183 | 1 | 7 | 2.1 | "This video was made possible by CuriositySt…" |
| 2 | 6.46–10.04 | 194–301 | 1 | 12 | 3.4 | "watch thousands of high -quality documentar…" |
| 3 | 10.04–12.64 | 301–379 | 1 | 8 | 3.1 | "service Nebula using the link in the…" |
| 4 | 14.00–15.44 | 420–463 | 1 | 3 | 2.1 | "In November 1971," |
| 5 | 16.00–19.98 | 480–599 | 1 | 10 | 2.5 | "two Israeli fighter jets raced to intercept…" |
| 6 | 20.60–23.90 | 618–717 | 1 | 12 | 3.6 | "The F -4 Phantoms are among the…" |
| 7 | 23.90–24.30 | 717–729 | 1 | 1 | 2.5 | "world," |
| 8 | 24.72–28.86 | 742–866 | 1 | 11 | 2.7 | "but they're not fast enough because they're…" |
| 9 | 29.56–33.10 | 887–993 | 1 | 12 | 3.4 | "A plane that can fly so fast…" |
| 10 | 33.10–35.10 | 993–1053 | 1 | 6 | 3.0 | "any fighter or air defense system." |
| 11 | 35.84–36.94 | 1075–1108 | 1 | 4 | 3.6 | "For nearly a decade," |
| 12 | 37.30–41.88 | 1119–1256 | 1 | 12 | 2.6 | "the Soviet Union's MiG -25 will remain…" |
| 13 | 41.88–44.64 | 1256–1339 | 1 | 5 | 1.8 | "Western intelligence scrambling for answers." |
| 14 | 51.44–54.08 | 1543–1622 | 1 | 8 | 3.0 | "In the opening years of the Cold…" |
| 15 | 54.40–55.86 | 1632–1676 | 1 | 6 | 4.1 | "a new kind of weapon emerged," |
| 16 | 56.40–57.88 | 1692–1736 | 1 | 3 | 2.0 | "the Intercontinental Bomber," |
| 17 | 58.32–61.68 | 1750–1850 | 1 | 12 | 3.6 | "an aircraft with enough range to reach…" |
| 18 | 61.68–63.90 | 1850–1917 | 1 | 6 | 2.7 | "world to deliver a nuclear strike." |
| 19 | 64.66–68.26 | 1940–2048 | 1 | 8 | 2.2 | "America's first Intercontinental Bomber not…" |
| 20 | 68.62–71.56 | 2059–2147 | 1 | 10 | 3.4 | "it flew higher and faster than any…" |
| 21 | 71.92–74.20 | 2158–2226 | 1 | 6 | 2.6 | "making it extremely difficult to intercept." |
| 22 | 75.00–78.82 | 2250–2365 | 1 | 12 | 3.1 | "And it started a decades -long trend…" |
| 23 | 78.82–80.58 | 2365–2417 | 1 | 5 | 2.8 | "flew ever higher and faster." |
| 24 | 81.68–86.96 | 2450–2609 | 2 | 12 | 2.3 | "The Soviet Union responded by building incr…" |
| 25 | 86.96–87.64 | 2609–2629 | 2 | 3 | 4.4 | "and stop them." |
| 26 | 88.32–89.92 | 2650–2698 | 2 | 5 | 3.1 | "But by the late 1950s," |
| 27 | 89.98–93.96 | 2699–2819 | 2 | 12 | 3.0 | "Soviet intelligence had learned that the Am…" |
| 28 | 93.96–96.86 | 2819–2906 | 2 | 11 | 3.8 | "-of -the -art bomber that would fly…" |
| 29 | 97.40–101.02 | 2922–3031 | 2 | 10 | 2.8 | "it would render the entire Soviet air…" |
| 30 | 101.98–105.50 | 3059–3165 | 3 | 12 | 3.4 | "The XP -70 was so cutting edge…" |
| 31 | 105.50–107.78 | 3165–3233 | 3 | 8 | 3.5 | "earlier it would have been impossible to…" |
| 32 | 108.10–110.92 | 3243–3328 | 3 | 12 | 4.3 | "but the Americans were aiming to have…" |
| 33 | 110.92–112.04 | 3328–3361 | 3 | 4 | 3.6 | "a few short years." |
| 34 | 112.62–113.60 | 3379–3408 | 3 | 3 | 3.1 | "For Soviet leadership," |
| 35 | 113.86–115.30 | 3416–3459 | 3 | 6 | 4.2 | "a sense of panic set in." |
| 36 | 116.06–117.94 | 3482–3538 | 3 | 7 | 3.7 | "As the largest country in the world," |
| 37 | 118.18–122.10 | 3545–3663 | 3 | 11 | 2.8 | "there were over 22 million square kilometers…" |
| 38 | 122.40–123.48 | 3672–3704 | 3 | 5 | 4.6 | "and at any Any moment," |
| 39 | 123.84–127.58 | 3715–3827 | 3 | 12 | 3.2 | "American bombers could emerge from the North…" |
| 40 | 127.58–130.28 | 3827–3908 | 3 | 8 | 3.0 | "East or NATO -allied countries in the…" |
| 41 | 130.78–135.12 | 3923–4054 | 3 | 12 | 2.8 | "And only a handful of supersonic bombers…" |
| 42 | 135.12–135.76 | 4054–4073 | 3 | 2 | 3.1 | "air defenses." |
| 43 | 136.56–139.96 | 4097–4199 | 3 | 12 | 3.5 | "The Soviet Union would have just a…" |
| 44 | 139.96–144.14 | 4199–4324 | 3 | 12 | 2.9 | "and build a new interceptor to match…" |
| 45 | 144.14–145.16 | 4324–4355 | 3 | 3 | 2.9 | "upcoming B -70." |
| 46 | 145.74–149.10 | 4372–4473 | 3 | 12 | 3.6 | "It would have to be as fast…" |
| 47 | 149.10–151.24 | 4473–4537 | 3 | 6 | 2.8 | "it and developed in record time." |
| 48 | 151.24–154.92 | 4537–4648 | 3 | 8 | 2.2 | "But to effectively guard the country's enor…" |
| 49 | 155.28–158.58 | 4658–4757 | 3 | 12 | 3.6 | "they'd also need to mass -produce the…" |
| 50 | 162.64–165.94 | 4879–4978 | 3 | 8 | 2.4 | "The MiG -25 was the Soviet Union's…" |
| 51 | 166.44–170.04 | 4993–5101 | 3 | 10 | 2.8 | "an interceptor that would overcome the odds…" |
| 52 | 170.82–172.22 | 5125–5167 | 3 | 5 | 3.6 | "To catch the XP -70," |
| 53 | 172.40–176.06 | 5172–5282 | 3 | 11 | 3.0 | "engineers would need to equip the MiG…" |
| 54 | 176.50–178.60 | 5295–5358 | 3 | 9 | 4.3 | "But there wouldn't be time to develop…" |
| 55 | 178.60–179.22 | 5358–5377 | 3 | 1 | 1.6 | "Instead," |
| 56 | 179.50–183.28 | 5385–5498 | 3 | 12 | 3.2 | "they'd make do with a turbojet originally…" |
| 57 | 183.28–184.64 | 5498–5539 | 3 | 3 | 2.2 | "and reconnaissance drones." |
| 58 | 185.36–188.20 | 5561–5646 | 3 | 10 | 3.5 | "They were the largest engines ever put…" |
| 59 | 188.58–190.48 | 5657–5714 | 3 | 5 | 2.6 | "but they were essentially disposable." |
| 60 | 191.06–193.84 | 5732–5815 | 3 | 12 | 4.3 | "It meant that initial versions of the…" |
| 61 | 193.84–195.84 | 5815–5875 | 3 | 5 | 2.5 | "service life of just 150" |
| 62 | 196.28–196.56 | 5888–5897 | 3 | 1 | 3.6 | "hours." |
| 63 | 197.42–198.62 | 5923–5959 | 3 | 3 | 2.5 | "At intercept speeds," |
| 64 | 198.88–202.00 | 5966–6060 | 3 | 10 | 3.2 | "the MiG -25 would have to withstand…" |
| 65 | 202.20–204.90 | 6066–6147 | 3 | 6 | 2.2 | "with parts reaching 300 degrees Celsius," |
| 66 | 205.68–210.16 | 6170–6305 | 3 | 12 | 2.7 | "but lightweight heat -resistant titanium wa…" |
| 67 | 210.16–210.86 | 6305–6326 | 3 | 3 | 4.3 | "a mass scale." |
| 68 | 211.50–215.48 | 6345–6464 | 3 | 12 | 3.0 | "So engineers built the jet largely out…" |
| 69 | 215.98–219.64 | 6479–6589 | 3 | 12 | 3.3 | "a material that could be quickly welded…" |
| 70 | 219.64–222.18 | 6589–6665 | 3 | 8 | 3.1 | "even the most remote and ill -equipped…" |
| 71 | 222.70–226.24 | 6681–6787 | 3 | 12 | 3.4 | "But it meant that the more than…" |
| 72 | 226.24–227.58 | 6787–6827 | 3 | 3 | 2.2 | "never be maneuverable," |
| 73 | 228.04–230.72 | 6841–6922 | 3 | 7 | 2.6 | "a characteristic considered irrelevant for…" |
| 74 | 230.72–232.78 | 6922–6983 | 3 | 4 | 1.9 | "To spot enemy bombers," |
| 75 | 233.14–238.18 | 6994–7145 | 3 | 12 | 2.4 | "the MiG -25 was equipped with a…" |
| 76 | 238.18–242.54 | 7145–7276 | 3 | 12 | 2.8 | "to detect high -flying aircraft up to…" |
| 77 | 242.54–244.26 | 7276–7328 | 3 | 5 | 2.9 | "right through their jamming devices." |
| 78 | 245.08–247.28 | 7352–7418 | 3 | 9 | 4.1 | "And it would need only one kind…" |
| 79 | 247.66–251.06 | 7430–7532 | 3 | 10 | 2.9 | "four of the largest air -to -air…" |
| 80 | 251.76–252.98 | 7553–7589 | 3 | 4 | 3.3 | "Along with the interceptor," |

… 177 more phrases in data/transcript.json.
<!-- /measured:speech -->

<!-- measured:sound plate=8 -->
### Sound grid (measured)

**Speech:** words cover 100% of the film (2003 words in the transcript): narration-led: the words carry it, cut on phrases and keep effects off the stressed words.

**Tempo:** no steady pulse. The best guess, 99.38 BPM, has confidence 0.00, too low to build on: time the edit to the cue sheet below, not to a BPM.

**Key:** unclear: C# minor or Bb minor (confidence 0.00); pick your own.

**Sections** (by energy of the whole mix, voice included):

| section | time (s) | shots | level (RMS dBFS, not LUFS) |
|---|---|---|---|
| steady | 0.0–50.0 | 1 | −16 dB |
| steady | 50.0–104.5 | 1–3 | −16 dB |
| steady | 104.5–157.5 | 3 | −16 dB |
| steady | 157.5–215.0 | 3 | −16 dB |
| steady | 215.0–295.0 | 3–4 | −16 dB |
| steady | 295.0–355.5 | 4 | −16 dB |
| steady | 355.5–430.0 | 4 | −16 dB |
| break | 430.0–434.5 | 4–5 | −23 dB |
| drop | 434.5–460.5 | 5 | −16 dB |
| steady | 460.5–517.5 | 5–6 | −16 dB |
| steady | 517.5–573.5 | 6–7 | −16 dB |
| steady | 573.5–600.0 | 7 | −16 dB |

**Energy map** (RMS per 5 s, ▁ = −24 dB → █ = −14 dB):

```text
▆██▇▅▆▇▇▅▇ █▆▅▆▅▆▅▆▇▆ ▅▆▆▆▇▆▇▆▆▆ ▇▅█▆▆▆▆▆▆▅ ▆▆▅▇▇▆▅▆▅▇ ▅▆▄▅▆▅▄▆▄▇ ▇▆▇▇▆▆▇▅▆▇ ▅▇▇▆▇▆▆▆▆▆ ▆▇▆▆▆▆▁▇▇▆ ▅▆▄▆▅▅▅▅▅▆ ▅▆▆▆▆▅▆▅▆▆ ▆▅▆▅▆▆▅▇▆▆
```

**Cue sheet** (600 cues: 2 at a cut, 0 on a beat; the 24 strongest shown). "On screen" names the picture event the cue hits within ±3 frames (a cut, a jump, a move starting, a line of text appearing, a brightness step), or says there is none:

| t (s) | frame @30 | shot | kind | strength | on screen (±3 f) | on beat |
|---|---|---|---|---|---|---|
| 24.57 | 737 | 1 | tonal | 1.00 | no visible event |  |
| 52.50 | 1575 | 1 | unknown · voice? | 1.00 | no visible event |  |
| 53.45 | 1604 | 1 | unknown · voice? | 1.00 | no visible event |  |
| 58.45 | 1753 | 1 | hit · voice? | 1.00 | no visible event |  |
| 62.14 | 1864 | 1 | tonal · voice? | 1.00 | camera complex starts (shot 1) |  |
| 65.41 | 1962 | 1 | hit · voice? | 1.00 | no visible event |  |
| 67.25 | 2017 | 1 | hit · voice? | 1.00 | "1946" appears |  |
| 75.16 | 2255 | 1 | hit · voice? | 1.00 | "_ Boeing B-47" appears |  |
| 81.85 | 2456 | 2 | hit · voice? | 1.00 | picture gets brighter |  |
| 88.65 | 2660 | 2 | hit · voice? | 1.00 | camera tilt down starts (shot 2) |  |
| 95.02 | 2850 | 2 | hit · voice? | 1.00 | no visible event |  |
| 107.90 | 3237 | 3 | tonal | 1.00 | no visible event |  |
| 113.92 | 3418 | 3 | hit · voice? | 1.00 | no visible event |  |
| 119.23 | 3577 | 3 | hit · voice? | 1.00 | no visible event |  |
| 119.42 | 3583 | 3 | hit · voice? | 1.00 | no visible event |  |
| 134.51 | 4035 | 3 | hit · voice? | 1.00 | no visible event |  |
| 135.40 | 4062 | 3 | unknown · voice? | 1.00 | no visible event |  |
| 139.71 | 4191 | 3 | hit · voice? | 1.00 | no visible event |  |
| 146.61 | 4398 | 3 | tonal · voice? | 1.00 | "Mikoyan-Gurevich Ye-155P" appears |  |
| 149.56 | 4487 | 3 | hit · voice? | 1.00 | no visible event |  |
| 152.00 | 4560 | 3 | hit · voice? | 1.00 | no visible event |  |
| 152.11 | 4563 | 3 | hit · voice? | 1.00 | no visible event |  |
| 166.51 | 4995 | 3 | hit · voice? | 1.00 | no visible event |  |
| 169.32 | 5080 | 3 | hit · voice? | 1.00 | no visible event |  |

"voice?" = the cue sits on a spoken word (22 of 24): that is the narration, not an effect to copy.

**Loudness of the reference (measured):** −16.3 LUFS integrated, true peak 0.3 dBTP, range 2.7 LU. That is how this film was mastered, not a target (its peak is above −1 dBTP: don't copy that).

**Loudness targets for your version** (common practice per platform; the brief overrides them):

| where it plays | integrated | true peak max | note |
|---|---|---|---|
| **YouTube** (this reference) | −14 LUFS | −1 dBTP | louder masters are turned down; quieter ones are not turned up |
| X, LinkedIn | −14 LUFS | −1 dBTP | no published normalisation: the file plays as mastered |
| TikTok, Reels, Shorts | −14 to −10 LUFS | −1 dBTP | played on phone speakers; short-form is often mastered hotter |
| Website or app (autoplay) | −16 LUFS | −1 dBTP | often starts muted; keep the unmuted level comfortable |
| Broadcast (EBU R128) | −23 LUFS | −1 dBTP | only when the brief asks for it |
<!-- /measured:sound -->

<!-- measured:choreography plate=5 -->
### Intra-shot animation bursts & 24 fps motion strips (measured)

10 animation bursts detected inside shots (excluding hard cuts), rendered as 24 fps strips in `sheets/motion-*.jpg`.

| Burst | Shot | Time (s) | Frames | Span | Type | Curve | Active box x·y·w·h (%) | Strip |
|---|---|---|---|---:|---|---|---|---|
| M01 | S1 | 20.20–20.73 | f606–f622 | 17 f | `ui_card_or_layout_shift` | `ease_in` | 0·0·99·100 | `sheets/motion-01.jpg` |
| M02 | S2 | 88.33–88.93 | f2650–f2668 | 19 f | `ui_card_or_layout_shift` | `ease_in` | 0·0·99·100 | `sheets/motion-02.jpg` |
| M03 | S3 | 115.40–116.00 | f3462–f3480 | 19 f | `ui_card_or_layout_shift` | `ease_in` | 0·0·98·100 | `sheets/motion-03.jpg` |
| M04 | S6 | 517.57–521.23 | f15527–f15637 | 111 f | `ui_card_or_layout_shift` | `ease_in` | 15·4·69·95 | `sheets/motion-04.jpg` |
| M05 | S7 | 569.13–569.67 | f17074–f17090 | 17 f | `ui_card_or_layout_shift` | `sustained` | 12·0·70·99 | `sheets/motion-05.jpg` |
| M06 | S7 | 570.80–571.33 | f17124–f17140 | 17 f | `ui_card_or_layout_shift` | `sustained` | 8·0·73·100 | `sheets/motion-06.jpg` |
| M07 | S7 | 573.67–573.80 | f17210–f17214 | 5 f | `ui_card_or_layout_shift` | `snap` | 13·1·68·98 | `sheets/motion-07.jpg` |
| M08 | S7 | 574.93–575.27 | f17248–f17258 | 11 f | `ui_card_or_layout_shift` | `spring_overshoot` | 14·2·67·96 | `sheets/motion-08.jpg` |
| M09 | S7 | 575.73–576.60 | f17272–f17298 | 27 f | `ui_card_or_layout_shift` | `sustained` | 13·0·68·98 | `sheets/motion-09.jpg` |
| M10 | S7 | 580.33–580.67 | f17410–f17420 | 11 f | `ui_card_or_layout_shift` | `ease_in` | 0·0·100·100 | `sheets/motion-10.jpg` |
<!-- /measured:choreography -->

<!-- measured:packaging plate=6 -->
### Cross-cut text packaging & overlays (measured)

**Track counts:** {'callout': 14, 'subtitle': 85, 'headline_title': 128, 'in_scene_text': 18} · **Subtitles SRT:** `packaging/subtitles.srt` · **Persistent cross-cut overlays/PiP:** 0

| Type | Time (s) | Shots | Text | Text / Bg hex | Pill | Karaoke | Entrance |
|---|---|---|---|---|---|---|---|
| `callout` | 5.00–7.50 | S1 | Cy) CuriosityStr | #FEA214 / #D6D3D0 | no | no | `fade_or_subtle` |
| `callout` | 8.50–9.50 | S1 | (©) cunost tree | #FDA212 / #D5D2D0 | no | no | `fade_or_subtle` |
| `subtitle` | 11.00–13.00 | S1 | CuriosityStream | #231E1B / #DEDAD2 | no | no | `fade_or_subtle` |
| `subtitle` | 11.50–11.50 | S1 | gs | #CCC8BE / #CAC6BD | no | no | `fade_or_subtle` |
| `headline_title` | 21.00–27.00 | S1 | / Fighter-Interceptors | #101F1F / #DAE4E5 | no | yes | `animated_build_or_pop` |
| `headline_title` | 21.00–24.00 | S1 | McDonnell Douglas | #000C14 / #BED4DE | no | yes | `animated_build_or_pop` |
| `in_scene_text` | 21.00–24.50 | S1 | F-4E Phantom | #435861 / #BED6DF | no | no | `animated_build_or_pop` |
| `headline_title` | 25.00–27.50 | S1 | F-4E Phantom | #7F939D / #B2C5CF | no | no | `animated_build_or_pop` |
| `headline_title` | 26.00–27.50 | S1 | McDonnell Douglas | #0C1920 / #B9D2DB | no | yes | `animated_build_or_pop` |
| `in_scene_text` | 27.00–31.00 | S1 | Mikoyan-Gurevich | #06141F / #C0D8E1 | no | no | `animated_build_or_pop` |
| `subtitle` | 27.00–30.50 | S1 | MiG-25 | #304952 / #BCD4DE | no | no | `animated_build_or_pop` |
| `headline_title` | 45.50–50.50 | S1 | THE | #FEFFFE / #A2A5A2 | yes | no | `fade_or_subtle` |
| `headline_title` | 45.50–46.00 | S1 | MIG-25 | #FDFDFD / #A3A5A1 | yes | no | `fade_or_subtle` |
| `headline_title` | 45.50–45.50 | S1 | FO) | #FEFEFC / #A9A9A5 | no | no | `direct_cut` |
| `headline_title` | 45.50–45.50 | S1 | AT | #FEFEFE / #ADACA6 | no | no | `direct_cut` |
| `headline_title` | 46.00–48.00 | S1 | FOXBAT ig | #373B3B / #DCDACF | no | no | `animated_build_or_pop` |
| `headline_title` | 48.00–48.50 | S1 | MIG-25 | #FDFDFD / #9B9E9A | yes | no | `fade_or_subtle` |
| `headline_title` | 49.00–49.00 | S1 | AT | #FDFDFD / #A4A199 | no | no | `fade_or_subtle` |
| `headline_title` | 49.50–49.50 | S1 | 25 | #FDFDFD / #9D9E9B | no | no | `fade_or_subtle` |
| `headline_title` | 49.50–50.50 | S1 | FOXBAT | #FEFDFD / #A09F99 | no | no | `fade_or_subtle` |
| `headline_title` | 65.00–76.00 | S1 | Superfortress | #E0ECEE / #C0D8E0 | no | no | `fade_or_subtle` |
| `headline_title` | 65.00–74.00 | S1 | Boeing B-29 | #C3DBE5 / #C3DBE5 | no | yes | `fade_or_subtle` |
| `in_scene_text` | 65.00–77.00 | S1 | 1942 | #37414A / #C9E0E9 | no | yes | `animated_build_or_pop` |
| `subtitle` | 66.00–77.00 | S1 | Convair B-36 | #E1EFF7 / #C9E0E8 | no | yes | `animated_build_or_pop` |
<!-- /measured:packaging -->

<!-- measured:sfx_sync plate=8 -->
### SFX spectral profile & visual sync (measured)

59 of 600 audio cues land within ±160 ms of a measured visual event.

| Time (s) | Frame | Shot | Spectral SFX band | Synced visual event | Offset | On beat |
|---|---:|---|---|---|---|---|
| 0.093 | f3 | S1 | `mid_pop_click` | `independent` | – | no |
| 0.209 | f6 | S1 | `sub_boom_thump` | `independent` | – | no |
| 3.437 | f103 | S1 | `sub_boom_thump` | `independent` | – | no |
| 4.087 | f123 | S1 | `sub_boom_thump` | `independent` | – | no |
| 4.226 | f127 | S1 | `sub_boom_thump` | `independent` | – | no |
| 4.435 | f133 | S1 | `sub_boom_thump` | `independent` | – | no |
| 4.598 | f138 | S1 | `sub_boom_thump` | `independent` | – | no |
| 5.271 | f158 | S1 | `full_impact_hit` | `independent` | – | no |
| 5.898 | f177 | S1 | `sub_boom_thump` | `independent` | – | no |
| 6.711 | f201 | S1 | `sub_boom_thump` | `independent` | – | no |
| 7.361 | f221 | S1 | `full_impact_hit` | `independent` | – | no |
| 7.872 | f236 | S1 | `mid_pop_click` | `independent` | – | no |
| 8.081 | f242 | S1 | `sub_boom_thump` | `independent` | – | no |
| 8.266 | f248 | S1 | `mid_pop_click` | `independent` | – | no |
| 8.452 | f254 | S1 | `mid_pop_click` | `text_enter:callout((©) cunost tree)` | -48 ms | no |
| 9.520 | f286 | S1 | `sub_boom_thump` | `independent` | – | no |
| 11.215 | f336 | S1 | `mid_pop_click` | `independent` | – | no |
| 11.424 | f343 | S1 | `sub_boom_thump` | `text_enter:subtitle(gs)` | -76 ms | no |
| 11.610 | f348 | S1 | `mid_pop_click` | `text_enter:subtitle(gs)` | +110 ms | no |
| 11.842 | f355 | S1 | `sub_boom_thump` | `independent` | – | no |
| 12.005 | f360 | S1 | `sub_boom_thump` | `independent` | – | no |
| 12.144 | f364 | S1 | `mid_pop_click` | `independent` | – | no |
| 12.260 | f368 | S1 | `sub_boom_thump` | `independent` | – | no |
| 12.469 | f374 | S1 | `sub_boom_thump` | `independent` | – | no |
<!-- /measured:sfx_sync -->

<!-- measured:production_mix plate=11 -->
### Production forensics by shot (measured)

**Measured mix:** `live_or_3d_check_visual` 89% · `code_motion` 11% · **Code-only recreatable:** `needs_external_assets`

| # | Time (s) | Measured medium | Conf | Lighting (luma · key/fill · CCT · side) | Forensic signals |
|---|---|---|---:|---|---|
| 1 | 0.00–81.40 | `live_or_3d_check_visual` | 0.45 | balanced_soft (0.623 · 2.31:1 · 5769K · right) | flat 0.426, hv 0.44, noise 0.291, dof 1.75 |
| 2 | 81.40–101.33 | `live_or_3d_check_visual` | 0.45 | balanced_soft (0.507 · 2.85:1 · 5458K · right) | flat 0.512, hv 0.412, noise 0.157, dof 2.02 |
| 3 | 101.33–255.63 | `live_or_3d_check_visual` | 0.45 | high_key_bright (0.752 · 1.61:1 · 7422K · left) | flat 0.409, hv 0.268, noise 0.275, dof 1.98 |
| 4 | 255.63–431.07 | `live_or_3d_check_visual` | 0.45 | balanced_soft (0.604 · 2.95:1 · 6514K · right) | flat 0.438, hv 0.3, noise 0.17, dof 1.53 |
| 5 | 431.07–502.03 | `live_or_3d_check_visual` | 0.45 | balanced_soft (0.56 · 2.27:1 · 6503K · right) | flat 0.479, hv 0.298, noise 0.168, dof 1.09 |
| 6 | 502.03–567.27 | `code_motion` | 0.78 | high_contrast_dramatic (0.283 · 16.12:1 · 6447K · left) | flat 0.67, hv 0.521, noise 0.048, dof 0.04 |
| 7 | 567.27–600.00 | `live_or_3d_check_visual` | 0.45 | balanced_soft (0.599 · 2.82:1 · 6316K · centered_even) | flat 0.429, hv 0.327, noise 0.155, dof 0.22 |
<!-- /measured:production_mix -->
