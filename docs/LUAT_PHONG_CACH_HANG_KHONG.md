# Luật phong cách: KEY hàng không và cỗ máy thời Chiến tranh Lạnh

Ngày: **28/12/2026**. Viết từ lượt chấm mù 3 khung mẫu (`research/evidence/hang_khong/khung_mau_cham_mu.md`) và các báo cáo 11, 12, 14. Chưa áp vào tập nào, nên các con số dưới đây là điểm xuất phát, sẽ chỉnh sau lượt chấm mù tập 1.

Luật chung của dự án vẫn áp dụng (`docs/QUY_TRINH.md`): lời và chữ trên hình là tiếng Anh Mỹ, số nào lên hình cũng phải có nguồn, hình AI ghi ILLUSTRATION hoặc RECONSTRUCTION.

## 1. Kênh trông thế nào

**Phim thật của chính phủ Mỹ, đặt cạnh bản vẽ kỹ thuật gốc, và bản vẽ được làm cho chuyển động.**

| Kênh | Hình chính | Ta khác ở đâu |
|---|---|---|
| Airspeed | 3D cơ khí và phim lưu trữ | Ta không làm 3D giống thật |
| Mustard | 3D dựng riêng | Không cạnh tranh mặt này |
| Found And Explained | Phim lưu trữ và lời đọc | Ta thêm bản vẽ, trang báo cáo gốc và chuyển động cơ chế |

Câu hỏi của mỗi tập là **bài toán kỹ thuật quyết định số phận cỗ máy**. Mọi hình phải phục vụ bài toán đó.

## 2. Năm loại cảnh

| Loại | Dùng khi | Luật |
|---|---|---|
| **A. Phim tràn khung** | Phần lớn thời lượng, nhất là mở đầu và cao trào | Phim chiếm cả khung, tối đa **một** nhãn ngắn và nhãn nguồn. Không cột chữ, không bảng |
| **B. Bản vẽ chuyển động** | Giải thích cơ chế | Lấy hình vẽ trong báo cáo NASA/NACA, tô lại màu, làm chuyển động đơn giản: cong, xoắn, mũi tên lực, dòng khí. Không chỉ đặt 3 dòng chữ cạnh hình tĩnh |
| **C. Trang tài liệu gốc** | Trích một câu, một con số từ báo cáo | Phóng to đúng câu đó, tô sáng, phần còn lại mờ đi. Một trích dẫn mỗi cảnh |
| **D. Thẻ thông số** | Giới thiệu cỗ máy, so sánh số | Tối đa 4 dòng, hiện dần theo lời đọc, giữ không quá khoảng 6 giây |
| **E. Bản đồ, sơ đồ hành trình** | Nơi xảy ra, đường bay | Cùng nền lưới xanh, nét màu hổ phách cho đường chính |

**Mỗi cảnh một ý.** Nếu một khung cần hơn 3 thành phần chữ, tách thành nhiều cảnh. Khung X-29 mẫu bị chấm thấp vì nhồi hình vẽ, phim, đồ thị và 3 bước vào một khung.

## 3. Chữ trên hình

Đo ở khung 1920×1080. Mọi chữ phải đọc được khi thu về 640×360.

| Thành phần | Cỡ tối thiểu | Ghi chú |
|---|---:|---|
| Tiêu đề cảnh | 56 px | Chữ in hoa, tối đa 6 từ |
| Chữ thân, chú thích | 28 px | Tối đa 12 từ một dòng, 2 dòng |
| Nhãn trên phim | 28 px | Tối đa 4 từ, nền hổ phách |
| Nhãn nguồn | 20 px | Bản mẫu dùng 17 px và bị chê khó đọc |
| Số trên trục đồ thị | 24 px | Đồ thị scan nhỏ thì vẽ lại, không dán nguyên |

- Không xuống dòng giữa cụm từ: dùng gạch nối không ngắt (`&#8209;`) và khoảng trắng không ngắt.
- Che số hiệu hình (Figure 8396…) và số trang của bản scan, vì trông như số liệu.

## 4. Màu và chữ

Lấy từ `research/scripts/hang_khong/khung_mau/style.css`.

| Vai trò | Giá trị |
|---|---|
| Nền | `#0a1520`, lưới 200 px và 40 px màu `rgba(140,200,255,.11)` và `.045` |
| Chữ chính | `#d6ecff` |
| Nét bản vẽ | Xanh sáng, hòa trộn kiểu `screen` |
| Nhấn | `#ffb341` hổ phách, **chỉ một chỗ nhấn mỗi cảnh** |
| Chữ | Bahnschrift cho tiêu đề và thân, Consolas cho nhãn và thông số |

**Chưa kiểm chứng:**
- Bahnschrift và Consolas là font đi kèm Windows. Chưa kiểm điều khoản dùng trong video kiếm tiền.
- Máy Linux của studio không có hai font này. Muốn thay bằng font mã nguồn mở thì phải xin tải.

## 5. Phim lưu trữ

**Thứ tự nguồn:**
1. NASA (images.nasa.gov, NTRS).
2. Phim NASA, Hải quân, USAF, DOE đã lên Commons với nhãn PD-USGov. Vẫn đọc trang của từng file.
3. DVIDS.
4. NARA: chỉ dùng phim do cơ quan nhà nước quay.

**Không dùng:**
- Phim nhà thầu bị NARA gắn cờ "Restricted – Possibly (copyright)".
- Bản bán lại của Periscope Film.
- Thời sự Paramount, Movietone.

**Độ phân giải:**
- Phim 720p trở lên (CID 1440×1080, X-15 1280×720) được chiếu tràn khung.
- Phim SD (240p–480p) không phóng quá 2 lần. Đặt trong khung có viền trên nền lưới, kèm nhãn năm.
- Phim 4:3: cắt thành 16:9 nếu vật chính vẫn nằm trọn trong khung. Nếu không, đặt trên nền lưới, không dùng viền đen.

**Chọn đoạn:**
- Cảnh mở đầu phải là phim chuyển động, tốt nhất là đúng khoảnh khắc của bài toán (CID: dao cắt cánh xé động cơ).
- Cảnh phải cho thấy điều lời đọc nói. Khung X-15 mẫu bị chê vì nói "phóng" mà không thấy cả B-52 lẫn lúc thả.
- Một đoạn phim không dùng quá hai lần trong tập.

## 6. Nhãn nguồn

Mọi cảnh phim và tài liệu đều có nhãn nguồn tra lại được. Mẫu theo khung CID:

```
NASA FILM · "CONTROLLED IMPACT DEMONSTRATION" · 1984 · PUBLIC DOMAIN
NASA TM-100445 (1988), FIG. 5, RECOLORED
NASA FILM "X-15 DOCUMENTARY" · NASA ID NDTV001077
```

- Thứ tự: cơ quan, loại, tên phim hoặc mã báo cáo, năm, mã lưu trữ nếu có.
- Hình đã tô màu hoặc vẽ lại thì ghi RECOLORED hoặc REDRAWN.
- Mỗi nhãn phải có dòng tương ứng trong `rights.json`.

## 7. Con số

- **Ghi rõ phạm vi.** "Mach 2.1" phải đi kèm THIS FLIGHT hay RECORD. Khung X-15 mẫu bị bắt lỗi đúng chỗ này.
- **Đơn vị Mỹ đi trước** (ft, mph, knots, lb). Đơn vị mét chỉ thêm khi cần.
- **Lấy số từ báo cáo gốc.** Lời liên lạc trong phim chỉ là nguồn phụ và phải đối chiếu nhật ký chuyến bay (như 33.000 ft trong phim X-15, chưa đối chiếu).
- **Giải thích từ chuyên môn ngay trên hình**, ví dụ "8 ROCKET CHAMBERS", không chỉ "EIGHT".

## 8. Chuyển động và 3D

- Chuyển động chính nằm trên bản vẽ 2D: hình cong, xoắn, dòng lực. Ở mặt này kênh 3D đang hơn ta, nên đây là việc phải làm tốt nhất.
- 3D chỉ dùng dạng khung dây hoặc bản vẽ, không làm vật liệu giống thật. 3D giống thật là điểm yếu từ Ocean Giants.
- Tranh hoặc clip AI chỉ bù chỗ thiếu phim, ghi ILLUSTRATION hoặc RECONSTRUCTION, không dùng cho cảnh có số liệu.

## 9. Nhịp

- Không giữ ảnh tĩnh quá khoảng 7 giây. Thẻ thông số tối đa khoảng 6 giây.
- Chữ và số chỉ hiện khi lời đọc nhắc tới.
- Cảnh kết và lời hẹn tập sau cần ít nhất hai hình.

## 10. Phù hiệu và bảo trợ

- Không dùng logo NASA hay phù hiệu quân chủng làm nhận diện kênh.
- Không viết câu ngụ ý NASA hay Bộ Quốc phòng bảo trợ.
- Thumbnail: tránh phù hiệu, số hiệu đuôi và số hiệu thân tàu nổi bật, theo đề nghị của DVIDS khi dùng để quảng bá.
- Mô tả video ghi câu miễn trừ: tư liệu của chính phủ Mỹ, không có sự bảo trợ.

## 11. Kiểm trước khi dựng và sau khi dựng

1. Mỗi cảnh chỉ có một ý. Nói được ý đó trong một câu.
2. Thu khung về 640×360 và đọc được mọi chữ.
3. Có nhãn nguồn, và nhãn đó có trong `rights.json`.
4. Mọi số trên hình đều có trong `facts`, có phạm vi và đơn vị.
5. Đối chiếu phim với lời đọc: hình phải cho thấy điều lời nói.
6. Không đoạn phim, hình vẽ nào dùng quá hai lần.
7. Chấm mù bản cuối bằng hai người chấm mới (một Claude, một Codex), có bản cỡ điện thoại. Muốn so với đối thủ thì cần người dùng chụp khung hình kênh đối thủ.
