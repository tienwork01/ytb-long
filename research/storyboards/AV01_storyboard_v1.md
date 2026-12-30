# AV01 – Bảng cảnh v1: The NASA Crash Fuel That Had to Be Two Fuels at Once

Lập ngày 29/12/2026 từ [kịch bản v4.3](../scripts/AV01_script_v4.md), người dùng duyệt ngày 29/12/2026. Đây là kế hoạch trên giấy: chưa cắt phim 1080p, chưa dựng.

## Tóm tắt

- **83 cảnh**, khoảng 12:30. Mốc tính theo lời đọc 150 từ/phút cộng các khoảng giữ hình; đo lại khi có giọng thật.
- **Cơ cấu theo thời lượng** (ước tính):
  - A, phim tràn khung: 49%;
  - B, bản vẽ chuyển động: 26%;
  - C, trang tài liệu: 11%;
  - D, thẻ số: 8%;
  - E, bản đồ: 6%.
- **Không dùng tranh hay clip AI.** Mọi cảnh có phim hoặc ảnh chính phủ, hoặc bản vẽ lại từ hình trong báo cáo.
- **Năm cảnh cần đầu tư nhất:** 1b-03 (giàn thử), 3-04 (máy phá), 5-04 đến 5-07 (động cơ số 3), 6-03 (khoang khách), 7-05 (kết nối lại tiêu đề).
- **Nhịp đổi hình:** mục tiêu 18–26 lần đổi khung mỗi phút (`aviation-retention` mục 6). 83 cảnh trong 12:30 mới cho khoảng 6.6 lần cắt mỗi phút. Phần còn lại phải đến từ thay đổi trong cảnh: nhãn hiện dần, các bước của bản vẽ B, phóng chậm trên phim, cắt phụ trong cảnh A dài. **Chưa đếm được số thay đổi trong cảnh.** Phải đo bằng `dissect` sau khi dựng, và nếu thiếu thì thêm cắt phụ.

## Luật hình ảnh của tập

- Theo `docs/LUAT_PHONG_CACH_HANG_KHONG.md`: 5 loại cảnh A–E, chữ, màu, nhãn nguồn.
- **Phim NASA là 4:3 (1440×1080 trong khung 1920).**
  - Cảnh nào bộ phận được nhắc tới còn trọn khi cắt 16:9 thì cho tràn khung.
  - Nếu không, đặt phim trên nền lưới, không dùng viền đen.
  - Mỗi cảnh A phải ghi cách xử lý trong cột "Khung".
- **Nhãn nguồn** cho mọi cảnh phim: `NASA/FAA FILM · CID · 1984 · NASA ID AFRC-NDTV002048`. Dòng tương ứng ghi trong `rights.json`.
- **Chiếu chậm:** các đoạn quay nhanh của NASA đã chậm sẵn. Không ghép số giây thật lên đoạn chiếu chậm, trừ khi lấy từ báo cáo.
- **Không dùng:** phòng điều khiển (phim 0:00–0:22, có mặt người), ảnh Fulton (EC83-28021), logo NASA làm nhận diện kênh.
- **Không đoạn phim nào dùng quá 2 lần.** Bảng tài sản cuối file đếm số lần dùng.

## Bảng cảnh

**Cột:**
- **Loại:** A–E theo luật phong cách.
- **Phim:** mốc trong phim NASA `AFRC-NDTV002048`, đọc từ bản xem trước. Phải kiểm lại từng khung trên bản 1080p.
- **Khung:** TRÀN = cắt 16:9; LƯỚI = đặt trên nền lưới.

### 0. Mở đầu (0:00–0:30)

**Âm thanh:** không nhạc 2 giây đầu, chỉ tiếng gió (tạo sẵn, không lấy từ phim vì phim không có tiếng). Nhạc trầm vào ở "four machines".

| Cảnh | Bắt đầu | Dài | Loại | Hình | Phim / tài sản | Khung | Chữ trên hình |
|---|---:|---:|---|---|---|---|---|
| 0-01 | 0:00 | 5 s | A | Chiếc 720 tiếp cận thấp trên lòng hồ, góc bên | V-04 (4:42–4:50) | TRÀN | EDWARDS AFB |
| 0-02 | 0:05 | 5 s | B | Bản vẽ: bình nhiên liệu → máy phá (hổ phách) → động cơ; 4 máy phá sáng lần lượt | R-03 | — | — |
| 0-03 | 0:10 | 4 s | A | Cận cảnh chiếu chậm: dao cắt vào động cơ, lửa bùng | V-07 (6:27–6:36) | TRÀN | — |
| 0-04 | 0:14 | 3 s | A | Lửa trùm, giữ 2 giây chỉ có nhạc | V-07 (6:36–6:42) | TRÀN | — |
| 0-05 | 0:17 | 5 s | A | Khoang khách, hình nộm ngồi kín ghế | V-11 (17:54–18:00) | TRÀN | INSIDE THE CABIN |
| 0-06 | 0:22 | 5 s | A | Camera mũi tiếp cận | V-08 (7:21–7:27) | TRÀN | — |
| 0-07 | 0:27 | 3 s | D | Tên tập trên nền lưới; rồi DECEMBER 1, 1984 | — | — | THE NASA CRASH FUEL… |

### 1. Hitting the Line (0:30–1:50)

| Cảnh | Bắt đầu | Dài | Loại | Hình | Phim / tài sản | Khung | Chữ trên hình |
|---|---:|---:|---|---|---|---|---|
| 1-01 | 0:30 | 7 s | A | Dao cắt dựng trên lòng hồ | V-02 (0:24–0:33) | TRÀN | 8 CUTTERS |
| 1-02 | 0:37 | 9 s | E | Sơ đồ nhìn từ trên: điểm chạm dự kiến, 8 dao cắt phía sau, đường tim; máy bay mô hình trượt vào | R-01 (từ TM-4084 hình 1, REDRAWN) | — | 150 KNOTS PLANNED |
| 1-03 | 0:46 | 6 s | A | Hàng rào ngắm mục tiêu | V-02 (0:33–0:41) | LƯỚI | — |
| 1-04 | 0:52 | 8 s | D | Thẻ hiện theo lời | — | — | 20–100 GAL/S · >100 KT · 4–5 SEC |
| 1-05 | 1:00 | 8 s | D | Thẻ: 933 → 175 | — | — | 933 ACCIDENTS → 175 SURVIVABLE |
| 1-06 | 1:08 | 12 s | B | Gió xé dòng nhiên liệu thành sương; tia lửa → lửa lan nhanh | R-02 | — | — |
| 1-07 | 1:20 | 12 s | B | Cùng dòng đó có FM-9: ít sương mịn hơn. **Không vẽ hình dạng giọt cụ thể** | R-02 | — | FM-9 · LONG-CHAIN POLYMER |
| 1-08 | 1:32 | 6 s | C | CT-85/3 tr. 1, tô "inhibits the formation of fine mist" | D-04 | — | — |
| 1-09 | 1:38 | 6 s | D | Chữ AMK lớn | — | — | ANTIMISTING KEROSENE · AMK |
| 1-10 | 1:44 | 6 s | A | Máy bay tiếp cận góc xa (cầu nối sang lịch sử) | V-03 (1:06–1:12) | TRÀN | — |

### 1b. Before Edwards (1:50–3:55)

| Cảnh | Bắt đầu | Dài | Loại | Hình | Phim / tài sản | Khung | Chữ trên hình |
|---|---:|---:|---|---|---|---|---|
| 1b-01 | 1:50 | 6 s | D | Dòng thời gian: các mốc hiện dần | — | — | RAE + ICI 1967 · US–UK JUNE 1978 |
| 1b-02 | 1:56 | 10 s | B | **Giàn thử ở Atlantic City:** luồng khí từ động cơ phản lực, cánh giả, nhiên liệu đổ ra, đuốc bên dưới | R-04 (từ FAA-CT-81-11 hình 2 và 10, REDRAWN) | — | ATLANTIC CITY · 1979–80 |
| 1b-03 | 2:06 | 7 s | C | FAA-CT-81-11, tô "ignites in an almost explosive manner" | D-05 | — | — |
| 1b-04 | 2:13 | 12 s | B | Đồ thị: bán kính quả cầu lửa Jet A lớn 48 và 80 ft/s; mũi tên lửa lan ngược gió | R-05 | — | FIREBALL RADIUS GROWTH · 48 FT/S (20 GAL/S) · 80 FT/S (60 GAL/S) · 130 KT |
| 1b-05 | 2:25 | 10 s | B | Cột FM-9 nhỏ; nhãn điều kiện hiện đúng lúc đọc "125 knots" | R-05 | — | PASS TO 125 KT → 0.3% FM-9 · 80°F → 20 GAL/S |
| 1b-06 | 2:35 | 5 s | B | Nhãn phụ: giới hạn tụt khi nhiên liệu ấm, khi ít phụ gia | R-05 | — | 110°F → 116 KT · 0.2% → 99 KT |
| 1b-07 | 2:40 | 12 s | B | **Đường ray Lakehurst:** xe phản lực đẩy máy bay, tách ra, lao xuống dốc 3°, ngọn lửa dọc đường | R-06 (từ FAA-CT-81-181 hình 2-20 đến 2-24, REDRAWN) | — | LAKEHURST · 1979–81 |
| 1b-08 | 2:52 | 8 s | B | Hai cột: Jet A 06/1979 cháy cả hai cánh; FM-9 11/1979 không hư hại đáng kể | R-06 | — | JET A 120 KT · FM-9 103 KT (RELATIVE AIRSPEED) |
| 1b-09 | 3:00 | 8 s | B | Lần thử 1981: lửa ở cánh ngoài bên trái; ghi chú nguyên nhân | R-06 | — | 1981 · AVGAS IN FUEL |
| 1b-10 | 3:08 | 7 s | D | Thẻ Quốc hội 1980 | — | — | 1980 · FAA TO CONGRESS |
| 1b-11 | 3:15 | 12 s | C | FAA-CT-81-181 tr. 1, tô "single, most significant safety improvement" | D-06 | — | RULEMAKING RESEARCH · MID-1984 |
| 1b-12 | 3:27 | 8 s | B | Bản vẽ mặt cắt 720: ghế, vách, máy ghi sáng lên | R-07 | — | — |
| 1b-13 | 3:35 | 10 s | C | FAA-CT-81-181 tr. 1-4, tô "in the event that the antimisting fuel fails"; giữ 3 giây | D-06 | — | — |
| 1b-14 | 3:45 | 10 s | A | Nối lại: chiếc 720 bay chậm qua (cầu nối sang chương 2) | V-04 (5:00–5:09) | TRÀN | — |

### 2. Flying It From a Room (3:55–5:00)

| Cảnh | Bắt đầu | Dài | Loại | Hình | Phim / tài sản | Khung | Chữ trên hình |
|---|---:|---:|---|---|---|---|---|
| 2-01 | 3:55 | 8 s | B | Sơ đồ: buồng lái dưới đất ↔ sóng lên xuống ↔ máy bay | R-08 (từ TM-4084 hình 5, 8, REDRAWN) | — | REMOTELY PILOTED |
| 2-02 | 4:03 | 8 s | E | Bản đồ hồ Rogers, đường bay vòng, đếm 14 chuyến, 69 lần tiếp cận | M-01 (từ TM-4084 hình 18) | — | 14 FLIGHTS · 69 APPROACHES |
| 2-03 | 4:11 | 7 s | A | Máy bay bay qua trên sa mạc, nhìn từ trên | V-05 (5:21–5:30) | TRÀN | — |
| 2-04 | 4:18 | 6 s | A | Camera mũi: lòng hồ phẳng, khó đoán độ cao | V-08 (7:36–7:45) | TRÀN | NOSE CAMERA |
| 2-05 | 4:24 | 12 s | B | Hai đường tiếp cận: máy giả lập (gọn) và bay thật (tản mát) ở 200 ft | R-09 | — | SIMULATOR · NO WIND |
| 2-06 | 4:36 | 8 s | B | Thêm gió vào máy giả lập: đường máy giả lập tản ra hơn | R-09 | — | + WIND & TURBULENCE |
| 2-07 | 4:44 | 8 s | B | 4 động cơ chuyển từ Jet A sang AMK lần lượt | R-03 | — | ALL FOUR ON AMK |
| 2-08 | 4:52 | 8 s | A | Máy bay cất cánh, góc thấp | V-03 (2:18–2:24) | TRÀN | — |

### 3. A Machine on Every Engine (5:00–6:25)

| Cảnh | Bắt đầu | Dài | Loại | Hình | Phim / tài sản | Khung | Chữ trên hình |
|---|---:|---:|---|---|---|---|---|
| 3-01 | 5:00 | 10 s | B | Chuỗi polymer dài trong bình; lọc bị nghẽn | R-10 | — | CLOGGED FILTERS |
| 3-02 | 5:10 | 6 s | C | Tờ thông tin NASA, tô "restored to nearly Jet-A standard" | D-03 | — | — |
| 3-03 | 5:16 | 14 s | C | NASA CR-168081 tr. 2, tô "preclude the use of AMK in commercial aircraft engines or fuel systems" | D-07 | — | PRATT & WHITNEY · OCT 1983 |
| 3-04 | 5:30 | 18 s | B | **Cảnh chính:** động cơ JT3C-7 và máy phá trong giá treo. Chuỗi polymer dài vào máy phá, ra thành đoạn ngắn. Nhãn hai bên | R-03 (từ SR hình 12, REDRAWN) | — | IN THE TANK · AFTER THE DEGRADER · DEGRADER RPM ~21,000 |
| 3-05 | 5:48 | 8 s | B | Máy nén điều hòa và điều áp mờ đi, máy phá vào chỗ | R-03 | — | 4 DEGRADERS |
| 3-06 | 5:56 | 7 s | D | Lịch: JULY → DECEMBER | — | — | JULY 28 → DECEMBER 1, 1984 |
| 3-07 | 6:03 | 12 s | B | Nhìn từ trên: dao cắt nhắm vào cánh; máy phá nằm ngay dưới cánh trong giá treo | R-01 + R-03 | — | — |
| 3-08 | 6:15 | 10 s | A | Máy bay tiếp cận, động cơ thấy rõ dưới cánh | V-03 (4:03–4:12) | TRÀN | — |

### 4. The Morning (6:25–7:50)

| Cảnh | Bắt đầu | Dài | Loại | Hình | Phim / tài sản | Khung | Chữ trên hình |
|---|---:|---:|---|---|---|---|---|
| 4-01 | 6:25 | 8 s | D | Đồng hồ 3:30 AM; nhiệt độ, gió | — | — | 3:30 AM · 42°F · WIND < 3 KT |
| 4-02 | 6:33 | 12 s | B | Mặt cắt buồng lái: 3 chấm người; rời ra lần lượt; đồng hồ T−5 MIN | R-07 | — | T−5 MIN |
| 4-03 | 6:45 | 6 s | D | Máy bay hỗ trợ (không đọc thành lời) | — | — | 2 PHOTO HELICOPTERS · KING AIR CHASE · NAVY P-3 |
| 4-04 | 6:51 | 8 s | A | Cất cánh, nhìn từ trên | V-05 (3:00–3:09) | LƯỚI | 9:14 AM |
| 4-05 | 6:59 | 6 s | D | Đồng hồ đếm | — | — | 8 MIN 54 SEC |
| 4-06 | 7:05 | 14 s | B | Đường bay thật so với kế hoạch: trôi trái, vượt sang phải | R-11 (từ TM-4084, REDRAWN) | — | — |
| 4-07 | 7:19 | 10 s | A | Camera mũi gần đất, mục tiêu lệch (một đoạn **khác** 0-06 và 2-04) | V-08 (8:24–8:36) | TRÀN | 150 FT AGL · COMMIT |
| 4-08 | 7:29 | 12 s | A | Camera mũi rất gần, dải mục tiêu lắc | V-08 (8:42–8:54) | TRÀN | ~100 FT · LEFT INPUT |
| 4-09 | 7:41 | 9 s | A | Góc bên, cánh lắc ngay trước khi chạm | V-06 (6:06–6:24) | TRÀN | — |

### 5. Engine 3 (7:50–9:15)

| Cảnh | Bắt đầu | Dài | Loại | Hình | Phim / tài sản | Khung | Chữ trên hình |
|---|---:|---:|---|---|---|---|---|
| 5-01 | 7:50 | 10 s | B | Nhìn từ trên: động cơ ngoài bên trái chạm trước, sớm 410 ft; mũi lệch trái 13° | R-01 | — | NOSE 13° LEFT · 410 FT SHORT OF TARGET · 149 KNOTS TRUE AIRSPEED |
| 5-02 | 8:00 | 6 s | A | Camera đuôi: cánh trái quệt đất, bụi | V-09 (9:06–9:15) | TRÀN | TAIL CAMERA |
| 5-03 | 8:06 | 7 s | B | Máy bay trượt, quay thêm sang trái; dao cắt ở phía trước | R-01 | — | — |
| 5-04 | 8:13 | 12 s | A | **Cận cảnh chiếu chậm dao cắt vào động cơ.** Chỉ ghi ENGINE 3 nếu xem từng khung thấy đúng động cơ phải phía trong | V-07 (6:24–6:33) | TRÀN | ENGINE 3 (nếu xác định được) |
| 5-05 | 8:25 | 10 s | B | Bản vẽ: lưỡi vào máy nén tầng 7; rotor dừng trong 1/3 vòng | R-12 (từ SR tr. 17–18) | — | ROTOR STOPS |
| 5-06 | 8:35 | 8 s | B | Lửa ở phía trong động cơ; các đường ống đứt: dầu, thủy lực, AMK đã phá; đường máy phá; cánh vỡ đổ nhiên liệu | R-12 | — | IGNITION +0.1 SEC |
| 5-07 | 8:43 | 6 s | A | Camera đuôi, lửa trùm | V-09 (9:21–9:30) | TRÀN | — |
| 5-08 | 8:49 | 10 s | C | SR tr. 20, tô "was immediately vaporized and burned before any significant antimisting action could develop"; che số trang | D-01 | — | — |
| 5-09 | 8:59 | 16 s | B | Nhìn từ trên: động cơ và giá treo che gió; vùng lặng giữ nhiên liệu cạnh lửa | R-12 | — | — |

### 6. Under the Floor (9:15–11:05)

| Cảnh | Bắt đầu | Dài | Loại | Hình | Phim / tài sản | Khung | Chữ trên hình |
|---|---:|---:|---|---|---|---|---|
| 6-01 | 9:15 | 10 s | A | Lửa ngoài, góc rộng, dịu dần | V-03 (1:27–1:45) | TRÀN | 9 SEC |
| 6-02 | 9:25 | 14 s | B | Mặt cắt thân: nhiên liệu vào khoang dưới qua cửa khoang hàng trước, qua lỗ do dao cắt; lửa đi lên xuyên sàn | R-13 | — | — |
| 6-03 | 9:39 | 12 s | A | **Khoang khách nhìn từ trên:** ánh lửa tràn vào khoang trước | V-10 (15:33–15:57) | TRÀN | INSIDE THE CABIN |
| 6-04 | 9:51 | 8 s | A | Buồng lái: lửa đỏ ngoài kính | V-12 (13:42–13:57) | TRÀN | — |
| 6-05 | 9:59 | 12 s | A | Khoang khách nhìn ngang, khói dày dần | V-11 (19:00–20:30) | TRÀN | 5 SEC FORWARD · 20 SEC AFT |
| 6-06 | 10:11 | 6 s | B | Mặt cắt: tấm lót vách khoang hàng (chưa lắp) nhấp nháy | R-13 | — | NO CARGO LINERS |
| 6-07 | 10:17 | 10 s | A | Xe cứu hỏa, góc xa, khói đen | V-13 (10:54–11:12) | TRÀN | ~90 SEC |
| 6-08 | 10:27 | 6 s | D | Thẻ vũng lửa | — | — | 6,500 SQ FT · CONTROLLED IN 45 SEC |
| 6-09 | 10:33 | 14 s | B | Ghế chặn lửa xen kẽ hàng; so sánh sau cháy | R-14 (từ SR hình 20, REDRAWN) | — | 32 SEATS · FIRE-BLOCKED |
| 6-10 | 10:47 | 6 s | C | SR tr. 33, tô "the fire-blocked seats were in superior condition" | D-01 | — | — |
| 6-11 | 10:53 | 12 s | D | 113 chấm người; khoảng 1/4 sáng lên | — | — | ESTIMATE · ~1 IN 4 |

### 7. Not Practical (11:05–12:15)

| Cảnh | Bắt đầu | Dài | Loại | Hình | Phim / tài sản | Khung | Chữ trên hình |
|---|---:|---:|---|---|---|---|---|
| 7-01 | 11:05 | 10 s | C | SR tr. 20, tô "limited, although still significant, protection" | D-01 | — | — |
| 7-02 | 11:15 | 8 s | A | Xác máy bay, khói đã tan (ảnh NASA có mã, chọn khi tải) | P-02 | LƯỚI | — |
| 7-03 | 11:23 | 18 s | C | Báo cáo hàng không 1985, tr. in 91, tô câu kết luận của FAA | D-08 | — | 1985 · NO NPRM |
| 7-04 | 11:41 | 8 s | D | Thẻ FAA 1986 | — | — | 1986 · "SIGNIFICANT DEGREE OF PROTECTION" |
| 7-05 | 11:49 | 26 s | B | **Kết nối lại tiêu đề:** bản vẽ 0-02 quay lại; dao cắt vào động cơ số 3; nhiên liệu đã qua máy phá chảy ra đúng chỗ lửa; nhiên liệu từ cánh đổ lên | R-03 + R-12 | — | — |

### 8. Kết (12:15–12:30)

| Cảnh | Bắt đầu | Dài | Loại | Hình | Phim / tài sản | Khung | Chữ trên hình |
|---|---:|---:|---|---|---|---|---|
| 8-01 | 12:15 | 7 s | B | Đường nhiên liệu, mốc máy phá sáng lên rồi tắt | R-03 | — | — |
| 8-02 | 12:22 | 8 s | A | Khung phim động cơ số 3, có chú thích; giữ 3 giây. Chỉ dùng khi xem từng khung thấy rõ động cơ | V-07 (một khung) | TRÀN | — |

**Câu gài sang tập 2:** chưa có. Khi có thì thêm một cảnh 2 hình (luật phong cách mục 9).

## Danh sách tài sản

### Phim NASA (V)

**Nguồn:** `AFRC-NDTV002048` bản `orig` 1920×1080, 23,976 khung/giây. Cắt từng đoạn bằng ffmpeg đọc qua HTTP, thêm 2 giây đệm mỗi đầu.

| Mã | Đoạn trong phim | Nội dung | Số lần dùng |
|---|---|---|---:|
| V-02 | 0:22–0:42 | Dao cắt, hàng rào ngắm | 2 (1-01, 1-03; hai đoạn khác nhau) |
| V-03 | 1:04–2:26 | Tiếp cận góc thấp, va chạm, lửa, cất cánh | 3 đoạn khác nhau (1-10, 6-01, 2-08) |
| V-03b | 4:00–4:45 | Trượt và tiếp cận góc bên | 1 (3-08) |
| V-04 | 4:40–5:20 | Bay qua, máy bay kèm | 2 (0-01, 1b-14) |
| V-05 | 2:58–3:12, 5:20–5:56 | Nhìn từ trên | 2 (4-04, 2-03) |
| V-06 | 6:05–6:26 | Góc bên sát đất, trước khi chạm | 1 (4-09) |
| V-07 | 6:24–6:45 | **Cận cảnh chiếu chậm dao cắt vào động cơ** | 3 (0-03, 0-04, 5-04) + 1 khung (8-02). **Vượt giới hạn 2 lần:** phải chọn hai đoạn khác nhau trong 6:24–6:45 hoặc bỏ một chỗ |
| V-08 | 7:20–8:56 | Camera mũi | 4 đoạn khác nhau (0-06, 2-04, 4-07, 4-08) |
| V-09 | 9:00–9:35 | Camera đuôi | 2 (5-02, 5-07) |
| V-10 | 14:38–16:10 | Khoang khách nhìn từ trên | 1 (6-03) |
| V-11 | 17:53–20:40 | Khoang khách nhìn ngang | 2 (0-05, 6-05) |
| V-12 | 13:40–14:00 | Buồng lái, lửa ngoài kính | 1 (6-04) |
| V-13 | 10:28–11:20 | Góc xa, lửa và khói, xe cứu hỏa | 1 (6-07) |

**Tổng cắt:** khoảng 9 phút phim. Ước tính khoảng 2,6 GB từ bản `orig` (6,36 GB cho 21:18). **Phải xin phép tải**, vì đây là tải thêm.

### Tài liệu (D), đã có trên máy

| Mã | Tài liệu | Trang |
|---|---|---|
| D-01 | SR (NASA-TM-89642 / DOT/FAA/CT-87/10) | tr. 20, 33 |
| D-03 | Tờ thông tin NASA FS-2009-02-003-DFRC | tr. 1 |
| D-04 | DOT/FAA/CT-85/3 | tr. 1 |
| D-05 | FAA-CT-81-11 | phần giới thiệu |
| D-06 | FAA-CT-81-181 | tr. 1, 1-4 |
| D-07 | NASA CR-168081 | tr. 2 |
| D-08 | Aeronautics and Space Report of the President 1985 | tr. in 91 (trang PDF 93) |

Mọi trang: chỉ tô một câu; che số trang, số hình; ghi nhãn nguồn.

### Bản vẽ lại (R)

Dựng trong Remotion, nét xanh trên nền lưới, nhấn hổ phách. Mỗi bản ghi REDRAWN và hình gốc.

| Mã | Nội dung | Hình gốc |
|---|---|---|
| R-01 | Bãi đâm nhìn từ trên: điểm chạm, 8 dao cắt, đường tim, vị trí chạm thật | TM-4084 hình 1; SR tr. 9, 17–19 |
| R-02 | Sương nhiên liệu trong gió, có và không có FM-9 | Sơ đồ khái niệm (không vẽ hình giọt cụ thể) |
| R-03 | Động cơ JT3C-7, giá treo, máy phá, đường nhiên liệu | SR hình 12 |
| R-04 | Giàn thử đổ nhiên liệu Atlantic City | FAA-CT-81-11 hình 2, 10 |
| R-05 | Đồ thị bán kính quả cầu lửa và mốc đạt | FAA-CT-81-11; FAA-CT-81-181 (Salmon) |
| R-06 | Đường ray Lakehurst và SP-2H | FAA-CT-81-181 hình 2-20 đến 2-24 |
| R-07 | Mặt cắt 720: buồng lái, khoang khách, thiết bị thử | TM-4084 hình 3 |
| R-08 | Hệ lái từ xa | TM-4084 hình 5, 8 |
| R-09 | Đường tiếp cận: máy giả lập so với bay thật | TM-4084 tr. 18 (chỉ minh họa; không có số đo, ghi ILLUSTRATIVE) |
| R-10 | Chuỗi polymer, lọc nghẽn | CT-85/3; FS (sơ đồ khái niệm) |
| R-11 | Đường bay thật so với kế hoạch | TM-4084 vùng A–D |
| R-12 | Động cơ số 3: dao cắt, rotor, đường ống, vùng lặng | SR tr. 17–20 |
| R-13 | Mặt cắt thân: khoang hàng, sàn, đường lửa | SR tr. 21, 49 |
| R-14 | Ghế chặn lửa xen kẽ hàng | SR hình 20 |

### Ảnh (P) và bản đồ (M)

- **P-02:** ảnh xác máy bay, chọn trong thư viện NASA (EC84-31809 hoặc ảnh khác có mã). Phải kiểm ngày ghi trên ảnh.
- **M-01:** hồ Rogers. Vẽ lại từ TM-4084 hình 18; không dùng bản đồ thương mại.

## Việc còn lại trước khi dựng

1. **Xin phép tải các đoạn 1080p** (khoảng 2,6 GB đọc theo đoạn).
2. **Xem từng khung trên bản 1080p:**
   - 6:24–6:45: đúng động cơ số 3 không, cắt 16:9 còn giữ động cơ không;
   - 15:33–16:00: lửa vào khoang;
   - 13:42–13:57: buồng lái.
3. **Sửa V-07:** đang dùng quá 2 lần.
4. **Nhịp đổi hình:** đo bằng `dissect` sau khi dựng thử; thêm cắt phụ nếu dưới 18 lần/phút.
5. **Bước 5 của quy trình:** dựng thumbnail (bản vẽ máy phá, 21,000 RPM) và so trực tiếp với trang tìm kiếm YouTube.
6. **Studio chưa có các loại cảnh cho KEY hàng không:** 4 loại cảnh mới và `verify-aviation-studio` còn chờ (báo cáo 15). Bảng cảnh này giả định sẽ có các loại cảnh A–E.
