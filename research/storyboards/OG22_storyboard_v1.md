# OG22 – Bảng cảnh v1: Could Anything Get Bigger Than a Blue Whale?

Lập ngày 23/12/2026 từ [kịch bản v1](../scripts/OG22_script_v1.md) đã duyệt. Đây là kế hoạch trên giấy: chưa dựng, chưa thu giọng, chưa tải ảnh hay cảnh quay nào.

## Tóm tắt

- **80 cảnh, khoảng 12:51**, gồm quãng nghỉ. Mốc tính theo 150 từ/phút; khi có bản thu phải tính lại theo khung hình, gồm quãng đệm đầu và cuối cảnh.
- Đã đối chiếu bằng code: 1888 từ lời đọc đều nằm trong đúng một cảnh.
- **Theo thời lượng:** đồ họa 2D 61%, 3D 24%, ảnh và cảnh quay thật 9%, trang và hình từ tài liệu gốc 5%.
- **Được dùng tranh và clip AI** theo danh sách `OG22_generated_assets_plan.md` (người dùng duyệt 24/12/2026). Nhãn trên hình: ILLUSTRATION hoặc RECONSTRUCTION, không ghi nhãn AI; khai báo khi đăng.
- **Cảnh quay thật:** có khoảng 65 giây cá voi xanh sống của NOAA Fisheries, public domain, không phải xin phép. Đều quay từ xa trên mặt nước; chưa có cảnh cú đớp thật, nên cú đớp dùng ảnh tĩnh và 3D.

## Luật hình ảnh

| Kiểu | Nghĩa |
|---|---|
| Tô đặc | Con vật hoặc phần xương có thật, có số đo |
| Nét đứt | Ước tính, hoặc phép tưởng tượng (mọi con trên 108 ft) |
| Thước có tên nguồn | Mỗi số đo tranh cãi luôn đi kèm người đưa ra số đó |

- Mọi con vật đứng trên **cùng một thước**; ft và US tons trước, đơn vị mét nhỏ hơn.
- Thân cá voi không đổi cỡ khi chỉ thước hoặc cân thay đổi. Đây là mô típ của cả tập.
- Tấm lọc so theo **diện tích** ×1,6, ngụm nước so theo **thể tích** ×2,5; không vẽ thành chiều dài.
- Mọi cảnh 3D phải có nhãn trong `shots[].note`, đúng chữ xưởng yêu cầu: cảnh Panama ghi **RECONSTRUCTION**; giải phẫu, cú đớp, lặn và krill ghi **ILLUSTRATION**. Cảnh krill ghi thêm "density not to scale". Nhịp tim có nhãn **SIMULATED · SPED UP**.
- **Mọi** ảnh, cảnh quay và trang tài liệu có dòng ghi công trên hình suốt thời gian hiện, kể cả public domain và CC0; lấy đúng tác giả và quyền từ sổ quyền. Với tư liệu CC BY (R12, R13, R14), phần mô tả video ghi thêm nguồn, đường dẫn giấy phép và thay đổi đã làm.
- Ảnh cũ ghi đúng nơi và năm của chính ảnh đó. Không để người xem tưởng là ảnh vụ cá voi 1921.
- Không máu, không cảnh mổ, không chân dung nhà khoa học, không ảnh tư liệu giả.
- Ảnh và cảnh quay thật nằm **dưới** đồ họa (`shots`), không phủ lên (`clips`), và luôn chừa vùng nền tối cho chữ. Không đặt thước cạnh cá thể trong ảnh.
- Chữ chính tối đa khoảng 6 từ, trừ khi phải nêu nguồn; không lặp nguyên câu lời thoại. Nhãn nguồn dùng cỡ nhỏ.

## Bảng cảnh

**Loại:** 2D = Remotion; 3D = Blender; R = ảnh hoặc cảnh quay thật; SRC = trang, hình trong tài liệu gốc.

### 0. Hook

**Âm thanh:** Dưới nước, gần như im; một nhịp trầm mỗi lần đường viền phình.

| Cảnh | Bắt đầu | Dài | Loại | Lời bắt đầu bằng | Hình | Chữ trên màn hình | Tài sản |
|---|---:|---:|---|---|---|---|---|
| 0-01 | 0:00 | 7 s | R | Take the biggest animal we know… | Ảnh thật cá voi xanh nhìn từ trên cao, **cắt lấy con phía dưới** vì ảnh gốc có hai con; máy đẩy chậm. Ghi công: Jess Morten/NOAA · Public domain. Sau đó chuyển sang đường viền đồ họa có mốc 90 ft trên nền riêng, không đặt thước cạnh con trong ảnh | ~90 FT · SIZE REFERENCE | R2, B5 |
| 0-02 | 0:07 | 6 s | 3D | Now make it bigger. A hundred… | **Cảnh chủ lực.** Cá voi 3D nằm ngang trên thước, thân giữ nguyên 90 ft. Đường viền nét đứt phình theo từng số, dừng ở 150 (thumbnail đã chọn ghi 105 FT, không trùng cảnh này) | 100 → 110 → 150 FT? | B1, B2 |
| 0-03 | 0:13 | 6 s | 3D | At some point, something has to… | Nhìn xuyên thân: tim, phổi, miệng sáng lần lượt đúng từng câu hỏi | HEART? LUNGS? MOUTH? | B1 |
| 0-04 | 0:19 | 11 s | 3D | In 1921, a whale turned up… | Bến cảng tối; cẩu **nổi** ghé sát cầu cảng, cáp căng cứng rồi rung, nước tràn khỏi lưng cá voi. Cắt đúng lúc cáp rung; không có cảnh gãy đổ | 1921 · 75-TON CRANE | B3 |
| 0-05 | 0:30 | 9 s | 2D | So was that the limit? Or… | Đường viền 150 ft đứng im rồi tờ lịch lật ngang qua, che nó. Tên tập | COULD ANYTHING GET BIGGER? | B2, B8 |

### 1. The Whale They Couldn't Lift

**Âm thanh:** Tiếng cáp, nước, còi tàu xa. Không nhạc hài; để chi tiết tự buồn cười.

| Cảnh | Bắt đầu | Dài | Loại | Lời bắt đầu bằng | Hình | Chữ trên màn hình | Tài sản |
|---|---:|---:|---|---|---|---|---|
| 1-01 | 0:39 | 17 s | 3D | It started with what looked like… | Biển lờ mờ trước bình minh nhìn từ buồng lái; một khối dài, thấp trên mặt nước. Không cho thấy đó là cá voi | CEDAR BRANCH CAPTAIN: "ABOUT 120 FT" | B3 |
| 1-02 | 0:56 | 5 s | SRC | The canal's own magazine told the… | Thẻ nguồn tự thiết kế: tên tạp chí, ngày 3/8/1962. Dùng trang 17 thật (tiêu đề "Thar She Blows" và tranh vui) chỉ khi đã chốt quyền tranh | THE PANAMA CANAL REVIEW, 1962 | B13, R7 |
| 1-03 | 1:01 | 5 s | 2D | The wreck swam into the harbor.… | Bản đồ Cristobal vẽ mới: vệt đi qua đê chắn sóng, đổi hướng ngay trước con tàu, **không chạm**, rồi dừng ở chỗ cạn | CRISTOBAL HARBOR | B9 |
| 1-04 | 1:06 | 6 s | 2D | Then it ran aground, and people… | Tiếp bản đồ của 1-03: vệt đi dừng ở chỗ cạn; các chấm người tụ dày quanh đó, không vẽ hành trình. Nhãn nhỏ: ILLUSTRATION | SPECTATORS ARRIVED IN DROVES | B9 |
| 1-05 | 1:12 | 9 s | 3D | The canal had a man whose… | Thước dây chạy dọc cá voi mắc cạn; con số chạy theo rồi khựng lại | 104.97 FT · CANAL OFFICIAL | B3, B5 |
| 1-06 | 1:21 | 9 s | 3D | It was killed with machine-gun fire… | Không cảnh bắn, không máu. Dây kéo căng, cá voi áp vào cầu cảng, ba toa xe trống chờ | 3 RAILROAD CARS | B3 |
| 1-07 | 1:30 | 5 s | 3D | They tried all day to lift… | Bóng nắng quét qua cầu cảng cho thấy cả ngày trôi; cáp căng rồi chùng; ba toa xe vẫn trống | ALL DAY | B3 |
| 1-08 | 1:35 | 7 s | 2D | So a tug dragged the body… | Trở lại bản đồ: tàu kéo ra khơi. Biểu tượng hai thủy phi cơ đứng cạnh tờ lệnh, không vẽ đường bay hay vụ nổ | ORDERED TO BOMB IT | B9 |
| 1-09 | 1:42 | 11 s | 3D | A few days later, it was… | Bãi biển vắng, khối dài nằm xa. Mặt nạ phòng độc cận cảnh. Dừng 1 giây cho câu hài | 10 MILES UP THE COAST | B3 |
| 1-10 | 1:53 | 18 s | SRC | Now, a scientific paper from 1923… | Trang bài báo thật năm 1923; hai cột có tên tài liệu, hiện dần: súng máy ✓ cần cẩu ✓ ngày tháng ✗. Tiêu đề cột: "LOOKS LIKE THE SAME STORY" | NOV 1921 · JAN 1922 | R6 |
| 1-11 | 2:11 | 7 s | 2D | That's a seven-foot gap, on an… | Hai thước chồng nhau trên cùng một thân; phần chênh sáng lên. Hai nhãn thành hai dòng ở vùng nền tối phía trên | 104.97 FT · CANAL OFFICIAL / 98 FT · REPORTED BY HARMER | B2, B5 |
| 1-12 | 2:18 | 11 s | 3D | If we want to know what… | Cá voi mờ dần, chỉ còn một đốt xương sáng lên ở cổ | ONE CLUE | B1, B4 |

### 2. One Neck Bone

**Âm thanh:** Tiếng gõ nhẹ theo từng đốt xương.

| Cảnh | Bắt đầu | Dài | Loại | Lời bắt đầu bằng | Hình | Chữ trên màn hình | Tài sản |
|---|---:|---:|---|---|---|---|---|
| 2-01 | 2:29 | 6 s | SRC | Some of the whale's neck bones… | **Cảnh chủ lực.** Hình thật của chính đốt sống Panama in năm 1923, bản cận. Shot kế: cả trang giấy đặt sẵn trên nền tối 16:9, để không bị cắt đầu và chân trang | THE ACTUAL PANAMA BONE | R6 |
| 2-02 | 2:35 | 11 s | 3D | One of them, the second bone… | Đốt xương dựng theo hình 1923, xoay chậm; một bóng người 5 ft 4 in đứng cạnh để thấy cỡ | 4 FT 7¼ IN | B4 |
| 2-03 | 2:46 | 22 s | 2D | Harmer wanted to know if ninety-eight… | Con New Jersey 66 ft 2 in và **một** đốt trục của nó; đúng đốt đó lặp lại 22 lần theo bề rộng cho tới hết thân, có tiếng gõ nhẹ. Không gợi ý con vật có 22 đốt sống | 22 × ONE BONE'S WIDTH | B2, B4 |
| 2-04 | 3:08 | 7 s | 2D | Do the same with the Panama… | Đốt Panama nhân 22, thân mọc ra bằng nét đứt | ~101 FT · HARMER'S BONE ESTIMATE | B2, B4 |
| 2-05 | 3:15 | 10 s | R | Then he tried the trick on… | **Bộ xương thật "Hope" ở London**: con Wexford trong bài của Harmer, nay vẫn treo ở bảo tàng. Sau đó chuyển sang thẻ đồ họa riêng với hai số: 82 FT · RECORDED BODY LENGTH và 81 FT 7 IN · ESTIMATE FROM AXIS WIDTH | THE IRISH WHALE · STILL ON DISPLAY | R5, B5 |
| 2-06 | 3:25 | 17 s | 2D | So Harmer took his hundred and… | Một đốt đặc giữa thân toàn nét đứt; đường viền nhích ngắn và dài quanh 101 mà không ghi số mới | PROPORTIONS VARY | B2, B4 |
| 2-07 | 3:42 | 8 s | 2D | So now we have three numbers… | Cả ba thước có mặt từ đầu cảnh ở độ sáng thấp, nhãn đủ nguồn; mỗi thước sáng lên theo lời. Giữ thêm 1 giây sau con số cuối | 104.97 FT · CANAL OFFICIAL / ~101 FT · HARMER'S BONE ESTIMATE / 98 FT · REPORTED BY HARMER | B5 |
| 2-08 | 3:50 | 14 s | 2D | And it wasn't the only giant… | 88 dấu đếm **bằng nhau**, nhãn gắn thẳng vào cụm: 88 RECORDS ABOVE ~98 FT. Mốc dài nhất nối với chính cụm đó. Nhãn nhỏ: WHALING RECORDS 1916–1949. Không giả ảnh sổ cũ | LONGEST LISTED: ~108 FT | B5 |
| 2-09 | 4:04 | 9 s | R | Those numbers came from an industry… | Ảnh bối cảnh một trạm săn khác, cắt bỏ phần lột mỡ, phủ tối; chuyển sang thước dây. Nhãn không gắn ảnh với bộ hồ sơ vừa nêu | PROBABLY AKUTAN, ALASKA · CA. 1915 | R10 |

### 3. 785 Whales

**Âm thanh:** Nhịp đều, **tắt hẳn 2 giây** sau "a hundred".

| Cảnh | Bắt đầu | Dài | Loại | Lời bắt đầu bằng | Hình | Chữ trên màn hình | Tài sản |
|---|---:|---:|---|---|---|---|---|
| 3-01 | 4:13 | 15 s | 2D | In 1925, a team of British… | Bản đồ hai điểm: Nam Georgia và Nam Phi; 785 chấm đổ xuống | 785 BLUE WHALES | B9, B5 |
| 3-02 | 4:28 | 8 s | 2D | The longest one was ninety-three feet,… | 785 dấu đếm giữ thành một cụm **ngoài** trục, không gợi phân bố. Một dấu rời cụm, đặt ở đúng mốc 93 ft 6 in, dừng trước vạch 100; nhãn nhỏ SPECIMEN NO. 667 nằm ngoài trục. **Tắt nhạc 2 giây** sau "a hundred" | 93 FT 6 IN · SNOUT TO NOTCH | B5 |
| 3-03 | 4:36 | 12 s | 2D | And when the team looked at… | Năm thẻ "100 FT OR MORE" nằm ngoài trục, chuyển nét đứt | 5 RECORDS QUESTIONED | B5 |
| 3-04 | 4:48 | 10 s | 2D | So that's it. The hundred-foot whale… | Dấu bác bỏ gần đóng xuống thì dừng giữa chừng ở "Except" | A FISH STORY? | B5 |
| 3-05 | 4:58 | 17 s | 3D | They measured from the tip of… | **Cảnh chủ lực.** Thước dây kéo từ mõm tới khe đuôi; máy bay sát đầu để thấy hàm dưới thò ra, rồi tới chóp đuôi | SNOUT → NOTCH | B1, B5 |
| 3-06 | 5:15 | 6 s | 2D | Count those, they wrote, and a… | Hai đầu thước kéo thêm ra, không ghi độ dài phần thêm vì nguồn không cho số từng con | "NOT AT ALL AN IMPROBABLE LENGTH" | B2, B5 |
| 3-07 | 5:21 | 5 s | 2D | The whale doesn't get any bigger.… | Cùng một thân, hai thước; thân đứng im tuyệt đối trong khi thước đổi | SAME WHALE. NEW TAPE. | B2, B5 |
| 3-08 | 5:26 | 4 s | 3D | And we don't know exactly where… | Trở lại Cristobal: thước dây mờ hai đầu, có dấu hỏi | WHERE WAS THE TAPE? | B3, B5 |
| 3-09 | 5:30 | 9 s | 2D | Now, they only saw a fraction… | 785 chấm là một góc nhỏ của khung lớn không ghi số | A FRACTION OF THE CATCH | B5 |
| 3-10 | 5:39 | 12 s | 2D | But a 2025 study cites a… | Hai nhóm hồ sơ đặt cạnh nhau: có nhà sinh học, không có nhà sinh học. Không vẽ chuỗi trước–sau và không ghi số con. Nhãn nhỏ: TREVOR BRANCH · PERSONAL COMMUNICATION | BIOLOGISTS ON BOARD | B5 |
| 3-11 | 5:51 | 12 s | R | So around a hundred feet, the… | **Cảnh quay thật** cá voi xanh lặn xuống (R15, khoảng 4:56–5:01). Nền đồ họa là shot kế tiếp, R15 còn chuyển động 0,3 giây khi chuyển; đường nét đứt nhòe ở mốc 100 và chữ chỉ hiện khi cảnh thật đã khuất. Ghi công: NOAA Fisheries · Public domain | ~100 FT: SHAKY | R15, B2 |

### 4. The Challengers

**Âm thanh:** Nhanh và gọn; tiếng kim cân.

| Cảnh | Bắt đầu | Dài | Loại | Lời bắt đầu bằng | Hình | Chữ trên màn hình | Tài sản |
|---|---:|---:|---|---|---|---|---|
| 4-01 | 6:03 | 2 s | 2D | People have nominated a few.… | Hai bóng nét đứt tiến vào cạnh cá voi xanh | THE CHALLENGERS | B2, B10 |
| 4-02 | 6:05 | 8 s | SRC | There's Ichthyotitan, a marine reptile that… | Ảnh thật các mảnh xương hàm, chỉ lấy ô A; nhãn nhỏ OUTLINE: RECONSTRUCTED giữ suốt cảnh vì viền ước dựng nằm trong ô này. Ghi công: Lomax et al. 2024 · CC BY 4.0 | ABOUT 200 MILLION YEARS AGO | R13 |
| 4-03 | 6:13 | 12 s | 2D | Scale those up, and you get… | Mảnh hàm đặc nằm trong thân 82 ft toàn nét đứt; đốt Panama hiện mờ ở góc để nhắc lại | ~82 FT · ESTIMATE | B10, B4 |
| 4-04 | 6:25 | 17 s | 2D | Then there's Perucetus, an ancient whale… | Bóng Perucetus nét đứt trên cân, nhãn ESTIMATE. Kim vọt lên một **dải**, đầu trên vượt cá voi xanh | 2023 ESTIMATE: UP TO 375 US TONS | B10 |
| 4-05 | 6:42 | 9 s | 2D | About seven months later, a second… | Thân đứng im, chỉ kim tụt xuống và dừng trong một **dải** 66–77 US tons, nhãn 2024 ESTIMATE: đúng mô típ "thước đổi, con vật không đổi" | ~70 US TONS · IF 56 FT LONG | B10 |
| 4-06 | 6:51 | 10 s | 2D | For comparison, one eighty-nine-foot blue whale… | Cá voi xanh lên cân theo từng khối, không cảnh mổ; kim dừng | 150+ US TONS · WEIGHED IN PIECES | B2, B10 |
| 4-07 | 7:01 | 12 s | R | So on weight, nothing we know… | **Cảnh quay thật** cá voi xanh nổi lên thở (R15, khoảng 4:26,4–4:32, mở đúng lúc cột hơi nước rõ nhất), im tiếng đồ họa. Ghi công: NOAA Fisheries · Public domain. Shot kế tiếp, vào khi R15 còn chuyển động: ba bóng của chương đứng cạnh nhau, chỉ cá voi xanh sáng | A LIVING SPECIES | R15, B2, B10 |
| 4-08 | 7:13 | 3 s | 2D | So what's in the way of… | Đường viền 150 ft trở lại với tim, phổi, miệng | WHAT STOPS IT? | B2 |

### 5. The Gulp

**Âm thanh:** Nước dồn, rồi nhỏ dần tới hai nhịp tim mô phỏng.

| Cảnh | Bắt đầu | Dài | Loại | Lời bắt đầu bằng | Hình | Chữ trên màn hình | Tài sản |
|---|---:|---:|---|---|---|---|---|
| 5-01 | 7:16 | 6 s | SRC | Start with the mouth, because the… | Bốn ô e → k → f → l của **Hình 2** trong bài nghiên cứu, đặt sẵn trên một nền 16:9; sáng lần lượt theo thời gian rồi giữ cả dãy. Mỗi ô cao khoảng 500 px nên không phóng kín màn; không giả làm video. Nhãn: Torres et al. · Fig. 2 · CC BY 4.0 | REAL BLUE WHALE · 2020 STUDY | R14 |
| 5-02 | 7:22 | 5 s | 3D | It speeds up, opens its jaws,… | **Cảnh khó nhất tập.** Cú đớp nhìn ngang: miệng mở, rãnh họng căng, túi phồng | THE GULP | B1, B6 |
| 5-03 | 7:27 | 9 s | 2D | In a few seconds, the biggest… | Hai khối cùng cỡ: thân và nước; khối nước nhỉnh hơn một chút ở "more" | WATER ≈ WHOLE BODY VOLUME | B6 |
| 5-04 | 7:36 | 7 s | 3D | Then the whale has to push… | Nước đẩy qua tấm sừng, krill ở lại (nhãn ILLUSTRATION, hết cùng cảnh dựng); cắt sang tấm sừng thật, **chỉ lấy tấm sẫm màu**; ảnh gốc còn lọ mẫu và tấm sừng nhạt của mẫu khác | BALEEN | B6, R11 |
| 5-05 | 7:43 | 9 s | 2D | In 2012, a team led by… | Mô hình lưới dây của cú đớp; vạch ngang hiện lên cùng nhãn AEROBIC BENCHMARK · LAND MAMMALS ngay từ đầu | POTVIN 2012 MODEL | B6 |
| 5-06 | 7:52 | 20 s | 2D | For part of the time an… | Thanh công suất con 89 ft vượt vạch; sau đó tụt về và thanh hồi phục chạy. Giữ nhãn POTVIN 2012 MODEL và AEROBIC BENCHMARK · LAND MAMMALS | 89 FT: ~20% OVER | B6 |
| 5-07 | 8:12 | 12 s | 2D | Now stretch the whale to a… | Con 108 ft, nhãn SIMULATED: thanh vượt rất xa, thanh hồi phục dài hơn (không ghi số giây). Giữ hai nhãn như 5-06 | 108 FT: 80%+ OVER | B2, B6 |
| 5-08 | 8:24 | 11 s | 2D | It's a model, and its idea… | Nhãn của vạch được phóng lớn; bóng thú trên cạn hiện sau vạch | BENCHMARK FROM LAND MAMMALS | B6 |
| 5-09 | 8:35 | 10 s | R | And then there's the strainer. As… | Tấm sừng cá voi xanh thật: máy đi thẳng vào mép sợi lọc, khung khác hẳn 5-04 | THE STRAINER | R11 |
| 5-10 | 8:45 | 18 s | 2D | If that pattern holds, take our… | **Cảnh chủ lực.** Hai con 89 và 115 ft; ngụm nước theo thể tích ×2,5, tấm lọc theo diện tích ×1,6. Mỗi tỷ lệ một dòng, hiện theo lời; nhãn điều kiện giữ suốt cảnh | GULP ×2.5 · STRAINER ×1.6 · IF THE PATTERN HOLDS | B2, B6 |
| 5-11 | 9:03 | 5 s | 3D | And on a dive, the whale… | Cá voi lặn, ánh sáng tắt dần. Không vẽ thanh oxy, vì không có số đo | HOLDING ITS BREATH | B1 |
| 5-12 | 9:08 | 12 s | 2D | In 2019, scientists published the heart… | Vạch nhịp tim thưa dần trên nền đen, nhãn SIMULATED từ vạch đầu tiên | ONE WHALE · AS LOW AS 2 BEATS/MIN | B11 |
| 5-13 | 9:20 | 13 s | 2D | Listen to the gap between beats.… | Màn gần như đen. Hai nhịp, giữa là im lặng 8 giây; đồng hồ nhỏ chạy tới 30 giây thật | SIMULATED · SPED UP | B11 |
| 5-14 | 9:33 | 10 s | 2D | So it has to be the… | Ba lý do xếp chồng như kết án: miệng, tấm lọc, hơi thở | THE BODY? | B2 |
| 5-15 | 9:43 | 10 s | 2D | That would make a pretty good… | Chồng lý do dừng lại, tờ lịch thò vào mép khung | A FEW WEEKS LATER… | B8 |

### 6. The Calendar

**Âm thanh:** Ấm và dày khi krill đông; rút dần còn một nốt.

| Cảnh | Bắt đầu | Dài | Loại | Lời bắt đầu bằng | Hình | Chữ trên màn hình | Tài sản |
|---|---:|---:|---|---|---|---|---|
| 6-01 | 9:53 | 10 s | 3D | They wanted to know whether these… | Thẻ giác hút trên lưng cá voi, cạnh nó là đường chuyển động và các cú đớp. **Cắt sang** bản đồ krill đo bằng sóng âm từ tàu, để không gợi ý thẻ tự dò krill | TAGS + KRILL MAPS | B1, B7 |
| 6-02 | 10:03 | 7 s | 2D | And if you had to guess,… | Người xem đoán: thanh thức ăn thấp, đường viền lớn đứng chờ | NOT ENOUGH KRILL? | B2, B7 |
| 6-03 | 10:10 | 12 s | 3D | But their analysis suggested the opposite.… | Đám krill dày bao quanh cá voi; tên nghiên cứu và chữ "peak feeding season" ở nhãn nhỏ. Không vẽ vạch "đủ" | PEAK-SEASON KRILL APPEARED SUFFICIENT | B7, B1 |
| 6-04 | 10:22 | 6 s | 2D | And they wrote that the size… | Dấu hỏi ở tim, phổi, miệng mờ bớt nhưng **vẫn còn**. Tên nghiên cứu ở nhãn nhỏ | 2019 STUDY: NOT THE BODY? | B2 |
| 6-05 | 10:28 | 8 s | 2D | So maybe the body can handle… | Hai ô có dấu "?" nhạt, ô thứ ba trống và sáng. Đám krill phía sau bắt đầu thưa để nối sang cảnh kế | BODY? FOOD? → ? | B8, B7 |
| 6-06 | 10:36 | 2 s | 3D | The problem is, the feast ends.… | **Cảnh chủ lực.** Đám krill thưa dần quanh con cá voi đứng im. Nhạc rút còn một nốt | THE FEAST ENDS | B7, B1 |
| 6-07 | 10:38 | 4 s | R | Those huge, dense swarms of krill… | Krill Nam Cực thật quay trong phòng thí nghiệm, ảnh đen trắng, **làm chậm sẵn thành tệp riêng**, chỉ lấy khoảng 0–0,24 giây đầu ở 10% tốc độ, trước khi con krill cháy sáng, nhãn ANTARCTIC KRILL · LAB FOOTAGE, ghi công Connor & Webster 2023 · CC BY 4.0. Lịch là **shot kế tiếp**, vào ở giây thứ 2; clip phải còn chuyển động thêm ít nhất 0,3 giây sau mốc đó. Chữ hiện cùng lịch | SUMMER | R12, B8 |
| 6-08 | 10:42 | 8 s | 2D | That summer feast helps the whales… | Thanh mỡ đầy trong hè, vơi trên hành trình, không về 0 | FAT → MIGRATION, CALVES | B8 |
| 6-09 | 10:50 | 10 s | 2D | So the question may not be… | Một ngụm thu nhỏ thành một chấm; các ngày trải dài thành hàng lịch | HOW MANY DAYS? | B8 |
| 6-10 | 11:00 | 10 s | 2D | A bigger whale is a bigger… | Con lớn cần cả đám dày lẫn nhiều ngày: hai thanh có dấu hỏi, không ghi số | DENSE ENOUGH? LONG ENOUGH? | B2, B8 |
| 6-11 | 11:10 | 13 s | 2D | One of the study's authors, Nicholas… | Thẻ tên, không dựng chân dung; con 115 ft nét đứt giữa đám krill không đủ dày. Nhãn nhỏ: HYPOTHETICAL · AS TOLD BY PYENSON | NICHOLAS PYENSON · 115 FT WHALE | B2, B7 |
| 6-12 | 11:23 | 13 s | 2D | That doesn't mean the gulp model… | Hai dấu hỏi cùng ở lại: một trong thân cá voi (cú đớp), một ở mép lịch. Dấu ở mép lịch sáng hơn | THE END OF SUMMER? | B2, B8 |
| 6-13 | 11:36 | 2 s | 3D | So, could anything get bigger?… | Cá voi bơi về phía mép tối của khung | CAN ANYTHING GET BIGGER? | B1 |

### 7. The Verdict

**Âm thanh:** Trở lại âm thanh của phần mở đầu; 2 giây im trước lời hẹn.

| Cảnh | Bắt đầu | Dài | Loại | Lời bắt đầu bằng | Hình | Chữ trên màn hình | Tài sản |
|---|---:|---:|---|---|---|---|---|
| 7-01 | 11:38 | 10 s | 3D | In 1921, a giant swam right… | Trở lại cảng Cristobal nhìn từ trên cao; cẩu, toa xe trống, cá voi. Từ câu "sent planes" thước đầu tiên hiện **cùng nhãn** 104.97 FT · CANAL OFFICIAL | CRISTOBAL, 1921 | B3, B5 |
| 7-02 | 11:48 | 7 s | 2D | And a century later, we still… | Hai thước còn lại hiện nốt; giữ cả ba thêm 2 giây để đọc. Ba nhãn như 2-07 | 104.97 FT · CANAL OFFICIAL / ~101 FT · HARMER'S BONE ESTIMATE / 98 FT · REPORTED BY HARMER | B5 |
| 7-03 | 11:55 | 7 s | R | So what do we actually know?… | **Cảnh quay thật** cá voi xanh làm nền (R15, khoảng 4:38–4:45): đoạn gần nhất, thấy rõ lưng và vây. Cá voi ở nửa trái, nên cột thứ nhất nằm bên **phải**, trên lớp phủ tối thêm vào; chữ chia dòng ngắn, đo lại tương phản trên MP4. Ghi công: NOAA Fisheries · Public domain | KNOWN: HEAVIEST ON GOOD EVIDENCE | R15 |
| 7-04 | 12:02 | 10 s | 2D | The records above about a hundred… | Cột thứ hai; hàm, đuôi và thước dây tách khỏi con số | DISPUTED: OVER ~100 FT | B5 |
| 7-05 | 12:12 | 17 s | 2D | And nobody has proven there's a… | Cột thứ ba; miệng, tấm lọc, lịch hiện theo lời | NOT PROVEN: A HARD LIMIT | B2, B8 |
| 7-06 | 12:29 | 12 s | 3D | So could anything get bigger than… | Đường viền 150 ft tan chậm, còn cá voi 90 ft bơi vào vùng nắng hè. Giữ 2 giây im | COULD A LONGER SUMMER HELP? | B1, B2 |
| 7-07 | 12:41 | 10 s | 2D | Next time, the whale that sank… | Màn kết riêng, **chờ duyệt lời hẹn**: bóng cá nhà táng và con tàu gỗ, thước 85 ft có dấu hỏi | A SURVIVOR'S ESTIMATE: ~85 FT | B12 |

## Tài sản thật và quyền

**Đã tải 9 file ngày 23/12/2026** vào `research/sources/og22/media/`, đã mở xem từng file; sổ quyền: `rights.json` cùng thư mục. R3, R4 và R7 chưa tải.

| Mã | Tài sản | Quyền | Ghi chú |
|---|---|---|---|
| R2 | [Cá voi xanh, Channel Islands](https://commons.wikimedia.org/wiki/File:CINMS_-_BlueWhales_(30550423643).jpg), 4928×3264 | Public domain, Jess Morten/NOAA | Phải hiện số giấy phép NOAA nếu ảnh có |
| R3 | [Cá voi xanh, NOAA Photo Library](https://commons.wikimedia.org/wiki/File:Anim1754_-_Flickr_-_NOAA_Photo_Library.jpg), 2600×1800 | Ghi công theo CC BY 2.0, NOAA Photo Library | Wikimedia ghi public domain, bản đăng của NOAA trên Flickr ghi CC BY 2.0 (Codex đọc); theo bản chặt hơn. Sổ quyền ghi thêm đường dẫn [Flickr](https://www.flickr.com/photos/noaaphotolib/5187320081/) và việc tệp Commons đã cắt khung. **Dự phòng** |
| R4 | [Cá voi xanh trưởng thành, đông Thái Bình Dương](https://commons.wikimedia.org/wiki/File:Bluewhale877.jpg), 1792×1128 | Public domain, NOAA (NMFS) | Nhỏ hơn 1920 px: chỉ phóng nhẹ. **Dự phòng** |
| R5 | [Bộ xương Hope, London](https://commons.wikimedia.org/wiki/File:Blue_whale_skeleton_at_the_Central_Hall_of_the_Natural_History_Museum_2026-09-03_(1).jpg), 8160×6144 | CC0, Andy Li | Là con Wexford của Harmer: bài 1923 ghi mắc cạn ngày 25/3/1891, xương ở British Museum; [bảo tàng](https://www.nhm.ac.uk/discover/news/2018/march/a-cetacean-relation.html) ghi cùng ngày và cùng vùng |
| R6 | [Harmer 1923](https://archive.org/details/biostor-107230), hình 1 trang 1086 và trang 1088 | Hết bản quyền ở Mỹ (xuất bản 1923); Harmer mất năm 1950 | **Hình thật của đốt sống Panama, có thước gần 5 ft.** Đã xem tận mắt |
| R7 | [The Panama Canal Review, 3/8/1962](https://archive.org/details/panamacanalrevie131pana), trang 17 | Ấn phẩm của Panama Canal Company, cơ quan liên bang Mỹ; nhiều khả năng public domain | **Chưa chốt:** tranh ký tên "HALL", chưa rõ có phải nhân viên. Chưa chốt thì dùng thẻ nguồn B13. Trang này chỉ có tranh vui, không có ảnh |
| R10 | [Trạm săn Akutan, Alaska, khoảng 1915](https://commons.wikimedia.org/wiki/File:Flensing_a_blue_whale%2C_probably_at_the_whaling_station_at_Akutan%2C_Alaska%2C_ca_1915_(COBB_80).jpeg), 768×458 | Public domain, John Nathan Cobb | Ảnh nhỏ và có cảnh lột mỡ: cắt khung, dùng ngắn. Địa điểm ghi "probably" |
| R11 | [Tấm sừng cá voi xanh, bảo tàng Beaty](https://commons.wikimedia.org/wiki/File:Blue_whale_baleen.JPG), 4000×3000 | CC0, Nitahieb | |
| R12 | [Krill Nam Cực búng mình](https://commons.wikimedia.org/wiki/File:Caridoid_escape_response_in_Antarctic_krill%2C_Euphausia_superba_-_41598_2023_31676_MOESM2_ESM.webm), 1280×800, khoảng 1 giây | CC BY 4.0, Connor và Webster 2023 | Rất ngắn, nền phòng thí nghiệm; ghi việc làm chậm vào mục `changes` của sổ quyền |
| R13 | [Mẫu xương hàm Ichthyotitan](https://commons.wikimedia.org/wiki/File:Ichthyotitan_holotype_(BRSMG_Cg3178).png), 2107×2305 | CC BY 4.0, Lomax và cộng sự 2024 | Kịch bản đã dẫn bài này |
| R14 | Hình 2 trong [Torres 2020, PeerJ](https://doi.org/10.7717/peerj.8906): các ô ảnh drone cú đớp | CC BY 4.0 cho hình trong bài | Video gốc không được dùng tự do, nên bỏ |
| R15 | [B-Roll: Whales on the Pacific Coast](https://videos.fisheries.noaa.gov/detail/video/1105831255001/b-roll:-whales-on-the-pacific-coast), NOAA Fisheries, đoạn khoảng 4:10–5:19 | Public domain: [trang B-roll của NOAA](https://videos.fisheries.noaa.gov/detail/videos/b-roll-packages---all) ghi các gói B-roll dùng được, chỉ cần ghi công NOAA Fisheries; slate ghi mọi cảnh là của NOAA | Đã xem: slate của đoạn ghi cá voi xanh, Channel Islands. **Chỉ lấy từ 4:12 trở đi**: trước đó là bảng chữ và loài khác. Mốc cắt đã xem trên tệp tải về. Hình 1280×720, phải phóng lên 1920 |

Tự làm: B1 cá voi xanh 3D; B2 đường viền và thước; B3 bến cảng, cẩu, toa xe, tàu kéo; B4 đốt xương theo hình 1923; B5 thước và đồ thị; B6 cú đớp và tấm lọc; B7 krill; B8 lịch và thanh mỡ; B9 bản đồ (nguồn nền mở chưa chọn); B10 Ichthyotitan và Perucetus; B11 nhịp tim; B12 cá nhà táng và tàu gỗ; B13 thẻ nguồn.

### Đã xem nhưng không dùng

- [Bến Pier 11, Cristobal, 1910](https://www.loc.gov/item/2021639806/): trang Thư viện Quốc hội Mỹ chặn bằng kiểm tra bot. 1-04 chuyển sang bản đồ, sát lời đọc hơn.
- [Ảnh hai cá voi xanh nhìn từ trên cao](https://commons.wikimedia.org/wiki/File:CINMS_-_Two_Blue_Whales_Aerial_Photo_(27877575362).jpg): trang ghi public domain nhưng Codex thấy dữ liệu trong ảnh ghi © Anthony Lombardi. Bỏ, trừ khi NOAA xác nhận.
- [Antarctic Blue Whales.webm](https://commons.wikimedia.org/wiki/File:Antarctic_Blue_Whales.webm) (CC BY 3.0): khung hình đã xem chỉ có hai lưng cá voi ở xa, không xác nhận được loài.
- [Ảnh krill của Uwe Kils](https://commons.wikimedia.org/wiki/File:Antarctic_krill_(Euphausia_superba).jpg): đẹp hơn R12 nhưng là CC BY-SA, có điều kiện chia sẻ tương tự.
- [Colón nhìn từ đỉnh cần cẩu nổi, 9/1915](https://commons.wikimedia.org/wiki/File:Birdseye_view_of_Colon%2C_RP%2C_looking_north_from_top_of_floating_crane_at_Dock-14_Sept%2C_1915_-_DPLA_-_5798224b62757b01bc04bf8009588187.jpg): Wikimedia ghi public domain nhưng tên tác giả chưa khớp hồ sơ gốc. Dùng lại được nếu tra xong.
- Hình trong Discovery Reports 1929: có thể còn bản quyền ngoài Mỹ, nên tự vẽ lại.

### Ghi công cho phần mô tả video

Dán nguyên văn, sửa lại nếu thay ảnh:

```
Blue whale footage: NOAA Fisheries.
Ichthyotitan jawbone: Lomax et al. 2024, PLOS ONE, Figure 2, https://doi.org/10.1371/journal.pone.0300289, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Cropped.
Blue whale lunge stills: Leigh G. Torres, Dawn R. Barlow, Todd E. Chandler, and Jonathan D. Burnett 2020, "Insight into the kinematics of blue whale surface foraging through drone observations and prey data," PeerJ 8:e8906, Figure 2, https://doi.org/10.7717/peerj.8906, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Panels extracted and enlarged.
Antarctic krill: Angelica Connor and Donald R. Webster 2023, Scientific Reports, supplementary video, https://commons.wikimedia.org/wiki/File:Caridoid_escape_response_in_Antarctic_krill%2C_Euphausia_superba_-_41598_2023_31676_MOESM2_ESM.webm, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Trimmed and slowed down.
```

## Thiếu và cách bù

1. **Cảnh cú đớp thật.** Không có bản dùng tự do. Bù bằng ảnh tĩnh ở 5-01 và cảnh 3D ở 5-02. Người dùng đã quyết định không xin phép ai (23/12/2026): chỉ dùng tư liệu có giấy phép sẵn.
2. **Ảnh thật vụ Cristobal 1921.** Chưa tìm thấy ở Wikimedia và qua tìm kiếm web. Danh mục Lưu trữ Quốc gia Mỹ và thư viện University of Florida chưa tra được.
3. **Cá voi 3D.** Tập 1 chỉ có thân ở xa và đuôi. Tập này cần đầu, hàm dưới, rãnh họng và miệng mở.

## Thứ tự làm khi được phép dựng

1. **Cảnh mẫu 5-02 (cú đớp).** Khó nhất và quyết định cách dựng cá voi. Nếu không đạt, chuyển sang mặt cắt 2D.
2. Cá voi B1 cùng đường viền B2, rồi cảnh 0-02 vì là cảnh chủ lực ở đoạn mở đầu.
3. Bến cảng B3: một bối cảnh dùng cho nhiều cảnh ở chương 1 và 7.
4. Đốt xương B4, các đồ thị 2D, rồi krill.
5. Thu giọng nháp trước khi khóa thời lượng.

## Kiểm trước khi khóa hình

- [ ] Mọi con số khớp kịch bản và bảng khóa bằng chứng.
- [ ] 104,97 ft, 98 ft và 101 ft luôn có tên nguồn; 101 ghi là ước tính.
- [ ] Không vẽ vụ nổ bom và không gợi ý bom trúng.
- [ ] 785 dấu đếm nằm ngoài trục; chỉ một dấu lên thước, ở mốc 93 ft 6 in; "No. 667" là mã con vật, không phải số đo.
- [ ] Vạch oxy ghi "from land mammals"; cặp ×2,5 và ×1,6 ghi "if the pattern holds".
- [ ] Krill và thanh mỡ không về 0 khi hết mùa.
- [ ] Mỗi tệp **đã cắt, làm chậm hoặc chỉnh** có dòng riêng trong `studio/public/assets/rights.json`: SHA-256 của bản xuất, nguồn, tác giả, giấy phép, thay đổi.
- [ ] Mỗi ảnh có dòng trong sổ quyền, đã xem cả dữ liệu ẩn trong tệp (tác giả, bản quyền).

## Kiểm chéo

**Vòng 1: Codex FAIL, 20 góp ý.** Đã sửa: cách vẽ 785 con, nhãn nguồn của ba số đo, đơn vị US tons, nhãn mô hình cú đớp, mức chắc chắn ở chương 6–7, nhãn 3D, bỏ ảnh R1.

**Vòng 2: Codex FAIL, 15 góp ý nhỏ hơn.** Đã sửa cả 15.

**Vòng 3: Codex FAIL, 5 lỗi vừa** về ghi công R3, R12, R13 và cách dựng 2-01, 2-07, 6-01, 6-07. Đã sửa.

**Vòng 4: Codex FAIL, 6 lỗi vừa** về nhãn 2-08, 3-02, 4-02, 7-01 và quy tắc ghi công. Đã sửa.

**Vòng 5: Codex FAIL, 3 lỗi vừa** ở 1-04, 4-02 và phần ghi công. Đã sửa.

**Vòng 6: Codex xác nhận phần còn lại, còn 3 chỗ thiếu chi tiết ghi công** (R8, R12, R14). Đã điền đúng theo góp ý, chưa soát lại lần nữa.

**Sau vòng 6:** thay ảnh tĩnh ở 3-11, 4-07, 7-03 bằng cảnh quay thật R15. **Vòng 7: Codex FAIL** vì thiếu dòng quyền và mốc cắt của R15; đã sửa. **Vòng 8: FAIL** một chỗ ghi công ở 1-04; đã sửa. **Vòng 9: Codex PASS.**

**Sau khi tải tư liệu:** đổi 1-04 sang bản đồ; chỉnh khung hoặc mốc cắt ở 0-01, 4-07, 5-01, 5-04, 6-07, 7-03 theo tệp thật. **Vòng 10: Codex FAIL 7 mục**; đã sửa 6, riêng 1-04 giữ lại. **Vòng 11: Codex FAIL 3 mục** ở 1-04, 5-01, 6-07; đã sửa cả ba, chưa soát lại.
