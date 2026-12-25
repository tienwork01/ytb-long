# OG18 – Bảng cảnh v1: The Whale That Sank a Ship: How Big Was It?

Lập ngày 25/12/2026 từ [kịch bản v1](../scripts/OG18_script_v1.md) đã duyệt. Đây là kế hoạch trên giấy: chưa dựng, chưa thu giọng, chưa tải ảnh hay cảnh quay nào. **Người dùng đã duyệt 25/12/2026**: tải tư liệu thật, danh sách G1–G14, 3D cho cảnh hai cá voi (3D-2), plate 2D cho 3D-1 và 3D-3. **Đổi ngày 25/12/2026 theo người dùng:** cả 3D-1 và 3D-3 cũng làm bằng Blender.

## Tóm tắt

- **65 cảnh, khoảng 9:43** (bản sửa theo Codex vòng 2), gồm 0,6 giây nghỉ mỗi cảnh. Mốc tính theo 150 từ/phút; khi có giọng đọc phải tính lại theo khung hình.
- Đã đối chiếu bằng code: 1.361 từ lời đọc nằm trọn trong các cảnh, không sót, không lặp (script dựng bảng ghép lại đúng nguyên văn bản đọc sạch).
- **Theo thời lượng:** đồ họa 2D 56%, tranh và clip tạo bằng AI 26%, tư liệu thật 10%, 3D 8%.
- **Không có hình nào dùng quá hai lần**, tính cả plate 2D và 3D (script kiểm). Cảnh nối liền một cảnh trước được tính là một lần dùng.
- **Điểm yếu đã biết:** không có cảnh quay cá nhà táng sống nào cắt ra dùng được mà có giấy phép rõ. Các video tường thuật (narrative video) của NOAA Fisheries phải chiếu nguyên cả video, nên không dùng; NOAA không có gói B-roll cá nhà táng. Cá nhà táng sống dùng clip Gemini (G12) và 3D, có nhãn.

## Luật hình ảnh

| Kiểu | Nghĩa |
|---|---|
| Tô đặc | Vật có thật, có số đo: tàu (theo sổ đăng ký), con 79 ft (sổ săn bắt), con 52 ft (NOAA) |
| Nét đứt | Ước lượng hoặc lời ghi chưa kiểm chứng: 85 ft của Chase, 84 ft của Guinness |

- Mọi con vật và con tàu đứng trên **cùng một thước** trong các cảnh `lengths`. Vạch 85 ft **không bao giờ** đổi sang nét đặc, kể cả ở cảnh kết luận.
- Cảnh tái hiện sự kiện 1820 ghi **RECONSTRUCTION**; sơ đồ, phép tính, thân dựng quanh hàm, mặt cắt đầu ghi **ILLUSTRATION**. Không ghi nhãn "AI" trên hình; khai báo khi đăng.
- Không thêm vệt xước, nhiễu phim hay tông ảnh cũ vào tranh vẽ và 3D. Không vẽ rõ mặt Chase, Pollard hay ai khác.
- Không cảnh chết đói hay ăn thịt người. Không máu.
- Sau cú đâm thứ hai, không có cá voi trong khung (Chase: "we saw no more of him").
- Tranh có cá voi cạnh tàu (G13) phải đếm tỉ lệ trước khi nhận: tàu hơn 87 ft. Lỗi hay gặp nhất ở hai tập trước là cá voi bị vẽ quá nhỏ.
- Mọi ảnh, tranh tư liệu và trang sách có dòng ghi công trên hình suốt thời gian hiện, lấy đúng tác giả và giấy phép từ sổ quyền.
- Ảnh hàm thật (R5) luôn kèm chữ "NOT THE LONDON JAW".
- Mọi số trên hình và trong lời đọc phải có trong `facts` của JSON. Người 6 ft cạnh hàm là thước giả định, ghi rõ.

## Bảng cảnh

**Loại:** 2D = Remotion; 3D = Blender; R = tư liệu thật có giấy phép; G = tranh hoặc clip tạo bằng AI.

### 0. Hook

| Cảnh | Bắt đầu | Dài | Loại | Lời bắt đầu bằng | Hình | Chữ trên màn hình | Tài sản |
|---|---:|---:|---|---|---|---|---|
| 0-01 | 0:00 | 3.8 s | G | November 20th, 1820. The middle of… | Mở bằng hành động: buổi sáng trên boong, Chase cúi vá tấm vải lên chiếc thuyền lật ngửa; ngày và vị trí ghi đè lên hình | NOV. 20, 1820 · PACIFIC OCEAN · RECONSTRUCTION | G1 |
| 0-02 | 0:03 | 8.6 s | G | Owen Chase, first mate of the… | Tiếp G1, khung gần hơn: tay đóng đinh lên miếng vải; không thấy rõ mặt | OWEN CHASE · FIRST MATE · RECONSTRUCTION | G1 (tiếp 0-01) |
| 0-03 | 0:12 | 6.2 s | G | when he sees a very large… | Xa xa, lưng cá nhà táng nổi trên mặt nước | RECONSTRUCTION | G2 |
| 0-04 | 0:18 | 5.0 s | G | It's lying quietly. And its head… | Gần hơn: đầu vuông hướng về máy quay, phun nước một lần | RECONSTRUCTION | G14 |
| 0-05 | 0:23 | 5.4 s | G | Then it comes at them, and… | Con vật lao tới, sóng trắng trước đầu. Cắt ở khung đầu tiên đầu cá chạm mạn tàu; khung rung 6 khung hình cùng tiếng gỗ va mạnh; sau đó 0,3 giây im lặng trước cú thứ hai ở 0-06 | RECONSTRUCTION | G3 |
| 0-06 | 0:29 | 7.4 s | G | Later it comes back from about… | Cú thứ hai: mũi tàu vỡ, gỗ bật ra; không thấy cá voi sau cú này | RECONSTRUCTION | G5 |
| 0-07 | 0:36 | 5.8 s | R | Chase survived, and he wrote down… | Trang tên sách 1821, đẩy chậm | 1821 · CREDIT: CHASE 1821, HARVARD LIBRARY VIA WIKIMEDIA COMMONS, PUBLIC DOMAIN | R1 |
| 0-08 | 0:42 | 5.0 s | 2D | About eighty-five feet. The ship itself… | Tàu hơn 87 ft nét đặc; cá nhà táng 85 ft nét đứt mọc ra cạnh tàu | 85 FT? · CHASE'S ESTIMATE · SHIP: A LITTLE OVER 87 FT | lengths A (ship, sperm-whale) |
| 0-09 | 0:47 | 3.8 s | R | This is the attack that helped… | Trang tên *Moby-Dick* bản in Mỹ 1851 (tờ 9 của bản scan) | MOBY-DICK, 1851 · CREDIT: HERMAN MELVILLE, 1851, VIA WIKIMEDIA COMMONS, PUBLIC DOMAIN | R7 |
| 0-10 | 0:50 | 15.0 s | 2D | But here's the problem. In one… | Plate lengths A thêm cá nhà táng 79 ft nét đặc; giữ tới hết câu hỏi, vạch 85 sáng nhẹ ở câu cuối | 79 FT · ONE CATCH DATASET · 85 FT? | lengths B |

### 1. The Case for Chase

| Cảnh | Bắt đầu | Dài | Loại | Lời bắt đầu bằng | Hình | Chữ trên màn hình | Tài sản |
|---|---:|---:|---|---|---|---|---|
| 1-01 | 1:06 | 8.2 s | R | Owen Chase was the Essex's first… | Trang tên sách, cận chữ "FIRST MATE OF SAID VESSEL" và "1821" | CREDIT: CHASE 1821, HARVARD LIBRARY VIA WIKIMEDIA COMMONS, PUBLIC DOMAIN | R1 |
| 1-02 | 1:14 | 14.2 s | R | He gives the whale's size in… | Trang 26 in sẵn (tờ 53 của bản scan) chứa câu "eighty-five feet" và "twenty rods"; toàn trang rồi cận câu được tô | "AS WELL AS I COULD JUDGE" · CREDIT NHƯ TRÊN | R2 |
| 1-03 | 1:28 | 8.6 s | 2D | He never says how he arrived… | Thẻ chữ trên nền tối | NO METHOD GIVEN · NO COMPARISON WITH THE SHIP | Thẻ chữ |
| 1-04 | 1:37 | 8.2 s | 2D | He did get closer looks. The… | Plate sơ đồ nhìn từ trên: tàu; vị trí con vật lúc đầu và lúc nổi lại cách khoảng một thân tàu | ABOUT ONE SHIP'S LENGTH · ILLUSTRATION | P1 (plate Python, qua `shots`) |
| 1-05 | 1:45 | 6.6 s | 2D | Even then, Chase wrote, it "gave… | Plate P1 thêm mũi tên lao vào tàu; câu trích hiện cạnh | "GAVE US AT FIRST NO ALARM" · ILLUSTRATION | P1 |
| 1-06 | 1:51 | 10.2 s | G | After that first blow, it came… | Con vật nằm sát mạn tàu, mặt nước động; đếm tỉ lệ trước khi nhận (tàu hơn 87 ft) | RECONSTRUCTION | G13 |
| 1-07 | 2:02 | 15.8 s | 2D | So for about a minute, there… | Tàu và lần lượt ba cỡ cá 52, 79, 85 ft đặt cạnh; 85 vẫn nét đứt | 52 · 79 · 85 FT · ILLUSTRATION | lengths C |
| 1-08 | 2:17 | 6.6 s | G | But it wasn't a calm minute.… | Cận lỗ thủng trên chiếc thuyền đang vá (khung khác của G1) | RECONSTRUCTION | G1 (lần dùng thứ hai) |
| 1-09 | 2:24 | 9.0 s | G | The ship was starting to settle… | Giữa hai cú: tàu thấp dần ở mũi, người ở máy bơm; con vật quẫy ở xa | BETWEEN THE TWO STRIKES · RECONSTRUCTION | G4 |
| 1-10 | 2:33 | 13.4 s | 2D | So the number we have comes… | Thẻ chữ tóm tắt, rồi mờ sang mặt biển | ONE SIZE ESTIMATE · NO METHOD RECORDED | Thẻ chữ |

### 2. The Problem With Distance

| Cảnh | Bắt đầu | Dài | Loại | Lời bắt đầu bằng | Hình | Chữ trên màn hình | Tài sản |
|---|---:|---:|---|---|---|---|---|
| 2-01 | 2:46 | 8.2 s | 3D | Out on open water, if there's… | Mặt biển trống từ độ cao boong tàu; không vật mốc | ILLUSTRATION | 3D-1 (hoặc plate biển sẵn có) |
| 2-02 | 2:55 | 9.4 s | 3D | Try a simple experiment. Take a… | Cá nhà táng 52 ft nằm ngang, cách khoảng 200 ft | 52 FT · ~200 FT AWAY · ILLUSTRATION | 3D-2 (hoặc plate silhouette) |
| 2-03 | 3:04 | 6.2 s | 3D | Now take an eighty-five-foot whale, and… | Con 85 ft vẽ nét đứt (giả định), cách 330 ft, cùng góc nhìn | HYPOTHETICAL 85 FT · 330 FT AWAY · ILLUSTRATION | 3D-2 (tiếp 2-02) |
| 2-04 | 3:10 | 6.2 s | 3D | From the same spot, those two… | Hai hình chồng gần khít trong khung nhìn | ALMOST THE SAME APPARENT LENGTH · ILLUSTRATIVE CALCULATION · ILLUSTRATION | 3D-2 (tiếp 2-02) |
| 2-05 | 3:16 | 16.2 s | 2D | That's just geometry. It assumes both… | Plate sơ đồ tia nhìn: mắt người, hai con ở 200 ft và 330 ft | ASSUMES SAME POSE · IGNORES WAVES · ILLUSTRATION | P2 (plate Python) |
| 2-06 | 3:32 | 5.4 s | 2D | And the distance was an estimate… | Thẻ trích dẫn trên nền tối | "ABOUT TWENTY RODS" · CHASE, 1821 | Thẻ chữ |
| 2-07 | 3:38 | 7.0 s | G | So if we can't check his… | Cá nhà táng sống bơi gần mặt nước, nhìn chéo | ILLUSTRATION | G12 |
| 2-08 | 3:45 | 9.8 s | 2D | And keep one claim in mind… | Nền tối; đường nét đứt của một hàm dưới thoáng hiện | 84 FT? · GUINNESS WORLD RECORDS · ILLUSTRATION OF THE CLAIM | P3 (plate hàm) |

### 3. The Longest in One Catch Dataset

| Cảnh | Bắt đầu | Dài | Loại | Lời bắt đầu bằng | Hình | Chữ trên màn hình | Tài sản |
|---|---:|---:|---|---|---|---|---|
| 3-01 | 3:55 | 11.0 s | G | In 2015, a team of researchers… | Cá nhà táng sống bơi (khung khác của G12), thẻ bài báo hiện góc dưới | "SIZING OCEAN GIANTS" · PEERJ, 2015 · ILLUSTRATION | G12 (lần dùng thứ hai) |
| 3-02 | 4:06 | 7.0 s | 2D | For sperm whales, the size data… | Plate sổ ghi kiểu bảng (chữ của mình, không tên người, không con dấu giả) | IWC WHALING RECORDS · ILLUSTRATION | P4 (plate sổ) |
| 3-03 | 4:13 | 12.2 s | 2D | In the study's own table, about… | Thanh 95% dừng ở khoảng 52 ft; dòng nhỏ ghi phần chữ của bài cho mức thấp hơn | 95% UNDER ~52 FT (TABLE 3) · TEXT GIVES A LOWER CUTOFF | bars |
| 3-04 | 4:25 | 6.6 s | 2D | The longest was about seventy-nine feet.… | Cá nhà táng 79 ft nét đặc trên thước | 79 FT · MALE · SOUTH PACIFIC · 1933 | lengths D |
| 3-05 | 4:32 | 7.4 s | 2D | So Chase's whale would be about… | Thêm 85 ft nét đứt cạnh 79 nét đặc; khoảng chênh sáng lên | 85 VS 79: ABOUT +6 FT | lengths E |
| 3-06 | 4:39 | 15.4 s | 2D | Six feet doesn't sound like much.… | Hai khối nặng ghi rõ hai mốc: con 52 ft là 1, con 85 ft là 4,4 | 52 FT → 85 FT: ×4.4 · SAME SHAPE AND DENSITY ASSUMED | bars |
| 3-07 | 4:54 | 3.8 s | 2D | Now, can we trust those records?… | Plate sổ P4, vài con số bắt đầu rung | ILLUSTRATION | P4 |
| 3-08 | 4:58 | 17.0 s | 2D | The 2015 team warns that Soviet… | Plate sổ P4b: hàng mẫu (không phải hàng 1933) có số con lớn tụt xuống, số con nhỏ nhảy lên vạch tối thiểu | SOVIET WHALING · LENGTHS MISREPORTED · ILLUSTRATION | P4b |
| 3-09 | 5:15 | 13.4 s | 2D | A separate study, also from 2015,… | Thẻ ý kiến có ghi tên: tên bài, tác giả, một câu trích ngắn; không vẽ phân bố | IVASHCHENKO & CLAPHAM, 2015: JAPANESE LENGTH DATA FOR FEMALE SPERM WHALES "NOT CREDIBLE" | Thẻ chữ |
| 3-10 | 5:28 | 13.4 s | R | So some big whales may have… | Tranh in đá Currier, đẩy chậm, chèn vào giữa đoạn 2D dài | SPERM WHALING, C. 1852 · CREDIT: NATHANIEL CURRIER, BROOKLYN MUSEUM, PUBLIC DOMAIN | R3 |
| 3-11 | 5:42 | 6.2 s | 2D | The records don't settle it either… | Chuyển sang đường nét đứt của hàm (gọi lại 2-08) | — | P3 (tiếp sang 4-01) |

### 4. The Jaw in London

| Cảnh | Bắt đầu | Dài | Loại | Lời bắt đầu bằng | Hình | Chữ trên màn hình | Tài sản |
|---|---:|---:|---|---|---|---|---|
| 4-01 | 5:48 | 16.6 s | 2D | Guinness World Records lists the largest… | Hàm 16 ft 5 in nét đứt cạnh người 6 ft; thân 84 ft nét đứt mọc ra quanh hàm | 16 FT 5 IN · 84 FT AS LISTED BY GUINNESS · ILLUSTRATION OF THE CLAIM · ASSUMED SCALE: 6 FT PERSON | P3 (tiếp 3-11) |
| 4-02 | 6:05 | 2.2 s | 2D | That's almost Chase's number.… | Hai vạch nét đứt cạnh nhau, ghi rõ ai nói số nào | 84 FT · GUINNESS CLAIM · 85 FT · CHASE'S ESTIMATE | lengths F |
| 4-03 | 6:07 | 4.6 s | 2D | So where does the eighty-four come… | Thẻ nguồn | GUINNESS: NO SOURCE GIVEN | Thẻ chữ |
| 4-04 | 6:11 | 10.6 s | 2D | The 2015 study mentions what looks… | Thẻ nguồn thứ hai | 2015 STUDY: "PURPORTED" · CITES A 1995 BOOK | Thẻ chữ |
| 4-05 | 6:22 | 17.8 s | 2D | The two sources name different museums.… | Hai tên bảo tàng; dòng thời gian tên đổi năm 1992 | BRITISH MUSEUM (NATURAL HISTORY) → NATURAL HISTORY MUSEUM, 1992 | Thẻ chữ |
| 4-06 | 6:40 | 10.2 s | R | We looked for the museum's own… | Ảnh thật một bộ đầu cá nhà táng ở bảo tàng Đại học Nagoya | A SPERM WHALE HEAD SPECIMEN, NAGOYA · NOT THE LONDON JAW · PHOTO: KKPCW (KYU3), CC BY-SA 4.0, VIA WIKIMEDIA COMMONS | R5 |
| 4-07 | 6:50 | 15.0 s | 2D | And even if the jaw is… | Plate hàm nét đứt nhân theo tỉ lệ thành thân, ghi tỉ lệ là giả định | ASSUMED PROPORTIONS · ILLUSTRATION OF THE CLAIM | P3b |
| 4-08 | 7:05 | 7.0 s | 2D | So the jaw may well be… | Hàm vẫn nét đứt, thân nét đứt mờ đi | 84 FT · UNVERIFIED | P3b |

### 5. So, Could It Be 85 Feet?

| Cảnh | Bắt đầu | Dài | Loại | Lời bắt đầu bằng | Hình | Chữ trên màn hình | Tài sản |
|---|---:|---:|---|---|---|---|---|
| 5-01 | 7:12 | 5.8 s | 2D | So, could the whale that sank… | Gọi lại plate lengths A (lần dùng thứ hai) | 85 FT? · CHASE'S ESTIMATE | lengths A |
| 5-02 | 7:18 | 7.0 s | G | Here's what we know. A sperm… | Mũi tàu vỡ, khung rộng hơn (lần dùng thứ hai của G5) | RECONSTRUCTION | G5 |
| 5-03 | 7:25 | 13.8 s | 2D | Here's what we don't. Owen Chase… | Ba thẻ hiện lần lượt | CHASE'S ESTIMATE 85 · ONE DATASET 79 · JAW CLAIM 84, UNVERIFIED | Thẻ chữ |
| 5-04 | 7:39 | 9.0 s | 2D | So could a sperm whale really… | Vạch 85 vẫn nét đứt, không đổi sang nét đặc | OPEN QUESTION | lengths G |
| 5-05 | 7:48 | 2.6 s | G | Chase might have been right.… | Lưng cá voi ở xa (lần dùng thứ hai của G2) | RECONSTRUCTION | G2 |
| 5-06 | 7:50 | 7.8 s | G | He might have been off by… | Gần hơn: đầu vuông hướng về máy quay (lần dùng thứ hai của G14) | RECONSTRUCTION | G14 |

### 6. How Do You Sink a Ship?

| Cảnh | Bắt đầu | Dài | Loại | Lời bắt đầu bằng | Hình | Chữ trên màn hình | Tài sản |
|---|---:|---:|---|---|---|---|---|
| 6-01 | 7:58 | 9.8 s | G | And whatever its size, it did… | Giữa hai cú: tàu thấp mũi, người ở máy bơm (lần dùng thứ hai của G4) | AFTER THE FIRST HIT · RECONSTRUCTION | G4 |
| 6-02 | 8:08 | 11.4 s | 2D | Then the whale came back. The… | Plate P1b nhìn từ trên: tàu 3 knot, cá voi 6 knot, va vào mũi | SHIP ~3 KNOTS · WHALE ~6 KNOTS · CHASE'S ESTIMATES · ILLUSTRATION | P1b |
| 6-03 | 8:19 | 10.6 s | G | As the ship filled and began… | Hai khung: tàu đang nghiêng, người đẩy thuyền từ mạn tàu xuống nước; rồi tàu lật hẳn sang mạn | RECONSTRUCTION | G6a, G6b |
| 6-04 | 8:30 | 9.8 s | G | The other two boats had been… | Hai thuyền chèo về, xác tàu nằm nghiêng phía sau; ba thuyền | RECONSTRUCTION | G7 |
| 6-05 | 8:40 | 7.4 s | G | The wreck stayed afloat for two… | Người cắt lỗ qua sàn xác tàu, chuyền bánh mì từ thùng bên dưới lên thuyền | RECONSTRUCTION | G8 |
| 6-06 | 8:47 | 9.8 s | 2D | It wasn't the only time. In… | Thẻ nguồn tự dựng: tên báo, ngày, câu trích ngắn | LITTELL'S LIVING AGE, NOV. 29, 1851 · "A SHIP SUNK BY A WHALE" | R4 (thẻ chữ tự dựng) |
| 6-07 | 8:57 | 9.8 s | 3D | Scientists have suggested several jobs for… | Mặt cắt đầu cá nhà táng: túi dầu, phần "junk" và các vách mô | ILLUSTRATION | 3D-3 (hoặc sơ đồ 2D hai trạng thái) |
| 6-08 | 9:07 | 8.6 s | G | In 1997, a pilot flying over… | Nhìn từ trên cao: hai con đực lao vào nhau và va trán | ILLUSTRATION | G9 |
| 6-09 | 9:15 | 9.0 s | 3D | And a 2016 computer model suggests… | Hai trạng thái của cùng mặt cắt, cùng lực va: có vách mô và không có; màu ứng suất trên sọ | SCHEMATIC · MODELED SKULL STRESS, SAME LOAD · BASED ON A COMPUTER MODEL · ILLUSTRATION | 3D-3 |
| 6-10 | 9:24 | 7.8 s | 2D | Chase himself was sure the attack… | Thẻ trích dẫn trên nền tối | "DECIDED, CALCULATING MISCHIEF" · CHASE'S OPINION | Thẻ chữ |

### 7. Next Time

| Cảnh | Bắt đầu | Dài | Loại | Lời bắt đầu bằng | Hình | Chữ trên màn hình | Tài sản |
|---|---:|---:|---|---|---|---|---|
| 7-01 | 9:32 | 5.4 s | G | Next time: the animal sperm whales… | **GIỮ LẠI, không dựng** cho tới khi có nguồn OG08. Dự kiến: cá nhà táng lặn xuống bóng tối | ILLUSTRATION | G10 (chờ) |
| 7-02 | 9:37 | 5.4 s | G | The giant squid. And the long,… | **GIỮ LẠI, không dựng** cho tới khi có nguồn OG08. Dự kiến: xúc tu mờ trong ánh sáng yếu | ILLUSTRATION | G11 (chờ) |

## Tư liệu thật (R): người dùng cho tải 25/12/2026, đã tải R1, R2, R3, R5, R7 vào `research/sources/og18/media/` kèm `rights.json`

| Mã | Tư liệu | Nguồn | Quyền | Dùng ở |
|---|---|---|---|---|
| R1, R2 | Sách Chase 1821: trang tên sách (tờ 28) và trang 26 in sẵn (tờ 53) có câu "eighty-five feet". Đã tải 25/12/2026 vào `research/sources/og18/media/`. Bản scan là cuốn sách có ghi chú viết tay của Herman Melville (Houghton *AC85.M4977.R821c); mỗi ảnh có sẵn dòng ghi công của Harvard ở dưới. Dấu [Pg 27] của Gutenberg sai với bản này | [Wikimedia Commons, bản scan của Thư viện Harvard](https://commons.wikimedia.org/wiki/File:Narrative_of_the_Most_Extraordinary_and_Distressing_Shipwreck_of_the_Whale-Ship_Essex.djvu) | Public domain ở Mỹ (in trước 1931), kèm Public Domain Mark. Cần xem bản gốc ở Harvard có điều khoản số hóa riêng không. Số trang 27 lấy theo Gutenberg, phải đối chiếu với bản scan | 0-07, 1-01, 1-02. Ghi công: "Chase 1821, Harvard Library via Wikimedia Commons, public domain" |
| R3 | "The Sperm Whale in a Flurry", Nathaniel Currier, 1852, Bảo tàng Brooklyn | [Commons](https://commons.wikimedia.org/wiki/File:Brooklyn_Museum_-_The_Sperm_Whale_in_a_Flurry_-_Nathaniel_Currier.jpg) | Public domain; trang ghi "no known copyright restrictions". Ảnh chỉ 768×571, chỉ dùng cỡ nhỏ hoặc đẩy chậm. Ghi năm là "c. 1852" | 3-10. Ghi công: "Nathaniel Currier, Brooklyn Museum, public domain" |
| R5 | Bộ đầu cá nhà táng có hàm dưới, bảo tàng Đại học Nagoya | [Commons](https://commons.wikimedia.org/wiki/File:Skeletal_specimen_of_sperm_whale_head.jpg) | CC BY-SA 4.0, cho phép dùng thương mại. Ghi công "Photo: KKPCW (Kyu3), CC BY-SA 4.0, via Wikimedia Commons" kèm đường dẫn nguồn và giấy phép trong phần mô tả; ghi rõ thay đổi (cắt khung) và để bản đã sửa cùng giấy phép. Gọi là "head specimen" trừ khi thấy rõ hàm dưới | 4-06 |
| R7 | Trang tên *Moby-Dick* bản in Mỹ 1851, tờ 9 của bản scan | [Commons, File:Moby-Dick_(1851)_US_edition.djvu](https://commons.wikimedia.org/wiki/File:Moby-Dick_(1851)_US_edition.djvu), [tờ 9 trên Wikisource](https://en.wikisource.org/wiki/Page:Moby-Dick_(1851)_US_edition.djvu/9). Đã tự mở: tác giả Herman Melville; nguồn Internet Archive `mobydickorwhale01melv`; tờ 9 ghi "NEW YORK: HARPER & BROTHERS … 1851" | Public domain (in 1851). Ghi công: "Herman Melville, 1851, via Wikimedia Commons, public domain" | 0-09 |

R4 là thẻ nguồn tự dựng (cảnh 6-06), dẫn *Littell's Living Age* 29/11/1851 bằng chữ của mình, không cần tải ảnh.

## Tranh và clip tạo bằng AI (G): cần người dùng duyệt danh sách

Làm như tập 2: tranh bằng ChatGPT, clip bằng Gemini, giữ nguyên dấu Gemini. Mỗi tệp được nhận hay loại ghi vào README trong `research/sources/og18/generated/`.

| Mã | Loại | Nội dung | Kiểm trước khi nhận |
|---|---|---|---|
| G1 | Tranh | Chase vá tấm vải lên chiếc thuyền săn lật ngửa trên boong, buổi sáng, biển lặng | Thuyền săn đúng kiểu đầu thế kỷ 19; không thấy rõ mặt |
| G2 | Clip | Lưng cá nhà táng nổi ở xa, nằm yên, đầu hướng về máy quay | Đầu vuông đặc trưng; không có tàu hiện đại |
| G3 | Clip | Cá nhà táng lao vào mạn tàu, sóng trắng trước đầu, tới khung đầu tiên đầu cá chạm mạn | Phải có khung chạm để cắt ở cảnh 0-05; không vỡ hình |
| G4 | Tranh | Tàu buồm thấp dần ở mũi, người ở máy bơm; cá voi quẫy ở xa | Tàu ba cột buồm |
| G5 | Tranh | Mũi tàu vỡ, gỗ bật ra; **không** có cá voi | Không có cá voi trong khung |
| G6a | Tranh | Tàu đang nghiêng, người đẩy thuyền từ mạn tàu xuống nước | Tàu chưa lật |
| G6b | Tranh | Tàu đã lật hẳn sang mạn, thuyền nhỏ cách vài thân thuyền | Thứ tự sau G6a |
| G7 | Tranh | Hai thuyền chèo về, xác tàu nằm nghiêng phía sau; ba thuyền | Đúng ba thuyền |
| G8 | Tranh | Người cắt lỗ qua sàn xác tàu, chuyền bánh mì từ thùng bên dưới lên thuyền | Không kéo cả thùng; không cảnh đói khát |
| G9 | Clip | Nhìn từ trên cao: hai cá nhà táng đực lao vào nhau, va trán | Nhãn ILLUSTRATION; không giả cảnh quay thật |
| G10 | Clip | Cá nhà táng lặn xuống bóng tối | **Giữ lại**, chỉ làm khi đã có nguồn OG08 |
| G11 | Tranh | Xúc tu mực khổng lồ mờ trong ánh sáng yếu | Như G10 |
| G12 | Clip | Cá nhà táng sống bơi gần mặt nước, nhìn chéo | Đầu, vây lưng gù, đuôi đúng loài |
| G13 | Tranh | Cá nhà táng nằm sát mạn tàu, mặt nước động | Đếm tỉ lệ: tàu hơn 87 ft, con vật dài cỡ 52–85 ft |
| G14 | Clip | Gần hơn G2: đầu vuông hướng về máy quay, phun nước một lần | Đầu và lỗ phun đúng loài (lỗ phun lệch bên trái phía trước đầu) |

## Cảnh 3D (Blender 5.3.1, đã cài bản portable, biến `BLENDER`)

| Mã | Cảnh | Cần làm |
|---|---|---|
| 3D-1 | Mặt biển trống nhìn từ độ cao boong tàu | Cảnh mới, dùng biển sẵn có trong `blender/ocean/`. Phương án rẻ: plate biển sẵn có |
| 3D-2 | Hai cá nhà táng 52 ft ở khoảng 200 ft và 85 ft (nét đứt, giả định) ở 330 ft, cùng góc nhìn | **Cần mô hình cá nhà táng mới**, chưa có trong `blender/creature/`. Phương án rẻ: plate silhouette đúng tỉ lệ vẽ bằng Python |
| 3D-3 | Mặt cắt đầu cá nhà táng: túi dầu, phần "junk", các vách mô; hai trạng thái ứng suất cùng lực va | Cần mô hình đầu có lớp bên trong; dựa theo mô tả giải phẫu trong bài 2016, không chép hình của bài. Phương án rẻ: sơ đồ 2D hai trạng thái |

Theo skill `ocean-shot-look`, mỗi cảnh 3D phải làm mẫu, cho Codex và một agent mới chấm mù, rồi mới vẽ đủ khung.

## Plate vẽ bằng Python (P), thay cho mã Remotion mới

Theo góp ý của Codex: vẽ sẵn thành ảnh bằng Python (như `season_strip.py`, `wire_body.py` của tập 2) rồi chiếu qua kiểu cảnh `shots` có sẵn, chữ đặt bằng `texts`. Không sửa `src/`, nên các cảnh của tập 1 và tập 2 không bị đánh dấu là cũ.

| Mã | Plate | Ghi chú |
|---|---|---|
| P1, P1b | Sơ đồ nhìn từ trên: tàu, vị trí cá voi, mũi tên, tốc độ | Nhãn ILLUSTRATION |
| P2 | Sơ đồ tia nhìn: mắt người, hai con ở 200 ft và 330 ft | Vẽ đúng tỉ lệ khoảng cách |
| P3, P3b | Hàm dưới 16 ft 5 in cạnh người 6 ft, thân 84 ft nét đứt | Vẽ đúng tỉ lệ; hàm luôn nét đứt và mang nhãn ILLUSTRATION OF THE CLAIM. Bộ kiểm không đo được độ dài trên plate, nên phải tự đo bằng code khi vẽ |
| P4, P4b | Sổ ghi kiểu bảng, chữ của mình | Không tên người, không con dấu, không hàng 1933 |

Bản đồ M1 đã bỏ: mở đầu bằng cảnh vá thuyền, ngày và vị trí ghi đè lên hình.

## Âm thanh

- Mở đầu: biển và gió, tiếng búa gõ nhẹ; tiếng nước dồn khi con vật lao tới. Cú đầu (0-05): cắt ở khung chạm, tiếng gỗ va mạnh cùng 6 khung rung, rồi 0,3 giây im lặng. Cú hai (0-06): tiếng gỗ vỡ, không tiếng cá voi.
- Chương số liệu: nền trầm, không nhạc dâng khi nói 85 ft.
- Không nhạc "phản diện" hay tiếng gầm cho cá voi. Câu "decided, calculating mischief" đọc trên nền im.
- Ghép xong đo đỉnh âm thanh cả phim, giữ dưới khoảng −1,5 dBFS.

## Số trên hình cần thêm vào `facts`

Đã thêm vào sổ khẳng định: C34 (1851), C35 (c. 1852), C36 (+6 ft), C37 (người 6 ft); ×4,4 là C20, 1992 là C25. Khi viết JSON phải đưa tất cả vào `facts`. Con số 11,6 m đã bỏ khỏi hình vì lời đọc không nói tới.

## Cần người dùng quyết

1. Cho phép tải R1/R2 (bản scan sách Chase), R3 (tranh Currier c. 1852), R5 (ảnh đầu cá nhà táng ở Nagoya), R7 (trang tên *Moby-Dick* 1851).
2. Duyệt danh sách tranh và clip AI G1–G14 (G10, G11 giữ lại chờ nguồn OG08).
3. Cảnh 3D-1, 3D-2, 3D-3: làm bằng Blender (cần mô hình cá nhà táng mới, dùng lại được cho OG01, OG11, OG20), hay dùng phương án rẻ bằng plate 2D.
