# OG22: chấm mù và số đo, 25/12/2026

| Bản | Agent Claude mới | Codex |
|---|---|---|
| 1 | 6,5 | không chấm được, hết hạn mức |
| 2 | 7,0 | 6,0 |
| 3 | 7,5 | 6,5 |
| 4 | 7,5 | 6,0 |
| 5 | 7,0 | 6,5 |
| 6, lượt 1 | 6,9 | 7,4 |
| 6, lượt 2 | 7,0 | 7,0 |

Mỗi lượt là người chấm mới, xem khung hình cách nhau 3 giây và lời thoại, không nghe tiếng. Bài của Codex: `og22_review_cut2_codex.md`, `og22_review_cut3_codex.md`, `og22_review_cut4_codex.md`. Lỗi "must fix" từ bản 3 sang bản 4: Claude 2 xuống 0, Codex 7 xuống 2. Bản 4 không tăng điểm.

## Bản 6, chấm ngày 25/12/2026

Cùng đề bài với bản 5. Hai lượt, mỗi lượt hai người chấm mới. Bài Codex lượt 2: `og22_review_cut6_codex.md`. Sau lượt 2 có sửa lời 0-04, 7-01 và dời nhịp tim ở 5-13 ra sau câu nói; ba chỗ này chưa chấm lại.

Đã sửa so với bản 5:
- Năm sự kiện Panama: 1-10 nói rõ một nguồn ghi tháng 11/1921, nguồn kia tháng 1/1922; mở đầu và kết không còn khẳng định năm 1921.
- "Ba con số cho một con vật" đổi thành "nếu cả hai nói về cùng một con". Máy bay "được lệnh" đi ném bom. 105 ft là "theo một nguồn".
- Đoạn kết: nói rõ bài báo Science 2019 cho rằng thời gian krill dày có thể quyết định lượng mỡ; tách "đủ cho cá voi trong nghiên cứu" với "con 115 ft cần krill dày hơn"; câu cuối nêu cả hai điều kiện.
- Ảnh khác nhãn thì cắt thẳng, cùng nhãn mới chuyển mờ (`src/kit/Shots.tsx`).
- Biểu đồ số tấn có trục (`ticks` trong `BarsScene.tsx`); vạch 100% hiện trước thanh.

Còn lại, chưa sửa:
- Nhiều tranh tĩnh và hình lặp (đa dạng hình 5,5 đến 6,2). Muốn lên điểm rõ rệt phải làm thêm hình hoặc clip mới.
- Dải mùa hè không có tháng và không có mức mỡ dự trữ.
- Trang giấy 1923 chưa tô sáng cụm từ đang đọc.
- Đoạn đếm hồ sơ (4:04 đến 5:04) và mô hình lực đớp (8:04 đến 8:49) chậm.
- Dấu Gemini: người dùng đã chấp nhận giữ.

## Bản 5, chấm ngày 25/12/2026

Đề bài chấm bản 5 được viết lại (đề cũ đã mất cùng thư mục tạm), nên điểm không so trực tiếp được với bản 4. Bài của Codex: `og22_review_cut5_codex.md`. Sau khi chấm có sửa thêm hai chỗ (7-06, 3-09), chưa chấm lại.

Đã sửa so với bản 4: ghép 8 tranh mới; mở đầu bằng clip chuyển động; thẻ đo tim và thẻ theo dõi ăn là hai hình khác nhau; chữ về mô hình không còn đè lên ảnh thật; "MORE THAN 80% OVER" nằm sát dưới thanh; ảnh hóa thạch Ichthyotitan giữ lâu hơn; cuối phim là tranh mùa hè dài thay thanh màu; lời hẹn tập sau có hai hình; "MAYBE." không chồng lên câu hỏi.

Còn lại, theo hai người chấm:
- Năm sự kiện: tài liệu Harmer ghi tháng 1/1922, tạp chí kênh đào ghi tháng 11/1921, mà lời đọc chỉ nói hai bên "không khớp về tháng" (2:04). Codex xếp phải sửa. Cần sửa lời và đọc lại 1-10, có thể cả 0-04 và 7-01.
- Chuyển mờ giữa ảnh thật và minh họa ở 7:37 và 9:52 làm nhãn chồng nhau thoáng qua. Codex xếp phải sửa. Nằm trong mã dùng chung, sửa thì phải dựng lại cả phim.
- 10:01 đến 11:43 là đoạn yếu nhất: kết luận về mùa hè có ít bằng chứng trên hình, và chưa nối "krill đủ dày" với "cá voi 115 ft cần krill dày hơn".
- Biểu đồ Perucetus thiếu trục số tấn; hai biểu đồ mô hình lực đớp kéo dài; ba màn hình đếm ở 3:55 đến 5:00 chậm.
- Ảnh NOAA chụp từ trên cao lặp nhiều lần. Claude chê dấu Gemini; người dùng đã chấp nhận giữ.

## Bản 4 sửa gì so với bản 3

- 4-07: "ALIVE RIGHT NOW" hiện trên ảnh cá voi rõ, không còn trên mặt nước trống.
- 5-11: "AS LOW AS 2 BEATS A MINUTE" giữ lâu hơn. 5-13: nhịp tim không đè lời.
- 1-08, 7-01: thủy phi cơ hai tầng cánh hợp thời hơn, thay loại giống thập niên 1930.
- 5-05b, 5-07: có vạch 100% sớm, "ABOUT 20% OVER", "108 FT, HYPOTHETICAL".
- 5-10b: số "2.5 TIMES" và "1.6 TIMES" hiện sau khi thanh chạy xong.
- 2-04, 3-01b: biểu đồ mở ra đã có hình. 3-09: clip bắt đầu ở đuôi cá voi. 1-10: hai mốc thời gian ghi thành câu hỏi.

## Số đo bản 4

775,34 giây (12:55), 23.259 khung, 1920x1080, 445 MB, 67/67 cảnh đạt, đỉnh âm -2,96 dBFS (bản 3: -0,42).

## Còn lại, chưa sửa

- Codex xếp "must fix" ở bản 4: 8:36 chữ "IT IS A MODEL" nằm trên ảnh cá voi thật; 9:22 và 10:03 thẻ đo sai vị trí và dùng chung cho hai nghiên cứu khác nhau.
- Cả hai cùng nêu ở bản 4: chữ "MORE THAN 80% OVER" rời khỏi thanh, hóa thạch hàm Ichthyotitan hiện quá ngắn (khoảng 6:20), đoạn kết giữ một tranh khoảng 12 giây, thanh mùa hè cuối phim trừu tượng.

Danh sách từ bản 3:
- Codex xếp là phải sửa: thanh cá voi xanh dừng ở 150 tấn dù là "ít nhất 150"; khoảng cân nặng Perucetus 2024 hiện trước giả định 56 ft; thẻ đo tim vẽ trên lưng trong khi thẻ thật gần vây trái (có nhãn TAG PLACEMENT SIMPLIFIED); số "100 FT" và "150 FT?" hiện khi hình cá voi còn đang dài ra.
- Hình lặp: bến kéo, miệng tấm sừng, clip đớp, thanh mùa hè, thẻ cam.
- Mở đầu bằng ảnh tĩnh khoảng 7 giây; ba câu hỏi tim, phổi, miệng chưa chỉ vào chỗ nào.
- 9:34 đến 9:37 gần như chỉ có chữ. "ONE GULP:" chờ khoảng 5 giây mới có số.
- Trang tạp chí thật năm 1962 chưa có trong phim: cần người dùng cho tải.
