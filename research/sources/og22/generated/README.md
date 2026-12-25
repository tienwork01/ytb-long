# Ảnh do AI tạo cho tập 2

- Công cụ: tạo ảnh có sẵn trong Codex CLI 0.171.0, tài khoản ChatGPT của người dùng, ngày 23/12/2026.
- Ảnh mẫu bố cục: nền `whale-on-crane` tự dựng bằng Blender.
- Đây là minh họa, không phải ảnh tư liệu 1921. Không dùng làm bằng chứng trong video; khai báo nội dung AI khi đăng.

## Prompt

Use your built-in image generation tool (the imagegen skill, built-in mode only; do not use the API/CLI fallback, no API key, no downloads). The attached image is a layout reference I rendered myself. Produce TWO separate 16:9 landscape images, highest quality, and copy them to /tmp/claude-1000/s/141667944394/scratchpad/bench/imagegen/v1.png and /tmp/claude-1000/s/141667944394/scratchpad/bench/imagegen/v2.png. Do not edit any other file.

Scene (YouTube thumbnail background, historical illustration, no text): 1921, a harbor pier in Panama at sunset. A riveted steel floating crane reaches in from the right edge; its taut thick rope is looped around the tail stock of a colossal blue whale. The crane is FAILING to lift it: only the tail flukes and the rear quarter of the body are out of the water, the back slopes down into the sea and the massive rest of the body stays submerged, partly visible as a huge dark shape under the surface stretching left. Water streams off the tail, foam at the waterline.
Whale: anatomically correct blue whale, mottled blue-gray skin, broad horizontal flukes with two lobes and a median notch, slim tail stock, tiny dorsal fin far back. Not a fish tail. No blood, no wounds.
People: four to six natural, realistic anonymous adults in 1920s work clothes and straw or felt hats standing on a weathered timber pier, varied poses, seen from behind or in profile, looking at the whale, one pointing. Correct human proportions. They must look tiny: fluke span is about four times a person's height.
Look: cinematic painterly realism, dramatic orange and magenta sunset sky, strong contrast between blue-gray whale and orange sky, crisp silhouettes readable at 168 px wide.
Composition: whale tail and crane in the right half, people at left-center on the pier below the middle, upper-left 55% x 40% of the frame plain sky for a headline, bottom-right corner uncluttered.
Avoid: any text, letters, numbers, logos, watermark, flags, borders, modern clothing, extra limbs, extra whales.
v1: keep close to the reference layout. v2: lower, closer camera for greater scale, with the same constraints.
Finish by listing the two paths and their pixel sizes.

## Prompt sửa (crane-v3.png, sửa từ crane-v1.png)

Use your built-in image generation tool in edit mode (imagegen skill, built-in mode only; no API/CLI fallback, no downloads). The attached image is the edit target. Save ONE 16:9 landscape result, highest quality, to /tmp/claude-1000/s/141667944394/scratchpad/bench/imagegen/v3.png. Do not edit any other file.
Change only these things:
1. The crane is failing to lift the whale. Lower the tail a lot: the rope wrap on the tail stock sits just above the waterline, the flukes are tilted and sagging with the lower fluke tip touching the water, and the back barely breaks the surface, awash with foam. The rope is vertical, straight and strained.
2. Both fluke lobes are fully visible against open sky or sea, IN FRONT of or clear of the crane, with pointed tips and a median notch. The crane jib and barge move right so nothing overlaps the flukes.
3. Slim tail stock in natural blue whale proportions, smooth continuous curve into the back, mottled blue-gray skin. The back stays broad and rounded toward the left and sinks under the water; no snake-like taper. Fluke span on screen about four times the height of a standing man on the pier.
4. Only a few thin drips from the flukes, no curtains of water.
Keep unchanged: the men on the pier and their natural poses, the pier, harbor, ship, sun, orange to magenta sky, painterly realistic look, empty sky in the upper-left 55% x 40%, uncluttered bottom-right corner.
Avoid: text, letters, numbers, logos, watermark, rubber tires, blood, wounds, a second whale.
Inspect the result; if the flukes are covered, malformed or still raised high, retry up to two more times and save the best. Finish with the path and pixel size.

## Prompt sửa (crane-v4.png, sửa từ crane-v3.png)

Use your built-in image generation tool in edit mode (imagegen skill, built-in mode only; no API/CLI fallback, no downloads). The attached image is the edit target. Save ONE 16:9 landscape result, highest quality, to /tmp/claude-1000/s/141667944394/scratchpad/bench/imagegen/v4.png. Do not edit any other file.
Change only these things:
1. Crane physics: the boom tip must be directly above the rope. Extend the boom to the left so the pulley block hangs straight down from the boom tip on short vertical cables, and the single rope continues in the same vertical line to the tail. No diagonal cables between boom tip and block. The boom stays clear of the flukes.
2. Whale anatomy: the body seen in side view, broad and rounded at left, tapers gradually and continuously into a strong muscular tail stock that rises from the water in a gentle upward curve of about 30 degrees and flows into the flukes with no sharp bend and no thin tube. A tiny dorsal fin on the back about three quarters of the way toward the tail. The rope wraps the stock just before the flukes. Flukes in three-quarter perspective, matching the body direction, two pointed lobes, median notch, about 25 percent smaller than now.
3. The rope wrap is only slightly above the water, a lower fluke tip still touches the sea, foam along the body, the long body mostly submerged: the crane is failing to lift it.
Keep unchanged: the men on the pier and their natural poses, pier, harbor, ship, sun, sky, painterly realistic look, empty sky in the upper-left 60% x 42%, uncluttered bottom-right corner.
Avoid: text, letters, numbers, logos, watermark, tires, blood, wounds, a second whale.
Inspect the result against points 1 to 3; retry up to two more times if any fails and save the best. Finish with the path, pixel size and any point still not met.

# Tranh và clip cho các cảnh (24/12/2026)

Công cụ: ChatGPT (tranh) và Gemini Pro (clip 10 giây, có dấu Gemini, người dùng chấp nhận, không xóa hay che), trên trình duyệt của người dùng. Danh sách đã duyệt: `research/storyboards/OG22_generated_assets_plan.md`. Tất cả là minh họa, không phải tư liệu 1921. Trên hình chỉ ghi ILLUSTRATION hoặc RECONSTRUCTION; khai báo nội dung AI khi đăng.

| Tệp | Cảnh | Kết luận |
|---|---|---|
| p1-crane-dusk.png | 0-04 | Dùng |
| p2-dawn-mass.png | 1-01 | Dùng |
| p3-tape.png | 1-05 | Dùng |
| p4-three-cars.png | 1-06 | Dùng, đủ ba toa trống |
| p5a-cable-taut.png, p5b-cable-slack.png | 1-07 | Dùng, hai khung khớp nhau |
| p6a-beach.png, p6b-gas-mask.png | 1-09 | Dùng |
| p7-south-georgia.png | 3-01 | Dùng; hai người cầm hai đầu một đoạn thước, vạch thước không đọc được |
| p9-harbor-above.png | 7-01 | Dùng, ba toa trống |
| p10-krill-seasons.png | 6-09 đến 6-11 | Dùng; krill thưa dần nhưng vẫn còn ở mép phải |
| v1-gulp-c.mp4 | 5-02 | Dùng giây 4–9 |
| v1-gulp-a.mp4, v1-gulp-b.mp4 | | Loại: có răng ở hàm dưới; bản a krill to như cá |
| v2-baleen-c.mp4 | 5-04 | Dùng; krill bám lên lông, không con nào lọt qua |
| v2-baleen.mp4 | | Loại: tia nước như bắn trong không khí, krill có ở phía nước ra |
| v3-dive.mp4 | 5-11, 6-13 | Dùng 7 giây đầu; sau đó đuôi xoắn |
| v4-tag.mp4 | 6-01 | Dùng cả 10 giây; thẻ gắn bằng 4 giác hút, không dây, không kim |
| v5-krill-dense.mp4 | 6-03 | Dùng có điều kiện: krill to hơn thật, phải có dòng NOT TO SCALE |
| v6-krill-thin.mp4 | 6-06 | Dùng có điều kiện như V5; krill thưa hơn, vài con sẫm màu trông như cá nhỏ |
| v8-sunlit.mp4 | 7-06 | Dùng cả 10 giây; cá voi giữ gần như cùng cỡ, nước sáng dần, mép đuôi đôi lúc chạm vùng dấu Gemini |

Đủ 7/7 clip lúc 17:23 ngày 24/12/2026. V5 có hai bản đầu bị loại, không chép vào đây: bản 1 krill to như cá, bản 2 krill thành cột khói. Bản đang dùng là bản sửa. V6 được sửa từ V5 nên cùng cá voi và bố cục, chỉ khác lượng krill.

Lưu ý khi dựng: từng con krill trong V5 và V6 vẫn to hơn thật nhiều. Cảnh 6-03 và 6-06 phải ghi thêm KRILL SIZE AND DENSITY NOT TO SCALE. Đường bao 150 ft ở 7-06 vẽ riêng, không có sẵn trong V8. Mỗi clip 1280×720, 24 hình/giây, 10 giây, có tiếng do Gemini tạo: tắt tiếng khi dựng.

## Tranh thay thế cho bản 5 (25/12/2026, chưa ghép vào phim)

Vẽ bằng công cụ tạo ảnh của Codex, để trong `extra/`. Người dùng dặn chỉ làm ảnh, chưa dựng lại video. Vị trí dưới đây là dự kiến.

| Tệp | Cảnh dự kiến | Dùng để |
|---|---|---|
| h1-heart-tag.png | 5-11 (9:22) | Thẻ đo tim đúng chỗ, sau vây trái; thay clip thẻ trên lưng |
| h2-pole-tag.png | 6-01 (10:03) | Gắn thẻ từ thuyền cho nghiên cứu cho ăn; tách khỏi nghiên cứu nhịp tim |
| h3-long-summer.png | 7-06 (12:40) | Hình cuối của câu trả lời, thay thanh màu; phải ghi IMAGINED WHALE |
| h4-sperm-eye-v3.png | 7-07 (12:47) | Hình thứ hai cho lời hẹn tập sau, tại "eighty-five" |
| h5-factory-deck.png | 4-06 (7:03) | Thay hình bến kéo lặp; ghi NOT THE WHALE THAT WAS WEIGHED |
| h6-many-whales-v2.png | 3-09 (5:41) | Minh họa "only saw a fraction"; thay hình bến kéo lặp |
| h7-gulp-pink-v2.png | 5-08 (8:41), 6-09 (10:56) | Krill hồng rõ, không giống máu; ghi KRILL NOT TO SCALE |
| h8-crane-strain.png | 0-04 (0:29), 7-01 (11:45) | Dây buộc đuôi, trời chiều, khớp cảnh cẩu mở đầu |

Bản nháp không dùng: h4-sperm-eye, h4-sperm-eye-v2, h5-stern-ramp, h5-stern-ramp-v2, h6-many-whales, h7-gulp-pink.

Ảnh có sẵn chưa dùng, có thể thay chỗ lặp mà không cần vẽ: still-lunge-3, still-baleen-edge, shot-og22-diver, shot-og22-head-on, shot-og22-tape.
