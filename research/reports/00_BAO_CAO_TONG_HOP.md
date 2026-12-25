# Ocean Giants: báo cáo tổng hợp nghiên cứu

Ngày: **2026-12-22**. Giai đoạn: chỉ nghiên cứu. Chưa sản xuất, chưa xuất bản, chưa dùng dịch vụ trả phí.

## 1. Kết luận

**Nên đi tiếp sang bước outline, với định vị "How do we know?"**: mỗi tập điều tra một con số hoặc câu chuyện nổi tiếng về sinh vật khổng lồ, rồi nói rõ điều gì đã đo được, điều gì là ước tính, điều gì chưa ai biết.

- **Chủ đề có khán giả.** Trong mẫu 1.021 video dài, 256 video đạt từ 1 triệu view. Mẫu nghiêng về video thắng nên không nói được xác suất thành công.
- **Sao chép không đủ.** Sáu kênh dùng gần như cùng một tiêu đề về cá nhà táng, đạt từ 2 nghìn đến 5,8 triệu view.
- **Bằng chứng là chỗ có thể khác biệt.** Kho dữ kiện có 97 khẳng định, trong đó 16 còn tranh cãi, và 14 huyền thoại có thể làm video.
- **Định vị này vẫn là giả thuyết.** Chỉ dữ liệu từ chính kênh mới xác nhận được.

## 2. Năm tập đề xuất

| Ưu tiên | Tập | Điểm | Lý do chính | Rủi ro chính |
|---:|---|---:|---|---|
| 1 | OG18 – Was the Real Moby Dick Impossibly Big? | 15 | Lịch sử Mỹ, tư liệu cũ phần lớn hết bản quyền, chưa thấy video lớn điều tra riêng con số 85 ft | Ba video lớn đã kể vụ Essex |
| 2 | OG16 – How Big Was Megalodon, Really? | 15 | Đề tài có nhiều video triệu view nhất trong mẫu | Rất đông |
| 3 | OG02 – What a Dead Whale Builds on the Seafloor | 14 | Ít đông, có phát hiện 2026 trên Nature, có nguồn NOAA | Ít yếu tố "quái vật" |
| 4 | OG08 – The Red Light That Finally Found the Giant Squid | 14 | Có footage NOAA 2019 | Trùng một phần với TED và BlackWater |
| 5 | OG22 – Could Anything Get Bigger Than a Blue Whale? | 13 | Đúng tên KEY, mô hình dùng lại được | Dễ khẳng định quá mức |

Hook, cấu trúc theo phút, thumbnail, giá trị cho người xem và phần còn thiếu của từng tập nằm trong [báo cáo 07](07_episode_backlog_and_top5.md). Danh sách đầy đủ có 32 tập, 22 tập đạt ngưỡng.

## 3. Kết quả theo sáu đầu việc

| Việc | Kết quả | Báo cáo |
|---|---|---|
| 1. Skills, MCP, công cụ | Kiểm 18 repo; cài 3 Skill cấp dự án: `paper-lookup`, `long-form-youtube`, `titles-and-thumbnails`. Không cài MCP | [01](01_skills_tools_audit.md) |
| 2. Kế thừa nghiên cứu cũ | Giữ khung của dossier; đo lại 23 video YouTube tham chiếu; các dữ kiện của OG01–04 và OG13 khớp nguồn | [02](02_youtube_market_and_video_analysis.md), [04](04_science_fact_base.md) |
| 3. Mở rộng danh sách | 15 lên 32 tập, từ 1.788 video YouTube, 147 video TikTok, 14 video Dailymotion | [03](03_cross_platform_demand.md), [07](07_episode_backlog_and_top5.md) |
| 4. Hook, cấu trúc, thumbnail, giữ chân | 442 video lấy chi tiết, 30 transcript, 24 thumbnail | [02](02_youtube_market_and_video_analysis.md), [bằng chứng retention](_codex_retention_evidence.md) |
| 5. Công nghệ sản xuất | Đề xuất pipeline lai: footage thật, 2D Remotion, 3D Blender, khoảng 15% AI | [05](05_production_technology.md) |
| 6. Bản quyền, kiếm tiền, bền vững | Kiểm chính sách chính thức, lập bảng nguồn footage | [06](06_policy_copyright_monetization.md) |

## 4. Điều ảnh hưởng trực tiếp tới kế hoạch

1. **Ngưỡng kiếm tiền tăng từ 01/02/2027.** Kênh mới cần 1.000 sub cùng 8.000 giờ xem hợp lệ trong 365 ngày, hoặc 20 triệu view Shorts trong 90 ngày ([YouTube](https://support.google.com/youtube/answer/12843009)). Nếu mỗi lượt xem trung bình 5 phút, 8.000 giờ tương đương khoảng **96.000 lượt xem**; đây là phép tính minh họa, không phải dự báo.
2. **Rủi ro lớn nhất về chính sách là nội dung theo khuôn.** Mỗi tập cần luận điểm, dữ liệu và hình ảnh riêng. Cảnh AI hoặc dựng lại trông như thật phải khai báo.
3. **Footage "xem miễn phí" không có nghĩa là được dùng.** NOAA Ocean Exploration dùng được khi ghi nguồn và kiểm từng clip. Video MBARI, Schmidt Ocean và Nautilus cần xin phép.
4. **Tên "Ocean Giants" rủi ro cao.** Đã có series BBC/PBS và ít nhất hai kênh trùng tên. Nên dùng làm mã nội bộ, chọn tên công khai khác.
5. **Chi phí ước tính.** Bản lai 12 phút khoảng 450 credit Flow, bản 20 phút khoảng 750, trên gói 1.000 credit mỗi tháng. Con số này chưa được kiểm bằng sản xuất thật. Máy hiện tại (GPU 4 GB) không chạy được các model video AI đã khảo sát.

## 5. Độ tin cậy và phần chưa làm được

- **Bilibili:** bị chặn (HTTP 412), không có dữ liệu mới. Script vẫn gửi tiếp khoảng 20 truy vấn và 3 lệnh API sau lần chặn đầu trước khi dừng; không dùng cách vượt chặn. Con số Bilibili trong dossier chưa được kiểm lại.
- **Douyin, Reddit, Facebook, Instagram:** không có dữ liệu.
- **Retention, CTR, doanh thu, quốc gia người xem của đối thủ:** không công khai. Heatmap chỉ là mức xem lại tương đối.
- **Chưa xem trọn video đối thủ nào.** Phân tích dựa trên transcript, metadata và thumbnail.
- **Nguồn khoa học:** 34 trong 97 khẳng định mới đọc abstract; phần lớn phát hiện 2025–2026 mới có một nguồn.
- **Điều chỉnh báo cáo 03:** nhận định "góc âm thanh còn trống" quá mạnh. Mẫu YouTube có một video khoảng 197 nghìn view về tiếng click của cá nhà táng, và nhiều video lớn có chương về âm thanh.
- **Kiểm tra chéo:** Codex tính lại số liệu báo cáo 02 và soát năm brief. Các lỗi được xác nhận đã sửa. Riêng góp ý bỏ cụm "nghĩa địa 750 dặm" không được nhận, vì chính bài Nature mô tả khu này kéo dài khoảng 1.200 km.
- **Skill `paper-lookup`:** đã chạy thử chế độ khô, chưa thử tra cứu qua mạng.

## 6. Việc cần bạn quyết định

| # | Câu hỏi | Đề xuất của tôi |
|---:|---|---|
| 1 | Duyệt định vị "How do we know?" và năm tập? | Duyệt, bắt đầu outline OG18 và OG16 |
| 2 | Tiếp tục lấy metadata bằng yt-dlp hay chuyển sang YouTube Data API? | **Chuyển sang API.** Điều khoản YouTube hạn chế truy cập tự động; cần bạn tạo API key |
| 3 | Tên kênh công khai? | Không dùng "Ocean Giants"; chọn 3–5 tên rồi kiểm nhãn hiệu |
| 4 | Cho phép thử nghiệm hình ảnh, gồm bài thử T7 tối đa 100 credit Flow? | Làm bài kiểm quyền (T5) và giải phẫu (T2) trước, chưa tiêu credit |
| 5 | Kiểm Bilibili thủ công? | Bạn mở tay 5–10 video trên trình duyệt nếu thấy cần |

## 7. Bước tiếp theo sau khi duyệt

1. Xem trọn ít nhất hai video tham chiếu cho mỗi tập.
2. Bổ sung nguồn thứ hai cho các khẳng định chính của OG18 và OG16.
3. Viết hai outline kèm bảng khẳng định và bảng quyền sử dụng.
4. Đưa bạn duyệt trước mọi việc sản xuất.

## 8. Dữ liệu

[youtube_longform_ranked.csv](../data/youtube_longform_ranked.csv) (1.094 video) · [episode_backlog.csv](../data/episode_backlog.csv) (32 tập) · [fact_base.csv](../data/fact_base.csv) (97 khẳng định) · [cross_platform_videos.csv](../data/cross_platform_videos.csv) (161 video) · công cụ thu thập trong `tools/`.
