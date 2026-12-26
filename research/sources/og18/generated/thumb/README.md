# Ảnh do AI tạo cho thumbnail tập 3 (OG18)

- Công cụ: `image_gen` tích hợp trong Codex CLI 0.180.0, tài khoản ChatGPT của người dùng, ngày 26/12/2026. Công cụ không hiện phiên bản riêng của mô hình tạo ảnh.
- Đây là minh họa AI về sự kiện Essex, không phải tư liệu hay bằng chứng về vụ va chạm hoặc kích thước cá voi. Ước tính của Owen Chase chưa được đo kiểm.
- Cả ba tệp là PNG gốc 1672 × 941 px (16:9 làm tròn đến pixel), không chữ. Đã xem đủ chín kết quả ở kích thước gốc và ở chiều rộng 168 px.

| Tệp | Lượt đã thử | Lượt chọn | Kết quả kiểm |
|---|---:|---:|---|
| `a1-ship-whale.png` | 3 | 2 | Tàu đủ ba cột, thấy trọn thân tàu và cá voi với chiều dài trên ảnh gần bằng nhau. Đỉnh cột chính bên phải nhô cao hơn vùng 55% phía dưới. Vị trí lỗ thở trước bên trái chưa rõ và gù lưng hơi nhọn. |
| `a2-ship-whale-low.png` | 3 | 3 | Góc thấp, đầu cá voi nằm trước ở bên phải, thấy đủ hai đầu của cả hai chủ thể và có khoảng trời đặt tiêu đề. Phối cảnh vẫn làm cá voi trông dài hơn thân gỗ của tàu khoảng một phần tư. Lỗ thở trông lùi về sau so với yêu cầu. |
| `c-essex-listing.png` | 3 | 3 | Tàu nghiêng, nước qua mạn, đủ ba cột buồm, hai xuồng, không có cá voi. Buồm rủ thành nếp sát xà. Đỉnh cột chính nằm khoảng 40% từ mép trên. |

## Prompt

### `a1-ship-whale.png`

#### Lượt 1 (tạo ảnh mới)

```text
Create one text-free, high-detail 16:9 landscape PNG illustration at the highest native quality for a YouTube history documentary thumbnail.

Scene: Open Pacific, November 1820, clear late-afternoon light and rolling ocean swell. Low-key natural blue-green seas, clear blue sky and warm sunlight. Show the Nantucket whaleship Essex in a true broadside side view, its bow facing right. It is a modest wooden early nineteenth-century whaleship, with a dark weathered hull, a single muted ochre sheer stripe and exactly three separate masts (fore, main, mizzen) carrying plausible tiered square canvas and taut period rigging. The short bowsprit, sail tips, mastheads, bow and stern are all inside the frame. Keep the sails and rigging crisp and legible, with no modern hardware and no decorative flags.

Whale and scale: A single, enormous sperm whale swims right, parallel and alongside the ship, just at and under the surface. Its complete body is almost as long as the entire wooden hull excluding the spars. Place it just in front of and below the clearly separated ship silhouette, align the heads and tails of the two subjects in the frame for a fair visual length comparison, and use naturally clear shallow surface water to show a continuous readable silhouette of the whale from snout to fluke tips. Its head in profile is square, immense and blunt, about one third of the whole length, with one small blowhole offset toward the front left, a narrow underslung lower jaw and a small, low eye far back on the head. The dark slate-gray skin is naturally wrinkled. The back has a low dorsal hump and a few low knuckles on the tail stock. End that stock with two broad, horizontal cetacean flukes with a central notch, held near the surface and seen at a slight angle so both lobes read. Keep all extremities inside the image with breathing room. The whale is swimming, with gentle wash, no collision and no vertical tail fin.

Composition: The ship and whale occupy the lower 55% of the image. The upper-left rectangle (55% of image width by 40% of image height) is smooth plain open sky, clear of cloud forms, spars, ropes or animals, for headline type to be placed later. Bottom-right corner is open water with low detail. Make the subjects large enough and use enough local contrast to read both silhouettes at 168 pixels wide. Keep any sailors tiny, anonymous, distant or facing away, in natural proportions.

Cinematic painterly realism with strong natural light and real textures, subtle brushwork and strong contrast. Absolutely no text, letters, numbers, logos, watermarks, borders, marked flags, modern objects, blood, wounds, extra whales, distorted anatomy, plastic sheen or toy appearance.
```

#### Lượt 2 (sửa từ ảnh lượt 1, bản chọn)

```text
Edit the attached first broadside thumbnail illustration. Produce one high-resolution 16:9 landscape PNG, ideally exactly 1920×1080 or larger at 16:9. It is a completely text-free YouTube history documentary background.

Most important change: make the sperm whale's visible nose-to-tail length about 95–100% of the ship's wooden bow-to-stern length, ignoring the bowsprit. Match the horizontal endpoints so the comparison is obvious: place the ship's stern and the whale's tail tips both around 25% of the image width, and the wooden bow and whale's snout both around 86%, with the bowsprit a little to the right of that. The whale must not extend farther left or right than the wooden hull. Shift the whale closer to the ship in depth and lower it a little into the sea. Keep its full flukes, narrow tail stock and continuous silhouette visible through the first layer of clear blue-green surface water. It is one realistic sperm whale with a large square blunt head comprising one third of the total length, slim undershot jaw, low eye toward the rear of the head, single blowhole at the front-left top, dark-gray wrinkled skin, a low gently rounded dorsal hump followed by low knuckles, and broad horizontal flukes with a notch.

The second change is vertical blocking. Pull back modestly and place the horizon at about 72% of the way down from the top. Put the complete hull, whale and wave action in the lower half. The exact upper-left rectangle from x=0 to 55%, y=0 to 40% must be uninterrupted plain open sky, with no mast, sail, line or cloud crossing it. Keep any mizzen canvas and rigging which reach left of x=55% below y=40%. The open water in the bottom-right corner stays simple. Keep every part of the whale and ship inside the frame with margins.

Carry over the original straight broadside angle, subjects swimming or sailing toward the right, plausible 1820 Nantucket whaleship with dark wood, one subdued ochre sheer stripe, precisely three masts and believable square-rigged period canvas, small distant anonymous crew, open Pacific swell, clear late-afternoon sunlight and cinematic painterly realism, with strong natural colors, crisp outlines readable at 168 pixels wide. No writing, letters, numbers, logos, watermarks, borders, marked flags, modern objects, blood, wounds, extra animals, distorted anatomy or toy-like finish.
```

#### Lượt 3 (sửa từ ảnh lượt 2)

```text
Edit the attached broadside 1820 Essex illustration for a cleaner, text-free thumbnail. Preserve the full end-to-end alignment of the ship and the whale, their nearly identical lengths on screen, the straight broadside viewpoint, the three complete square-rigged masts, open Pacific swell, clear late-afternoon light and natural cinematic painterly realism. Keep the overall scale of the subjects and the dark hull with muted ochre stripe. Produce one highest native quality 16:9 landscape PNG, ideally exact 16:9 at the pixel level.

Make these small corrections. First, the sperm whale's dorsal hump should be a smooth, rounded, subtle rise with an extremely broad base, only a fraction of the head's height. Remove the pointed hooked shape. Follow this hump with two or three low dorsal knuckles on the tail stock. Move the single tiny blowhole forward almost to the left front corner of the whale's blunt snout, so from this side view the opening would be close to the rightmost extremity of the top of the head. Keep the very narrow underjaw, square head about a third of body length, wrinkled dark gray skin, continuous silhouette from snout to tail, and two broad horizontal whale flukes. Second, keep the entire upper-left 55% width by 40% height completely plain blue sky. Shift the ship, whale and waterline down a very small amount so even the tip of the mizzen mast and the lines to the main mast stay outside the reserved sky rectangle. Keep margins around both complete bodies, the ship's mastheads and bowsprit. Keep the bottom-right corner plain ocean. The subjects must still have crisp contrasting silhouettes at 168 pixels wide.

Keep any people tiny, anonymous, naturally proportioned and distant. No words, letters, numbers, marks, logos, watermarks, flags with markings, modern objects, blood, wounds, extra whales, toy finish or plastic sheen.
```

### `a2-ship-whale-low.png`

#### Lượt 1 (tạo ảnh mới)

```text
Create one text-free, high-detail 16:9 landscape PNG illustration at the highest native quality for a YouTube history documentary thumbnail.

Scene: The Nantucket whaleship Essex and an enormous sperm whale in open Pacific swell in November 1820, in clear late-afternoon light. Natural blue-green seas and warm sunlight, cinematic painterly realism with subtle brushwork. Bring the lens very close to the surface, only a little above the crest of the swell, with the enormous blocky head of the whale in the foreground on the right and the ship slightly farther away beyond it. Use a low, oblique broadside composition with only mild perspective foreshortening. The subjects are going right in parallel. The whale's tail stretches toward the left and the water in front of the ship gives the two subjects distinct silhouettes. Both animals and ship fit comfortably inside the frame from end to end: every masthead, the bow and bowsprit, the stern, the whale's snout, body and fluke tips. Their two lengths should be immediately readable and almost the same on the screen. Make the spread of the whole whale visible using a combination of what is exposed and a readable continuous silhouette beneath the clear top layer of water. Keep both ends of both subjects distinct and in focus.

Ship: A period-correct, modest wooden Nantucket whaleship: dark, weathered hull with a muted ochre sheer stripe, exactly three separate masts, sails of natural canvas on plausible square yards, taut period rigging and a short bowsprit. No modern hardware. Any people are only tiny, naturally proportioned, anonymous sailors, facing away or far off.

Sperm whale: One animal with a massive, square, vertically blunt head with rounded edges, about a third of total body length. One small blowhole on the front-left top of the head, a very narrow lower jaw beneath the heavy head, a small eye well back and low, wrinkled dark slate-gray skin, a low dorsal hump followed by small knuckles and a pair of broad horizontal flukes with a central notch. Show the two lobes at a slight angle to the viewer and leave open water around the complete tail silhouette. No upright fish tail. Show a calm swim just at and under the surface, no damage or impact.

Layout: Keep the upper-left 55% of width by 40% of height clean and plain sky, no clouds, sails or ropes in that zone, for a headline to be added later. Subjects and action occupy the lower 55% of the frame, and the bottom-right is quiet open water. The whale's head can occupy the foreground right but stays clear of that corner. Use clean contrast and crisp silhouettes readable on a thumbnail only 168 pixels wide. Absolutely no text, letters, numbers, logos, watermarks, borders, marked flags, modern objects, blood, wounds, extra whales, distorted anatomy, plastic sheen or toy appearance.
```

#### Lượt 2 (sửa từ ảnh lượt 1)

```text
Edit the attached low waterline thumbnail illustration. Produce one high-resolution 16:9 landscape PNG, ideally exactly 1920×1080 or larger at 16:9. It is a completely text-free YouTube history documentary background.

Correct the exaggerated scale in the source. The wooden ship hull, measured bow to stern without the bowsprit, and the sperm whale, measured snout to fluke tips, must take up about the same horizontal length on screen, with the whale a little shorter. Bring the ship much closer, almost in the same plane, just behind the nearer whale. Show the entire wooden hull stretching from x=25% to x=86%, and the entire whale, from its leftmost fluke tip to its rightmost snout, stretching from x=26% to x=86%. Use subtle near-far depth, as with a low moderate telephoto view. The camera is just above the wave crests and slightly toward the right-hand end, with the whale's square head in the foreground right, but both complete lengths stay distinct, aligned and readable, with gentle perspective only. The full whale is just at and under the water surface, with a clearly continuous and readable silhouette beneath the clear top layer. The right edge still has breathing room, and the bottom-right corner is quiet open water. Keep the horizon around 67–72% from the top so the hull and whale are low on the canvas. The upper-left 55% of the width by 40% of the height is plain sky with no sails, ropes or clouds. Any part of the shorter mizzen on the left stays below this rectangle. Frame all mastheads and the bowsprit completely.

Retain the period-correct dark-wood 1820 Nantucket whaleship with exactly three masts and plausible squared canvas, muted ochre sheer stripe, small anonymous distant crew, the clear sky and afternoon light, natural ocean colors, real textures and cinematic painterly realism, crisp enough for a 168-pixel-wide thumbnail. Keep just one anatomically plausible dark slate-gray sperm whale with a square head a third of its total length, one small blowhole farther forward at the left front of the head, a very narrow lower jaw underneath, a small eye well back, gently wrinkled skin, a low dorsal hump then low knuckles, two broad horizontal flukes with gentle taper and a central notch. Keep both lobes of the tail visible at a slight angle without making them stand vertically. No writing, letters, numbers, logos, watermarks, borders, marked flags, modern objects, blood, wounds, extra animals, distorted anatomy or toy-like finish.
```

#### Lượt 3 (sửa từ ảnh lượt 2, bản chọn)

```text
Edit the attached low near-waterline Essex and sperm whale illustration to finish a 16:9 landscape, text-free YouTube thumbnail background. Produce one highest native quality PNG, ideally exact 16:9 at the pixel level.

Make one strong layout correction first: pull back and tilt the camera upward a little so the image has a large, clearly open upper field above the masts. This changes the blocking, not the elevation of the lens: the viewpoint remains low, barely above the wave crests, with the whale's massive square head in the foreground right. Place the whole ship-and-whale group low and a little right, the horizon around three quarters down from the top, with the complete hull and body arranged as two horizontal shapes across the bottom. Every sail, spar, line and masthead must clear a 55%-wide by 40%-tall rectangle of entirely plain blue sky anchored on the upper left. The stern and full tail remain distinct and all of the bowsprit and snout are comfortably within the frame. Keep the bottom-right corner quiet open water. Align the whale's snout with the wooden bow at about 85% of the image width, and shorten the leftward stretch of the whale so that its tail begins directly below the stern near 25% of the width. The entirety of the whale should read slightly shorter than the wooden hull excluding the bowsprit.

Keep the late-afternoon open Pacific, muted ochre sheer stripe on a dark wooden 1820 Nantucket whaler, exactly three plausibly square-rigged masts, tiny anonymous distant natural crew, and cinematic painterly realism with natural color and crisp contrasting silhouettes at 168 pixels wide. One sperm whale just at and under the ocean surface: long continuous visible silhouette, dark gray wrinkles, square blunt head about one third of total body length, slim underslung jaw and a small eye toward the rear. Put its only blowhole close to the very front-left edge of the head. Give it a small low rounded hump broad at the base with two low knuckles behind, and two broad horizontal flukes with a central notch. No words, letters, numbers, marks, logos, watermarks, flags with markings, modern objects, blood, wounds, extra whales, toy finish or plastic sheen.
```

### `c-essex-listing.png`

#### Lượt 1 (tạo ảnh mới)

```text
Create one text-free, high-detail 16:9 landscape PNG illustration at the highest native quality for a YouTube history documentary thumbnail.

Scene: Open Pacific swell, November 1820, clear late-afternoon light. A historically plausible early nineteenth-century wooden Nantucket whaleship Essex (dark, weathered hull, a muted ochre sheer stripe, exactly three separate masts with plausible square yards and a short bowsprit) heels hard over to one side, flooding to the rail. Show the low rail visibly awash and seawater washing onto the slanted deck. Its masts tilt as one with the hull. The canvas hangs slack and the running rigging remains legible. Keep the complete ship and all three mastheads and bowsprit inside the frame. In the foreground, just two or three small wooden double-ended whaleboats with tiny naturally proportioned crews in plain 1820 work clothing, distant or seen from behind. They are anonymous and have quiet, believable poses. Keep the boats visually separate from the ship as far as possible. No whale anywhere, including silhouettes under water.

Composition: Wide landscape marine tableau. Ship and boats occupy the lower 55% of the frame. Keep the upper-left 55% of width by 40% of height entirely plain uninterrupted sky for a headline to be added later, including no sails or rigging in this rectangle. Keep the bottom-right relaxed and uncluttered. Distinct rich silhouettes of one large listing ship with small boats nearby should read cleanly at 168 pixels wide.

Cinematic painterly realism, natural sea and sky colors, warm late daylight, real wood and canvas textures, strong contrast and crisp silhouettes. Absolutely no text, letters, numbers, logos, watermarks, borders, marked flags, modern objects, blood, wounds, distorted people, plastic sheen or toy appearance.
```

#### Lượt 2 (sửa từ ảnh lượt 1)

```text
Edit the attached listing-whaleship thumbnail illustration. Produce one high-resolution 16:9 landscape PNG, ideally exactly 1920×1080 or larger at 16:9. It is a completely text-free YouTube history documentary background.

Change the blocking to reserve a clean upper-left headline area: the exact rectangle x=0–55% of the width, y=0–40% of the height must be entirely plain blue sky, free of cloud shapes, sails, rigging or spars. Place all three mastheads toward the right and a good distance down from the upper edge. Have the masts and yards on the left stay below y=40%, or entirely to the right of x=55%. The complete listing ship and boat action occupy the lower part of the image, with the horizon low around y=71%. Place the taller main mast in the middle of the three and ensure the pale canvas hangs limp from all of the period yards. Keep the dark wooden hull, muted ochre sheer stripe and exactly three plausible early nineteenth-century masts, visible mastheads, bow, stern and bowsprit fully in frame. The ship visibly lists hard to the viewer's side, all masts tilted together, with the low rail awash and the slanted deck visibly flooded. Retain two small double-ended whaleboats on the left or center-left with distant tiny anonymous realistic crew seen from behind. Make the nearer whaleboat a little smaller to keep the crew tiny. Keep the bottom-right corner quiet open ocean without big breaking crests.

Carry over the late-afternoon clear natural lighting, natural deep blue Pacific swell, cinematic painterly realism, strong contrast and crisp silhouettes at 168 pixels wide. No whale anywhere above or under water. No writing, letters, numbers, logos, watermarks, borders, marked flags, modern objects, blood, wounds, distorted people or toy-like finish.
```

#### Lượt 3 (sửa từ ảnh lượt 2, bản chọn)

```text
Make a small final edit to the attached historical thumbnail illustration of a flooded 1820 Nantucket whaler. Produce one highest native quality 16:9 landscape PNG, ideally exact 16:9 at the pixel level.

Retain and reproduce the same three-masted dark wooden Essex with one muted ochre sheer stripe, strong heel, the low rail awash, flooded deck, full stern, bow and bowsprit in frame, two small foreground whaleboats with tiny anonymous naturally proportioned distant crew members, quiet bottom-right corner, strong subject contrast and cinematic painterly natural colors in clear late-afternoon Pacific light. Move the peak of the mast silhouette a little lower, toward 42–45% of the way down the canvas, with all three mastheads and canvas fully visible. Keep the existing clear rectangle of plain sky from the upper-left edge to 55% of canvas width and 40% of canvas height. Leave several canvas sails loosened and sagging in natural slack folds a little below their square yards, consistent with the ship listing and flooded. Canvas should not billow. Preserve the plausible spacing of the tall main mast between the fore and mizzen.

Show no whale or whale silhouette anywhere. No text, letters, numbers, logos, watermarks, flags with markings, modern objects, blood, wounds, distorted people, toy finish or plastic sheen. Crisp silhouettes readable at 168 pixels wide.
```

