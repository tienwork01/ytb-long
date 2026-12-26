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



## `a1-ship-whale-v2.png`

Bốn lượt tạo mới bằng `image_gen` tích hợp trong Codex, chỉ dùng prompt văn bản. Đã soát cả bốn ảnh ở 1672 × 941 px và ở chiều rộng 168 px. Chọn lượt 4. Cắt viền trái, phải và dưới để ra PNG **1648 × 927 px**, đúng 16:9, giữ nguyên tỷ lệ các chủ thể.

| Lượt | Kiểm giải phẫu | Kiểm bố cục |
|---|---|---|
| 1 | Mặt trái hướng phải. Đầu hộp lớn, hàm dưới hẹp, vây ngực hình mái chèo. Lỗ thở cong thấy rõ sát chóp trán nhưng vẽ quá lớn. Da xám có nếp dài và sẹo. Gù tròn và các u đuôi thấp, đuôi ngang có khía giữa. | Đủ ba cột và hai xuồng treo mạn. Cá voi lớn hơn thân gỗ rõ rệt, buồm và dây lấn vùng tiêu đề. |
| 2 | Mặt trái hướng phải, đầu hơi ngắn, hàm dưới hẹp và vây ngực nhỏ. Da nhăn có sẹo, gù và u đuôi tròn. Đuôi nhìn nghiêng theo phương ngang, khía giữa khó đọc. Không xác định được lỗ thở. | Bố cục thấp, tàu đủ ba cột và xuồng treo mạn. Cột chính và cột phía phải lấn vùng tiêu đề, đuôi vượt qua đuôi tàu. |
| 3 | Mặt trái hướng phải, đầu tù hình hộp, hàm dưới hẹp, vây ngực nhỏ. Da nhăn có sẹo. Gù thấp nhưng nằm quá gần giữa thân, có u đuôi. Đuôi ngang nhìn gần như cạnh mỏng, khó thấy khía. Lỗ thở đúng gần chóp trán nhưng thành hốc bầu dục lớn. | Đủ ba cột và hai xuồng treo mạn. Cột chính lấn vùng tiêu đề, cá voi dài hơn thân gỗ khoảng 17%. |
| 4 (chọn) | Mặt trái hướng phải, đầu hộp khoảng một phần ba chiều dài, hàm dưới rất hẹp và vây ngực nhỏ. Da xám nhăn có sẹo nhạt, không thấy vảy hay vân lưới. Hai thùy đuôi nằm ngang và thấy khía giữa. Có gù thấp tròn và dãy u nhỏ, nhưng gù nằm gần giữa thân hơn mốc hai phần ba tính từ đầu. Lỗ thở là một khe cong sát chóp trán phía nhìn thấy, hình chữ S chưa thật rõ. | Đủ hai chủ thể, ba cột buồm và hai xuồng treo mạn, trời trống ở góc trên phải và nước thoáng ở góc dưới trái. Đọc được cả hai chủ thể ở 168 px. Cá voi dài hơn thân gỗ khoảng 35–40% trên ảnh, chưa đạt tỷ lệ mong muốn. Không có chữ. |

### Prompt cho bốn lượt tạo mới

#### Lượt 1

```text
Create a NEW original 16:9 landscape PNG from this text brief alone, ideally exact 1920×1080 or 2048×1152. Text-free historical documentary thumbnail background, cinematic painterly realism, clear late-afternoon sunlight, natural deep blue-green Pacific swells. The main priority is unmistakably accurate adult sperm whale anatomy.

Layout: Low, near-broadside view, slightly elevated enough to see the surface plane and through clear water. Upper-right rectangle (x=50–100%, y=0–40%) is smooth uninterrupted blue sky. Horizon around y=73%. A modest early nineteenth-century Nantucket whaleship, Essex, in full wooden broadside profile facing right, horizontally centered, with stern around x=19% and wooden bow around x=80%. Exactly three separate square-rigged masts, warm cream canvas, dark weathered hull and a muted ochre stripe. All mastheads and rigging below y=41%, including the tallest mast in the middle. Complete ship and bowsprit inside the frame. Two double-ended whaleboats hang in profile from pairs of davits OUTBOARD of the near rail, visibly suspended alongside the hull. Open deck clear of boats. Bottom-left is calm open sea.

Directly below the ship and parallel to it is one adult bull sperm whale (Physeter macrocephalus), seen from its LEFT flank, its snout at the RIGHT and its tail to the LEFT. The whale's entire continuous silhouette is clear just at and beneath the surface, only its upper head and parts of the back breaking the water. Keep both tips inside the frame, with the whale approximately 95% of the projected length of the wooden hull. A shallow strip of clean blue water separates the dark silhouettes. Make the whale bold and immediately readable at 168 px width.

Anatomy from right to left: the almost vertical, blunt, softly squared forehead and massive box-shaped head occupy the front THIRD of the length. Put the single small curved S-shaped blowhole slit directly at the uppermost front corner near the viewer, within the first 3% of total body length measured from the rightmost point of the snout. Show a short, very narrow underslung lower jaw and a tiny low eye far back on the head, then a small oval paddle flipper. The back line stays nearly level into a very low, smoothly rounded, broad-backed mound two thirds of the way from the snout, then continues into a short row of subtle rounded knuckles toward the tail. That mound is a smooth rise of the body contour with no free edge, triangular projection or dorsal fin. Dark slate grey skin with deep, mainly lengthwise, irregular prune-like folds and a few separate pale healed scars. The open-ended wrinkles become smoother on the face. Matte mammalian skin with no repeated cells, scales, or crosshatch.

At the left end, the whale's paired triangular flukes lie flat in the HORIZONTAL plane of the sea, spread in depth toward and away from camera, like two flat hydrofoils. Show them foreshortened, with their thin edges nearly parallel to the horizon and a narrow glimpse of the top surface giving a small central V-shaped trailing notch. Both fluke tips are at the same height and depth relative to the flat sea surface. Absolutely no upper or lower lobe and no vertical fin anywhere. Keep water over the tail transparent so it is not lost to spray.

Natural color and strong silhouette contrast. No typography, letters, numbers, logos, watermark, marked flags, modern objects, blood, open wounds, other animals or fish traits.
```

#### Lượt 2

```text
Paint a fresh, text-free 16:9 marine oil illustration for an 1820 history documentary, composed as a WIDE ESTABLISHING SHOT with a large span of clear late-afternoon blue sky. The upper 42% is entirely empty smooth blue sky from left edge to right edge. Below that band, three complete masts and cream square sails rise from a whaler. The broadside ship and the whale are the SAME apparent length and are stacked one above the other, aligned at both ends: stern and flukes at about one-quarter of the frame width, wooden bow and blunt forehead at about four-fifths. Clean open ocean in the bottom-left corner. Both silhouettes strong at 168 px wide.

Two aligned subjects, open Pacific swell, sunlight from the right. The Essex is an early-19th-century Nantucket whaling ship with a weathered dark-wood hull and a muted ochre stripe. The bow and short bowsprit point right. Exactly three distinct square-rigged masts, tallest amidships, and fine taut rigging. All three mast tips remain below the empty sky band; put the tallest tip about halfway down the image and the waterline about three-quarters down. Two slender double-ended wooden whaleboats hang from curved davits on the outside of the ship, beside the hull with hanging ropes clearly visible, while the deck is clear of boats. Full ship from stern to bowsprit.

In the foreground just below, a single adult male sperm whale swims to the right in left side profile, level, just at and below the surface. View from a little above the waves. The intact whale is seen in natural transparent surface wash, no cutaway or aquarium waterline. A gap of water separates the full whale silhouette from the hull above. Its length from blunt nose to tail is just under the wooden hull length excluding the bowsprit. The massive, softly rectangular head takes up one third of its length. At the top left-front corner of its head, within a tiny distance of the rightmost end of its steep forehead, there is a single tiny low-contrast curved S-shaped nostril crease, seen obliquely as a shallow dark slit in the skin. It must look small, organic and anatomical. Under the block-shaped snout is a very narrow underslung lower jaw. A small low eye, a little oval blunt paddle at the shoulder, and a deep torso. The back meets a soft low rounded mound two thirds of the way from the brow, followed toward the tail by three small rounded knuckles. A smooth continuous back contour without an upright projection or a dorsal fin. Slate grey skin has deep irregular, predominantly parallel prune-like creases and scattered pale healed scars. Keep the dark skin supple and folds open-ended, with no mesh or scales.

Show the whale tail in a nearly edge-on view: a single thin, horizontal span of paired triangular flukes, both blades spread sideways just under the surface, with a slight glimpse of the top and a small central trailing notch. Both lobes lie on the same horizontal plane like the wings of a level glider. Zero tail parts stick up or down as a fish fin. Fit the whole tail on screen.

Cinematic painterly realism, beautifully lit natural colors, controlled detail and contrast. Clear sky without clouds, unobtrusive open ocean at the bottom left. No lettering or symbols, text, numbers, logos, watermark, flags with markings, modern items, blood, wounds, extra whales or fish anatomy.
```

#### Lượt 3

```text
Generate a new 16:9 landscape painting for a text-free YouTube thumbnail about the 1820 whaleship Essex. Use a very wide, low, distant side view, like a richly detailed historical marine painting. Keep a large quiet field of cloudless, smooth blue sky across the TOP HALF. The top-right quarter especially must be solid open sky, reserved for type to be added later. Place the tallest masthead at mid-height. The horizon is four-fifths down. Put the two subjects in a neat stack in the lower half, allowing a generous border of blue water to the left of both subjects. The ship's stern and the whale's flukes line up vertically, one fifth of the width in from the left; the ship's wooden bow and the whale's forehead also line up, one fifth of the width in from the right. The whale is just slightly shorter than the wooden hull. Keep all tips within the canvas. Preserve a quiet, plain bottom-left corner of water.

At the top of the stack is a right-facing three-masted 1820 wooden Nantucket whaleship in true broadside. Distinct period square-rigged ivory sails, short bowsprit and dark hull with a muted ochre stripe. Two small double-ended whaleboats hang outboard beside the near hull on curved davits with visibly suspended ropes. Below the hull, a band of dark blue water and then a single dark slate-grey adult sperm whale swimming parallel, its LEFT side visible, the forehead facing RIGHT. This is a long lens side view without foreground magnification. The sea is rippled Pacific swell, translucent in the foreground where the complete whale is visible just beneath it. A little of the head and back emerge. Clear warm late-afternoon light, natural color, cinematic painterly realism, strong enough value separation to read the two shapes at 168 pixels wide.

Accurate sperm whale silhouette: enormous blunt box-shaped head occupies the rightmost third of the mammal, with a nearly vertical forehead. At the foremost, upper, viewer-facing corner, just behind the rightmost edge of the forehead, clearly show its one small low curved S-shaped blowhole, an organic slit with wet dark edges at the extreme tip of the snout. The chin is a slim underslung lower jaw just beneath the giant squared head. A tiny low eye and one small oval paddle flipper further back. About two thirds from snout to tail is a broad, LOW, round hump smoothly merging into the body outline, no pointed bumps. Follow it with three very small rounded dorsal knuckles as the back tapers to the tail. The dark skin has sparse, pale healed scars and coarse loose irregular wrinkles like a prune. Use open-ended parallel creases in the skin, never overlapping cells, scales or a net.

Precise tail geometry: the flukes extend sideways across the flat plane of water, one towards the viewer and the other away, at the same height; mostly see them edge-on as a thin horizontal shelf, with their upper faces slightly visible in perspective. Both are broad tapered triangular blades with a small V notch at the trailing edge. Under no circumstances give the tail an upright shape, a high lobe or a low lobe. No dorsal fin on the back, and no shark or fish features. No text, letters, numbers, logos, watermark, marked flags, modern objects, blood, fresh wounds or extra whales.
```

#### Lượt 4 (bản chọn)

```text
Create one new original cinematic marine painting, a 16:9 PNG without any text, as a historical documentary thumbnail background. Compose it as two parallel, roughly equal-length broadside silhouettes stacked low in the frame. IMPORTANT GRAPHICAL PLACEMENT: a smooth open blue sky across the entire top forty percent. In particular the entire upper-right rectangle (right half of the frame down to 40% of the height) is bare blue sky. The horizon is three quarters of the way down. Main subject group shifted slightly LEFT of center. Think of an open ocean view with a lot of sky and two modest-sized subjects. The whale is no closer to the viewpoint than the difference of a few meters; use a distant telephoto side view so it is not magnified. The leftmost end of its tail lies under the stern; the rightmost forehead lies under the wooden bow. Both are fully visible with water margins. The whale's nose-to-tail length is a little shorter than the wooden hull's bow-to-stern length. Clear uncluttered open water in the lower left.

Upper silhouette: authentic early 19th-century Nantucket whaler Essex in complete broadside, bow pointing right, dark weathered wood, one muted ochre stripe, exactly three square-rigged masts of cream canvas, taut period rigging. Place the tops of the masts well below 40% from the top. The short bowsprit is visible end-to-end. Two small double-ended whaleboats hang by ropes from curved davits over the near side, physically outside the rail and in front of the hull.

Lower silhouette: a scientific reconstruction of one adult sperm whale (Physeter macrocephalus) in calm parallel swimming pose with head at the RIGHT, seen from its LEFT side in open Pacific swell. The water is transparent enough to see the entire body, with the head and back touching the surface. The distinctive blocky blunt head forms roughly the first third of the whale from the right. At the very top-front corner of its forehead, nearly at the snout edge, show a little flat S-curved nostril slit on the visible side. It looks like a subtle curved skin crease, not a raised ring. There is a tiny low eye far back on the head, a thin underslung lower jaw and a small blunt paddle flipper. Dark grey deeply wrinkled mammalian skin, folds mainly lengthwise like uneven furrows in a prune, with a few sparse pale scars. No scale texture or nets.

The dorsal contour of this species has a low smooth rounded bump at two thirds from the snout, followed by a row of tiny rounded tail-stock knuckles, no dorsal fin. At the far left, show the HORIZONTAL whale flukes in foreshortening. Both tapered triangular blades spread from the tail stock across the surface plane at the same depth, one pointing a little toward us and the other away. We see a slender flat shelf of dark fluke viewed slightly from above, with the notch visible at the center of the rear edge. There is no upright tail and nothing above or below the shelf.

Clear late-afternoon natural sunlight, blue-green Pacific swell, painterly realism, natural colors, strongly legible forms at 168 px width. Avoid type, letters, numerals, signatures, logos, watermarks, marked flags, modern items, blood, open wounds, extra whales and fish features.
```



## `a1-ship-whale-v3.png`

Thử bốn lượt bằng `image_gen` tích hợp. Chọn lượt 4 vì đây là lượt duy nhất vừa nằm trong ngưỡng 5% vừa thể hiện đủ các đặc điểm giải phẫu yêu cầu. Cắt 12 px ở mỗi mép trái, phải và 14 px ở mép dưới, giữ nguyên tỷ lệ và số đo của hai chủ thể. PNG cuối **1648 × 927 px** (đúng 16:9), **2.554.306 byte**.

Đo trên ảnh gốc 1672 × 941 px. Mỗi chiều dài là chênh lệch tọa độ x giữa hai đầu hình thể: mép gỗ đuôi tàu đến đầu mũi gỗ (bỏ sào mũi), và đầu ngoài của thùy đuôi đến điểm ngoài cùng của mõm. Tọa độ được đọc theo mép nhìn thấy, xấp xỉ tới pixel. Sai lệch là (chiều dài cá voi / chiều dài thân gỗ − 1) × 100%, làm tròn đến 0,1%.

| Lượt | Thân gỗ (x; chiều dài) | Cá voi (x; chiều dài) | Sai lệch | Kết quả kiểm |
|---|---:|---:|---:|---|
| 1 | 235–1074; 839 px | 242–1034; 792 px | −5,6% | Giữ được bố cục, hướng bơi, da nhăn và đuôi ngang. Lưng gần phẳng, khó xác định gù ở hai phần ba. Thấy khe thở sát chóp nhưng hai nét cong chưa rõ. |
| 2 | 233–1074; 841 px | 232–1035; 803 px | −4,5% | Đạt sai số chiều dài và giữ được bố cục. Gù quá mờ để xác định vị trí, khe thở cong một nét. Mõm lùi 39 px so với mép trước mũi gỗ. |
| 3 | 139–1107; 968 px | 13–1091; 1078 px | +11,4% | Gù thấp rõ, khoảng 56% chiều dài tính từ mõm. Lỗ thở lùi và hàm dưới khó thấy. Vị trí đuôi và kích thước cá voi tạo cảm giác tiền cảnh, buồm lấn vùng trời dành cho tiêu đề. |
| 4 (chọn) | 233–1074; 841 px | 232–1032; 800 px | −4,9% | Cá voi ngay sát mạn, đầu hướng phải, thấy sườn trái, đầu hộp, mắt thấp, hàm dưới mảnh và vây ngực hình mái chèo. Da xám nhăn có sẹo nhạt. Gù tròn thấp ở khoảng x=500 (khoảng 67% từ mõm), theo sau là các u nhỏ, không có vây lưng. Hai thùy đuôi ngang có khía giữa. Lỗ thở là khe nhỏ uốn chữ S sát đầu trên bên trái của mõm. Ba cột buồm, hai xuồng treo mạn, trời trên phải và nước dưới trái đều đúng bố cục. Không chữ. |

Ở ảnh cuối, mép gỗ đuôi tàu và chóp thùy đuôi ở x=221 và x=220. Mép trước mũi gỗ ở x=1062, mõm ở x=1020, tức còn lùi **42 px**. Mõm gần thẳng dưới chân mũi tàu ở mặt nước, nhưng lệch so với mép trước cùng của phần gỗ dùng để đo chiều dài.

### Prompt từng lượt

#### Lượt 1 (sửa v2)

```text
Edit the attached reference painting into OG18 thumbnail background v3. Create one 16:9 landscape PNG, preferably exact 16:9. Preserve the warm late-afternoon painterly realism, clear blue-green open Pacific, low composition, uncluttered bottom-left water, and completely plain sky over the upper-right rectangle (rightmost 50% of width, top 40% of height). Preserve the full 1820 Essex, dark timber and one muted ochre stripe, three cream square-rigged masts and two small double-ended whaleboats hanging visibly from curved davits outside the near rail. Keep the ship close to its reference position and size.

Make an exact visual length comparison. Use a distant true broadside view with both subjects parallel, side by side at the same distance from the camera and together at the waterline. Reduce the whale's overall size by about 28% compared to the reference and place it just alongside the hull. The whale is not in the near foreground. At x=14% of the canvas put BOTH the sternpost and the outermost fluke tip, vertically aligned. At x=64% put BOTH the forward end of the wooden stem where the bowsprit begins and the extreme front of the whale's forehead, vertically aligned. The bowsprit alone projects right past the forehead. These are hard silhouette boundaries, with equal horizontal spans for the timber hull and the whale, within 5 percent. Leave only a narrow strip of calm water visually separating their silhouettes. Keep the whole animal visible at and just under the surface. No labels or drawn alignment marks.

Preserve adult sperm-whale anatomy. It swims RIGHT and shows its LEFT flank. The first third from the right is a huge blunt squared head with a nearly vertical forehead. Put its single small flattened S-shaped blowhole directly at the top front tip of the head on the viewer-facing left side, readable as an organic S-curve slit. Keep the tiny low eye far back on the head, very thin underslung lower jaw and one small blunt paddle flipper. Put the crown of the low rounded back hump about two-thirds of the way from snout to flukes, at x=31% of the canvas in this layout, with a long comparatively flat back ahead of it and a short sequence of subtle round tail-stock knuckles after it. No dorsal fin. Dark gray mammalian skin with irregular lengthwise wrinkles and a few pale healed scars, free of scales or mesh. Both broad tapered triangular flukes lie horizontally in the plane of the water like two glider blades, with their upper surface slightly visible, the near and far blades at the same height and a small central notch in the trailing edge. No vertical tail.

Keep the painting natural, legible and text-free. No type, numbers, marks, logos, signatures, watermarks, marked flags, modern objects, blood, open wounds or other whales.
```

#### Lượt 2 (sửa kết quả lượt 1)

```text
Make a focused edit of this 16:9 text-free OG18 reference painting. Keep the three-masted 1820 Essex, both whaleboats hanging from curved outboard davits, late-afternoon painterly light, blue-green sea, lower-half composition, plain sky in the upper-right 50% by 40%, and open water in the bottom-left. Keep the ship and whale closely abreast on a common waterline, in a long-lens broadside view with negligible scale difference from depth. Keep the narrow strip of water separating them. Deliver one exact 16:9 PNG if possible.

Improve the comparison by making the two silhouettes share their endpoints. The aftmost edge of the wooden stern is at reference x=235 and the forward edge of the structural wooden bow immediately below the bowsprit is at x=1075 on the 1672-pixel-wide reference. Put the whale's outermost fluke at x=235 and the foremost edge of its blunt vertical forehead at x=1075. The bowsprit still extends beyond both hull and whale. Preserve the complete visible whale at the surface, moving just its endpoints a little to align. Give the body credible deep adult sperm-whale proportions, with a head filling the rightmost third and the body mostly seen through a little surface wash. We see its LEFT flank and the head points RIGHT.

Give the whale a distinct, low, broad, smooth rounded hump high point at x=515 (two thirds of its length back from its snout), well left of the middle of the body. This is a gentle broad rise of the body itself, with a smooth long back forward of it and three clearly smaller rounded tail-stock knuckles aft of it. Render the actual skin contour, with clean separation from waves, so the hump can be located. No dorsal fin, pointed hump or separate flap. Keep the skin slate-gray, wrinkled in open-ended, mainly longitudinal folds and sparsely marked with pale healed scars. Preserve the enormous box-shaped blunt head, very narrow underslung jaw, little low eye and small blunt paddle flipper. At the uppermost viewer-facing LEFT front tip of the head, make its single small blowhole clearly legible as a shallow narrow S with two gentle opposing curves, aligned flat into the skin. Maintain two wide triangular flukes spreading toward and away from us on the same horizontal plane, with a visible central trailing notch and a slight glimpse of their upper faces. No text or marks of any kind.
```

#### Lượt 3 (tạo mới bằng prompt văn bản)

```text
Paint one original 16:9 historical marine image for a text-free documentary thumbnail, with clear late-afternoon light and the natural blue and cream palette of a detailed realist oil painting. The purpose is a precise visual size comparison. The two complete broadside silhouettes are centered slightly left and arranged in the bottom half, the wooden Essex and one sperm whale swimming exactly abreast. Draw them with a distant long lens from slightly above water level, almost orthographic, so both are at the same effective distance. Waterline at about 75% of image height. Two fixed shared vertical axes govern the composition: x=15% contains the aftmost timber of the stern and the whale's outermost fluke tip; x=66% contains the foremost timber of the stem and the whale's foremost snout. Both silhouettes fill exactly this width and neither extends outside it; the bowsprit is the sole exception. This should read like two subjects traced over the same invisible measuring line, but rendered in living ocean, without any drawn measurement marks. A slim band of blue sea separates the submerged visible whale from the hull above. Keep the top right half of the picture entirely plain blue sky down to 40% of frame height. Keep the bottom-left uncluttered blue-green ocean.

The Essex above is a weathered dark timber 1820 Nantucket whaleship headed right. Its silhouette has three separate period square-rigged masts with cream canvas, taut fine rigging, one muted ochre sheer stripe and a short period bowsprit extending past the right guide. Two small double-ended whaleboats hang visibly by ropes from curved outboard davits beside the near side. Keep the complete ship in frame and its rig out of the text-safe sky.

The whale below is a robust adult sperm whale in straight LEFT side profile facing RIGHT. The silhouette reads from the left as a flat horizontal set of flukes with two tapered blades and central V-notch, a narrow tail stalk, three subtle rounded dorsal knuckles, then a low, smooth rounded hump centered at x=32% of the full image (two thirds of its body length from its snout). Let a broad but low rise in the skin outline clearly define this hump against the open water. A long smooth level back extends from the hump to the huge block-shaped head occupying the rightmost third; the near-vertical forehead ends at the right guide at x=66%. The single small S-shaped blowhole is a double-curved slit on the visible left side at the uppermost front tip of the forehead. Keep the tiny low eye behind the head, the very narrow underslung lower jaw and a small blunt paddle-shaped flipper. Give the natural dark gray mammalian skin irregular open-ended, mainly lengthwise wrinkles and a few light healed scars. The whale has no dorsal fin. The two fluke blades extend toward and away from us at the same height in the horizontal plane of the sea. Show a narrow view of their top surface and the central notch, without upright lobes.

Keep the forehead and back at the surface and the full silhouette visible in translucent surface wash. Crisp subjects, clear calm atmosphere, plain sky at upper right, uncluttered water in the lower-left. No writing, numbers, lettering, logos, marks, signature, scales, modern objects, blood, wounds or extra animals.
```

#### Lượt 4 (sửa kết quả lượt 2, tham chiếu hình gù từ lượt 3)

```text
Edit image 1, the wide blue-sky painting. Image 2 is reference ONLY for the whale's rounded hump shape. Keep image 1's frame, ocean, late-afternoon light, style, ship, sails, suspended double-ended whaleboats and sea level. Keep the large absolutely plain upper-right sky rectangle (rightmost 50% from the top through 40% of height) and uncluttered bottom-left water. Keep the ship low just as in image 1, not zoomed in. Export one text-free 16:9 landscape PNG, exact aspect ratio if possible.

Make three precise changes to the whale in image 1. First, extend its snout a small amount horizontally to the right until its flat forehead is vertically aligned with the extreme front edge of the real wooden stem under the bowsprit, around x=1070 of 1672. Leave the tail tip exactly where it is, directly beneath the back of the stern. The entire whale and the wooden hull must be the same horizontal length. Exclude the bowsprit when matching the two silhouettes. Keep the whale swimming right alongside the ship, in the same depth plane relative to the camera. Keep it low at the water surface, viewed from its LEFT side with head to the RIGHT and only a slim band of blue separating the shapes.

Second, give the whale a visible low, smoothly rounded hump in the skin contour toward the tail, around x=510 of 1672, two thirds of the length from the snout. Refer to the shape of the broad round crest at the left third of the whale in image 2. In image 1 the hump should be a distinct gentle 12-pixel rise of dark skin above the adjacent back, clearly separated from any white water and from the hull, with a short row of smaller round tail-stock knuckles leading leftward from its shoulder toward the flukes. Its crown belongs well to the LEFT of the whale's midpoint. Preserve the continuous skin silhouette and keep a long smooth back from the hump to the head. No dorsal fin.

Third, make the little left-front blowhole slit visibly S-shaped: one fine double curve with two opposing bends, set flat in the skin on the upper forward LEFT corner immediately beside the foremost edge of the snout. Preserve the huge softly box-shaped head occupying about one third of the whale, the near-vertical forehead, very narrow underslung jaw, tiny low eye, small paddle flipper, natural deep mostly longitudinal wrinkles and light healed scars. Keep both broad triangular flukes in a single horizontal plane at the same depth with the central notch visible and a narrow view of their top faces. Keep a little clean water between the two silhouettes. No text, markings, credits, scale bars, logos, signatures, watermark, modern gear, blood, wounds or other animals.
```
