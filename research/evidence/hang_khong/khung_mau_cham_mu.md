# Khung hình mẫu và chấm mù: KEY hàng không

Ngày: **28/12/2026**. Người dùng đã chốt KEY hàng không và cho tải 5 file ở [báo cáo 12](../../reports/12_kiem_vong_2_hang_khong.md) mục 6.

## 1. Đã tải

Mọi file nằm ở `research/sources/hang-khong/tai-ve/`; thư mục `research/sources/hang-khong/` không đưa vào git.

| File | Nguồn | Đã tải | Ghi chú |
|---|---|---:|---|
| M2-F2 dao động ngang, 1966 | Commons, NASA Dryden, Public domain | 1,85 MB | Mã SHA-1 khớp Commons. 640×480 |
| X-29 bay thử, cuối thập niên 1980 | Commons, NASA, Public domain | 1,31 MB | Mã SHA-1 khớp Commons. 320×240, rất nhỏ |
| NASA-TM-100445 (1988) | NTRS | 0,83 MB | 15 trang scan fax, không có lớp chữ |
| X-15 Documentary, phụ đề và thông tin file | images.nasa.gov | 0,05 MB | Dùng phụ đề để tìm đúng đoạn cắt |
| X-15 Documentary, đoạn 4:59–5:19 | images.nasa.gov, bản medium (thực ra là 1280×720) | khoảng 6 MB, ước tính | ffmpeg đọc theo đoạn, không tải cả file 553 MB |
| CID 1984, đoạn 9:05–9:25, camera đuôi | Commons, bản 1080p (1440×1080) | 23,06 MB | Chỉ lấy phần đầu file, mục lục Cues và đúng khoảng byte 8:59–9:29. Mốc Cues cách nhau 30 giây nên phải lấy 30 giây cho 20 giây cần dùng |
| Ảnh thu nhỏ của phim CID | Commons | 0,99 MB | 57 ảnh nhỏ để tìm lúc máy bay đâm |

**Tổng khoảng 34 MB**, nhiều hơn mức 22 MB đã ước khi xin phép. Phần dư là đoạn CID: mốc Cues của file cách nhau 30 giây. Ngoài ra Wikimedia trả lỗi 429 khi ffmpeg tua bằng nhiều yêu cầu nhỏ, nên phải đổi sang cách đọc khoảng byte.

## 2. Ba khung mẫu

Kiểu "bản vẽ kỹ thuật + phim lưu trữ": nền lưới xanh đậm, hình vẽ NASA tô lại màu xanh sáng, chú thích màu hổ phách, nhãn nguồn trên mỗi hình.

| Khung | Phim | Lớp bản vẽ, chữ |
|---|---|---|
| X-15, phóng từ trên không | X-15 dưới cánh B-52, lúc thả | Mốc thời gian lấy từ lời liên lạc trong phim: thả, 8 buồng đốt cháy, leo lên 33.000 ft; Mach 2.1 của chuyến này theo lời bình phim |
| CID 1984 | Camera đuôi lúc dao cắt cánh xé động cơ, lửa bắt đầu bùng | Bảng thông số, câu hỏi "Can treated fuel prevent a fireball?", hai vòng chú thích |
| X-29, cánh tự xoắn | Clip NASA nhìn từ dưới lên | Hình 5 (mặt bằng X-29) và hình 2 (dữ liệu bay chỉ tới khoảng 45% áp suất động gây mất ổn định) của NASA-TM-100445, tô lại màu; 3 bước giải thích |

- **File ảnh:** `research/sources/hang-khong/khung-mau/frame_*.png` là bản 1 (bản đã chấm); `frame_*_v2.png` là bản 2 (sửa chữ sau khi chấm).
- **Mã:** `research/scripts/hang_khong/khung_mau/*.html` và `style.css`. Dựng lại bằng Chrome chạy ngầm:

  ```bash
  chrome --headless=new --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --user-data-dir=<thư mục tạm> --window-size=1920,1080 --screenshot=<file.png> file:///<đường dẫn>/frame_cid.html
  ```

- **Script phụ, chỉ dùng thư viện chuẩn:**
  - `pdf_ccitt_pages.py` tách trang scan fax trong PDF ra TIFF; ffmpeg đổi tiếp sang PNG.
  - `webm_ranges.py` tìm khoảng byte của một đoạn WebM từ phần đầu file và mục lục Cues.

## 3. Chấm mù (bản 1)

Hai người chấm độc lập: Codex (gpt-6.2-sol, effort high) và một agent Claude mới. Cả hai chỉ được mở 6 file ảnh (3 khung, mỗi khung kèm bản cỡ điện thoại 640×360), không được xem báo cáo hay mã, không dùng web.

| Khung | Codex | Claude mới |
|---|---:|---:|
| X-15 | 7 | 5 |
| CID | 8 | 7,5 |
| X-29 | 7,5 | 5,5 |
| **Cả bộ** | **7,5** | **6** |
| Nhất quán phong cách | 9 | 8 |

Điểm chi tiết theo 6 tiêu chí:

| Tiêu chí | X-15 (Codex / Claude) | CID | X-29 |
|---|---|---|---|
| Giống kênh tài liệu chuyên nghiệp | 7 / 6 | 8 / 7 | 8 / 6 |
| Cảm giác phim thật | 9 / 7 | 9 / 9 | 8 / 6 |
| Hiểu ý trong 3 giây | 7 / 6 | 8 / 7 | 7 / 4 |
| Chữ đọc được trên điện thoại | 5 / 5 | 6 / 6 | 6 / 4 |
| Đáng tin, có nguồn | 6 / 4 | 7 / 8 | 8 / 8 |
| Muốn xem tiếp | 7 / 5 | 9 / 9 | 7 / 6 |

Điểm của lượt chấm này không so trực tiếp được với điểm chấm Ocean Giants, vì đề bài và người chấm khác nhau.

**Hai người chấm cùng nói:**
- **CID là khung mạnh nhất:** phim thật ngoạn mục, dữ kiện đúng, chú thích rõ.
- **Điểm yếu lớn nhất: chữ đang làm thay việc kể chuyện.** Cột chữ chiếm một phần tư khung, cộng bảng, mốc thời gian, nhiều thành phần cùng lúc. Kênh mạnh để phim chạy tràn khung, mỗi cảnh một ý, một nhãn ngắn.
- **Chữ nhỏ khó đọc trên điện thoại**, nhất là đồ thị và dòng nguồn.
- **Khung X-29 quá dày:** nên tách thành 2–3 nhịp và làm chuyển động cánh võng rồi xoắn, thay cho 3 dòng chữ.
- **Khung X-15 không cho thấy "phóng":** cần cảnh rộng có cả B-52 lẫn X-15, hoặc chính lúc thả.
- **Nhãn nguồn của phim X-15 và X-29 quá chung chung.** Nhãn của CID là mẫu nên theo.

**Lỗi chữ, số do người chấm bắt và đã sửa ở bản 2 (chưa chấm lại):**

| Khung | Trước | Sau | Lý do |
|---|---|---|---|
| X-15 | TOP SPEED, PER NASA FILM | THIS FLIGHT, PER NASA FILM | Mach 2.1 dễ bị hiểu là kỷ lục của X-15 (kỷ lục là khoảng Mach 6,7) |
| X-15 | ROCKET LIT | 8 ROCKET CHAMBERS LIT | Người xem không hiểu "eight" là gì |
| X-15 | NASA FILM · X-15 DOCUMENTARY | Thêm mã NASA NDTV001077 | Nguồn phải tra lại được |
| CID | Can the fuel stop the fireball? | Can treated fuel prevent a fireball? | Câu cũ sai nghĩa |
| CID | On the ground, by radio | Remote-piloted | Ngắn, không xuống dòng |
| CID | (không có) | TAIL CAMERA, LOOKING FORWARD | Thân máy bay dễ bị nhìn thành tên lửa |
| X-29 | Flight data stopped at 45%… | Flight tests reached only about 45% of the divergence dynamic pressure | Khớp tên trục đồ thị; chữ "stopped" gây hiểu nhầm |
| X-29 | Số hình 8396, 8394 | Che đi | Trông như số liệu |
| X-29 | NASA FILM · LATE 1980s | NASA DRYDEN FILM "X-29 MANEUVERS" | Nguồn phải tra lại được |

**Còn mở:**
- Số 33.000 ft 11 giây sau khi thả thấp hơn độ cao thả thường thấy (người chấm Claude nêu). Đó là lời liên lạc trong phim, chưa đối chiếu với nhật ký chuyến bay.
- Chưa biết đoạn phim X-15 là chuyến số mấy, ngày nào.

## 4. Bài học cho phong cách KEY hàng không

1. **Mỗi cảnh một ý.**
   - Phim chạy tràn khung, chỉ một nhãn ngắn.
   - Bảng thông số và mốc thời gian chỉ là cảnh riêng, ngắn, hiện dần theo lời đọc.
2. **Cơ chế phải được thấy, không phải đọc.** Cần làm chuyển động đơn giản trên hình vẽ NASA (cánh võng, xoắn); đây là chỗ kênh 3D đang hơn.
3. **Chữ phải đọc được ở 640 px.** Chữ thân tối thiểu khoảng 28 px trên khung 1080p; đồ thị phải phóng to hoặc vẽ lại.
4. **Mỗi phim có nhãn nguồn tra được:** tên phim, năm, mã lưu trữ, tình trạng bản quyền.
5. **Kiểm số trước khi lên hình.** Một con số đúng nhưng thiếu phạm vi (Mach 2.1) vẫn sẽ bị người xem hàng không bắt lỗi.
6. **Độ phân giải:** phim Commons cũ chỉ 240p–480p. Phim NASA mới chuyển số (CID 1440×1080) đẹp hơn hẳn. Nên chọn đề tài có phim chuyển số tốt cho cảnh mở đầu.

**Chưa làm:** chấm so trực tiếp với khung của Airspeed, Found And Explained, Mustard, vì cần người dùng tự chụp khung hình của các kênh đó.
