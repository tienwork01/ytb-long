# Chấm mù thumbnail AV01 theo sức kéo bấm (30/12/2026)

Tiêu chí số 1 do người dùng chốt: kích thích người xem bấm vào. Trung thực là điều kiện chặn: mọi khung hình phải có trong phim NASA 1984 và trong video.

Cách chấm: mỗi mẫu được đặt ngẫu nhiên giữa 6 thumbnail đối thủ thật (lấy từ trang tìm kiếm đã chụp), cộng một bảng so trực tiếp và một bảng cỡ điện thoại 168 px. Người chấm: Codex `gpt-6.2-sol` high và một agent Claude mới, không biết mẫu nào là của kênh. `key.json` ghi mẫu nào ở đâu; `prompt.txt` là đề bài; `codex_judge.md` là trả lời của Codex. Ảnh thử nằm ở `build/` (không vào git).

## Vòng 1 (bộ cũ "21,000 RPM" và 4 mẫu nền mới)

| Mẫu | Claude | Codex |
|---|---|---|
| c2 camera đuôi, ON PURPOSE | 6 | 9 |
| e1 cánh cháy, ANTI-FIRE FUEL | 7 | 8 |
| c1 camera đuôi, ANTI-FIRE FUEL | 7 | 7 |
| d1 buồng lái, ON PURPOSE | 5 | 7 |
| b2 bộ cũ 21,000 RPM | 4 | 6 |

Claude: thumbnail đối thủ "NOBODY ON BOARD" (mũi tên đỏ) thắng cả 5 feed.

## Vòng 2 (không chấm riêng): sửa theo góp ý chung

Khung sớm hơn để máy bay còn rõ, chữ viền đen, mũi tên đỏ, "CRASHED ON PURPOSE".

## Vòng 3

| Mẫu | Claude | Codex |
|---|---|---|
| g1 cánh đâm vào thân, ANTI-FIRE FUEL | 8 | 7,5 |
| g2 cánh đâm vào thân, CRASHED ON PURPOSE | 9 | 6 |
| f1 camera đuôi, CRASHED ON PURPOSE | 6 | 8,5 |
| f2 camera đuôi, ANTI-FIRE FUEL | 5 | 9 |
| e1 (vòng 1) | 7 | 7 |
| c2 (vòng 1) | 6 | 6,5 |

Claude: g2 thắng đối thủ trong feed (9 so với 8). Codex: f2 (9) và f1 (8,5) thắng đối thủ trong feed.

## Kết quả

Hai người chấm lệch nhau; mẫu ổn định nhất là g1. Bản hoàn thiện (chữ to hơn, "FUEL?", mũi tên chỉ chỗ cánh xé vào thân) là `final-1`, người dùng chọn ngày 30/12/2026. Bản hoàn thiện chưa chấm lại. Khi đăng nên bật Test & Compare với final-2, final-3; CTR thật mới là kết luận.
