# Ảnh do AI tạo cho tập 1

- Công cụ: tạo ảnh có sẵn trong Codex CLI 0.171.0, tài khoản ChatGPT của người dùng, ngày 23/12/2026.
- Đây là minh họa, không phải ảnh hóa thạch thật: hiện chỉ còn mảnh vỡ của các đốt sống Gram. Không dùng làm tư liệu trong video; khai báo nội dung AI khi đăng.

## Prompt

Use your built-in image generation tool (imagegen skill, built-in mode only; no API/CLI fallback, no downloads). Produce TWO separate 16:9 landscape images, highest quality, saved as /tmp/claude-1000/s/141667944394/scratchpad/bench/imagegen16/v1.png and /tmp/claude-1000/s/141667944394/scratchpad/bench/imagegen16/v2.png. Do not edit any other file.

Purpose: background for a YouTube thumbnail about how scientists estimate the size of the extinct shark megalodon from one fossil vertebra. Text is added later by me, so NO text in the image.

The fossil (same in both): ONE shark vertebra, a thick round disk 9 inches (23 cm) across, about the size of a dinner plate, dark brown mineralized cartilage, shallow cone-shaped concave face with fine concentric growth rings around a small center point, slightly chipped rim. It is NOT a mammal bone: no processes, spines, holes or wings. Correct size against adult hands.

v1 "shadow": late golden sunlight in an open clay pit. In the right third, an anonymous adult fossil hunter in plain late-1970s work clothes and a cap, natural proportions and natural relaxed pose, seen in three-quarter back view, holds the vertebra up in both hands so its ringed face is clearly visible to camera and brightly lit. Across the tall pale ochre clay wall behind falls one gigantic, crisp, dark shadow in the shape of a whole megalodon-like shark in side view, mouth closed, many times longer than the person, with correct shark anatomy: one tall first dorsal fin, a small second dorsal fin, long pectoral fins, vertical crescent tail. The shadow spans most of the frame width in the lower and middle area.
v2 "close-up": the vertebra is the hero, held toward the camera by two natural weathered adult hands, in the right half, filling about 60 percent of the frame height, razor sharp, rim-lit by warm sun. Behind it, softly blurred ochre clay pit wall with the same gigantic dark shark shadow, still instantly readable as a shark.

Look: cinematic painterly realism, warm ochre, amber and rust palette, high contrast, readable at 168 px wide. Upper-left 55% x 45% plain clay wall or sky for a headline; bottom-right corner uncluttered.
Avoid: text, letters, numbers, logos, watermark, blue underwater scenes, open jaws, blood, extra fingers, malformed hands, plastic or doll-like people, several vertebrae.
Inspect both; retry a failing one up to two more times (hands, fossil shape, shark anatomy) and save the best. Finish with paths, pixel sizes and any requirement not met.

## Prompt sửa (vertebra-shadow-v3.png, sửa từ v1)

Use your built-in image generation tool in edit mode (imagegen skill, built-in mode only; no API/CLI fallback, no downloads). The attached image is the edit target. Save ONE 16:9 landscape result, highest quality, to /tmp/claude-1000/s/141667944394/scratchpad/bench/imagegen16/v3.png. Do not edit any other file.
Change only these things:
1. The object must read as a fossil shark vertebra, not a wooden bowl. Make it a solid mineralized stone disk about 9 inches wide, a little smaller than now, turned slightly so its thick side edge is visible. The face is a SHALLOW cone, with a flat mineral texture in mottled gray-brown and charcoal, uneven irregular growth bands broken by fine radial cracks, a small pit at the center, chipped and eroded rim with bits of pale clay stuck in cracks. On the side edge, fine closely spaced parallel ridges running between the two faces. No hollow interior, no lathe-turned regular rings, no wood grain, no rolled rim. Bright raking sun so it stands out from the wall.
2. Shark shadow: same gigantic shark, mouth closed, moved DOWN and scaled so the tip of the first dorsal fin is no higher than 46 percent of the frame height from the top, and the tail ends clearly left of the man's hand with a gap. Clean anatomy: snout, tall first dorsal fin, long pectoral fin, one small smooth pelvic fin, tiny second dorsal and anal fins, crescent tail. No jagged stubs.
3. Clay wall texture natural and plain, no swirly patterns; the upper-left 62% x 42% of the frame is plain bright wall for a headline.
Keep unchanged: the man, his natural pose, clothes and natural hands, warm ochre light, painterly realistic look.
Avoid: text, letters, numbers, logos, watermark, extra fingers, a second shadow.
Inspect against points 1 to 3; retry up to two more times and save the best. Finish with the path, pixel size and any point not met.

## Prompt vẽ lại hóa thạch (vertebra-shadow-v6.png, sửa từ bản ghép v5)

Use your built-in image generation tool in edit mode (imagegen skill, built-in mode only; no API/CLI fallback, no downloads). The attached image is the edit target. Save ONE 16:9 landscape result, highest quality, to /tmp/claude-1000/s/141667944394/scratchpad/bench/imagegen16/v6.png. Do not edit any other file.
Change ONLY the round object in the man's hands. It currently reads as a slice of tree trunk. Make it read as a fossil vertebra of a giant lamniform shark: a solid, heavy, stony disk, same position, same outline size and same tilt. Dark slate-gray to blue-black polished mineral with a few rusty and pale clay stains, clearly cooler and darker than the orange wall. The face is a smooth, gently dished shallow cone with only a few faint, widely spaced, slightly irregular concentric bands and a small shallow dimple in the center (not a drilled hole). A crisp, slightly raised pale worn rim, with one or two broken chips. The visible side edge is a short spool wall between two rims, slightly pinched in the middle, with fine parallel vertical struts and narrow dark gaps between them. One warm raking highlight across the dished face.
Not allowed on the object: tree rings, radial cracks, bark, wood grain, bowl-like hollow, spines, holes, wings.
Keep everything else exactly as it is: man, hands, fingers, clothes, shark shadow, wall, ground, framing, light. No text, letters, numbers, logos, watermark.
Inspect it at full size and at 168 px wide; retry up to two more times and save the best. Finish with the path, pixel size and any point not met.

## Ghép (vertebra-shadow-v7.png, v8.png)

Ghép bằng Pillow: người và đất từ v1, tường và hóa thạch từ v3, bóng cá phóng 1,24 lần, 20% màu đá của v6 (v7 dùng 45%). Script: `merge16.py`, `blend16.py` cùng thư mục.

## Prompt tạo mới (vertebra-broken-n1.png, vertebra-broken-n3.png; v1 chỉ làm tham chiếu)

Use your built-in image generation tool (imagegen skill, built-in mode only; no API/CLI fallback, no downloads). The attached image is a reference for composition, man, clothing, light and clean photographic texture ONLY. Generate THREE NEW 16:9 landscape images from scratch, highest quality, saved as /tmp/claude-1000/s/141667944394/scratchpad/bench/imagegen16/n1.png, /tmp/claude-1000/s/141667944394/scratchpad/bench/imagegen16/n2.png, /tmp/claude-1000/s/141667944394/scratchpad/bench/imagegen16/n3.png. Do not edit any other file.

Scene, same in all: late golden sun in an open clay pit. Right third: an anonymous adult fossil hunter in cap and plain khaki work shirt, three-quarter back view, natural relaxed pose, natural hands, holding ONE fossil in both hands at chest-to-chin height, clear of the face. On the tall smooth ochre clay wall behind: one gigantic crisp dark shadow of a whole megalodon-like shark, side view, snout left, mouth closed, sturdy powerful body, tall first dorsal fin, long pectoral fin, small neat pelvic, second dorsal and anal fins, crescent tail. The shadow spans from 5 to 57 percent of frame width; its dorsal tip is no higher than 48 percent from the top; its tail ends well left of the hands. Upper-left 60% x 43% is plain wall for a headline. Bottom-right uncluttered.

The fossil: one broken centrum (vertebra) of a giant shark, original diameter 9 inches (23 cm), so about as wide as the man's head is long, never wider. Heavy dark gray-brown mineral, clearly darker and cooler than the wall, sunlit rim. It must read at phone size as a broken ancient fossil, NOT a plate, bowl, drum, wheel or tree slice. Shared anatomy: dished conical face with uneven concentric growth bands, thick spool-shaped body pinched at mid-height between two flared rims, side wall with fine vertical struts.
n1: a big jagged wedge, about a quarter of the disk, is broken away, showing rough pale crystalline fracture surfaces and the X-shaped (double cone) cross-section inside.
n2: turned about 50 degrees so the pinched spool body with BOTH flared rims is the dominant shape, with one large chunk missing from the near rim.
n3: face toward camera, rim eroded and irregular with one third missing, remaining gray clay matrix stuck to one side, strong concentric relief lit by raking sun.

Look: realistic photograph, sharp natural clay texture with fine grain. Avoid painterly strokes, swirling or worm-like texture patterns, text, letters, numbers, logos, watermark, open jaws, extra fingers, bones with processes, several fossils.
Inspect each at full size and at 168 px wide; retry a failing one once. Finish with the paths, sizes and points not met.
