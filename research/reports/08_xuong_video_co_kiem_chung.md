# 08. Xưởng video có kiểm chứng: kết quả thử nghiệm kỹ thuật

Ngày: 23/12/2026. Phạm vi: thử nghiệm kỹ thuật, chưa sản xuất và chưa xuất bản video nào.

## 1. Kết luận

- **Dây chuyền và kiểm chứng: đạt.** Năm cảnh khó của OG16 và một cảnh của OG18 xuất được MP4 1080p30 có giọng đọc, qua 395 phép đo, không có lỗi.
- **Bộ kiểm chứng: đạt, có một lỗ hổng đã biết.** Cài cố ý 9 lỗi vào video thật, 8 lỗi bị bắt. Lỗi thứ 9 (vẽ sai con số trên màn hình) lọt vì chưa có phần mềm nhận dạng chữ.
- **Hình ảnh so với đối thủ: chưa đạt.** Rõ ý tốt nhất nhóm, nhưng độ thật và độ đa dạng thua. Dây chuyền này chưa đủ để làm cả tập.

> Cập nhật 23/12/2026: đã thêm Tesseract đọc chữ trên khung hình. Lần chạy mới nhất bắt đủ 10/10 lỗi cài sẵn, gồm sai số trên nhãn và trong chú thích nhỏ. Các đoạn dưới nói về lỗ hổng nhận dạng chữ mô tả trạng thái trước đó.

## 2. Đối chiếu với năm tiêu chí đã nêu trước khi làm

| Tiêu chí | Kết quả | Bằng chứng |
|---|---|---|
| Năm cảnh 2-06, 5-03, 6-02, 7-06, 8-02 ra MP4 | Đạt | `studio/out/og16/` |
| Một lệnh đo trên video đã xuất | Đạt | `research/evidence/studio/og16_verify.txt` (336 PASS), `og18_verify.txt` (59 PASS) |
| Mỗi phép kiểm báo lỗi khi cài lỗi | Đạt một phần: 8/9 | `research/evidence/studio/red_test.txt` |
| Tập thứ hai chạy bằng dữ liệu mới | Đạt cho loại cảnh so chiều dài | `studio/out/og18/scale-test.mp4`; thêm JSON và hình bóng mới, không sửa component |
| So sánh mù với đối thủ | Đã làm, kết quả thua | Mục 4 |

Loại cảnh `radius` và `film` mới chỉ chạy với OG16, nên khả năng tái sử dụng của hai loại này chưa được chứng minh.

## 3. Áp dụng pstack như thế nào

Nguồn: `github.com/cursor/plugins`, thư mục `pstack`, commit `559923e`, giấy phép MIT, tác giả Lauren Tan. Tôi đọc mã, không cài vào máy.

| Ý tưởng | Cách dùng ở đây |
|---|---|
| Chứng minh trên sản phẩm thật | Đo trên MP4, không đo trên mã |
| Skill kiểm chứng riêng cho dự án | `.claude/skills/verify-ocean-studio`, đã chạy hết các lệnh của nó từ giọng đọc đến kết quả, trừ lệnh vẽ lại hình bóng vì hình không đổi |
| Tách người làm và người kiểm | Claude viết phần dựng; Codex viết bộ kiểm chứng chỉ từ `studio/CONTRACT.md`, qua 6 vòng |
| Phép kiểm chưa từng báo lỗi thì chưa có giá trị | `studio/pipeline/red_test.py` |

Bài học đắt nhất: ở lần cài lỗi đầu tiên, bộ kiểm chứng để lọt 5/9 lỗi dù toàn bộ 23 bài thử riêng của nó đều xanh. Bốn lỗi đã được Codex sửa; lỗi còn lại là lỗ hổng nhận dạng chữ.

## 4. So sánh mù với đối thủ

Mỗi kênh 4 khung hình tĩnh, giấu tên, hai người chấm là agent Claude mới, không biết bộ nào của ai. Đối thủ là Astrum Earth và Real Science.

| Tiêu chí (0–10) | Ocean Giants | Đối thủ mạnh hơn | Đối thủ còn lại |
|---|---|---|---|
| Rõ ý | **8 / 8** | 6 / 6 | 5 / 4 |
| Chữ | 6 / 6 | 7 / 7 | 7 / 5 |
| Độ thật | 5 / 5 | 8 / 8 | 6 / 5 |
| Đa dạng, ấm áp | **3 / 3** | 9 / 9 | 7 / 7 |
| Muốn xem tiếp | 6 / 6 | 8 / 8 | 6 / 5 |
| Trung bình | 5,6 / 5,6 | 7,6 / 7,6 | 6,2 / 5,2 |

Hai người chấm xếp Ocean Giants hạng 3 và hạng 2. Khung hình được khen nhất là hóa thạch thật (5-03). Cá mập 3D bị cả hai chê giống nhựa và hai thân hình quá giống nhau. Người chấm là AI và chỉ xem ảnh tĩnh, nên kết quả không thay được người xem thật.

Sau lần chấm này tôi đã sửa chữ của cảnh 8-02 theo góp ý; bản sửa qua kiểm chứng nhưng chưa được chấm lại.

## 5. Thời gian đo trên máy này

| Việc | Thời gian |
|---|---|
| Cảnh đồ họa 2D | 17–47 giây mỗi cảnh |
| Cảnh 3D 14 giây | khoảng 8–9 phút lần đầu, dưới 2 phút khi đã có khung hình |
| Kiểm chứng cả 5 cảnh | khoảng 5 phút |
| Cài đủ 9 lỗi và kiểm lại | khoảng 13 phút |

## 6. Giới hạn còn lại

1. Không nhận dạng chữ trên màn hình và không nghe lại lời đọc. Cần người xem và nghe từng cảnh.
2. Cảnh 3D chỉ được đo trên hình bóng nhìn ngang, không đo trong khung hình chuyển động.
3. Phép đo hình đứng yên có thể bị đánh lừa bằng nền chuyển động, nên không phải thước đo nhịp phim.
4. Chiều dài tàu Essex (87 ft) trong cảnh thử OG18 chưa mở nguồn gốc, và mục này đang ghi nhãn "measured"; phải kiểm trước khi dùng thật.
5. Vây cá mập trong 7-06 là phỏng đoán và đã ghi chú trên màn hình.

## 7. Đề xuất

Giữ dây chuyền này cho cảnh giải thích, và lấp phần còn lại bằng hình thật: hóa thạch, bảo tàng, nhà khoa học, cá sống. Cả hai lượt chấm trước cũng chỉ ra đúng điểm này. Chưa nên bỏ thêm công vào cá mập 3D tự dựng.
