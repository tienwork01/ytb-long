# OG18 – Chấm mù cảnh 3D `sperm-perspective` (25/12/2026)

Cảnh 2-02 đến 2-04: cá nhà táng 52 ft ở khoảng 202 ft và cá giả định 85 ft ở 330 ft, nhìn từ boong tàu, phải trông dài gần bằng nhau. Mô hình và cảnh do worker Claude Opus làm trên nhánh `tienwork01/og18-sperm-whale-3d`. Mỗi vòng do một worker Codex mới và một agent Claude mới chấm mù, theo skill `ocean-shot-look`.

| Vòng | Commit | Codex | Agent Claude | Lỗi chính |
|---|---|---|---|---|
| 1 | 98cbd3b | FIX 5 | FIX 5 | Đuôi dựng đứng, thân nổi quá cao, viền trắng ở mép nước |
| 2 | 72a065f | FIX 6 | FIX 6 | Chìm quá sâu, đầu mất vuông; con giả định như vũng nước |
| 3 | e4a1d83 | FIX 5,5 | FIX 5 | Thiếu tiếp xúc với nước, vẫn còn viền sáng |
| 4 | abdccb2 | FIX 6,5 | FIX 6,5 | Đuôi nổi phẳng, bọt như dán, cá đứng cứng khi sóng qua |
| 5 | (vòng 5) | FIX 7 | FIX 6,5 | Đuôi như mái chèo; cuối cảnh con thật ngắn hơn 8–10% |
| 6 | f5a077c | **USE 7** | FIX 4 | Codex: không lỗi chặn. Agent: cá như khúc gỗ, con giả định như thanh kính |

- Luật skill: dừng sau ba vòng trượt. **Người dùng cho phép vượt luật** ở vòng 4, 5 và 6.
- Vòng 6 chia đôi, luật cần cả hai chọn USE. **Người dùng tự duyệt ngày 25/12/2026** để vẽ đủ khung, vì phép so góc nhìn (mục đích chính của cảnh) đạt ở mọi vòng: vòng 6 đo phần nhìn thấy lệch dưới 2% suốt cảnh, tỉ lệ khoảng cách tới chân trời 1,67 so với 1,65 lý thuyết.
- Điểm yếu còn lại để chấm mù cả phim xem lại: từ boong nhìn xa con cá dễ trông như khúc gỗ; con giả định đọc rõ là đồ họa nhưng hình dáng chưa rõ cá nhà táng; mặt nước hơi lặp.
