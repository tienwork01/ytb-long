# 02. Thị trường YouTube và phân tích video dài cho Ocean Giants

Ngày đo: **2026-12-22**. Dữ liệu: [yt_search.json](../data/yt_search.json), [yt_channels.json](../data/yt_channels.json), [yt_details.json](../data/yt_details.json), [youtube_longform_ranked.csv](../data/youtube_longform_ranked.csv).

## 1. Kết luận chính

1. **Có bằng chứng khán giả cho chủ đề này.** Mẫu tìm kiếm có 1.788 video, trong đó 1.021 video dài từ 8 phút và 256 video dài đạt ít nhất 1 triệu view. Nhiều video lớn mới đăng cuối năm 2026, nhưng mẫu này không đo được xu hướng tăng hay cơ hội của một kênh mới.
2. **Kênh nhỏ vẫn vào được, nhưng không đều.** Vài kênh dưới 100 nghìn sub có video nhiều triệu view trong nửa cuối 2026, trong khi phần lớn video còn lại của các kênh bắt chước chỉ đạt vài nghìn.
3. **Sao chép tiêu đề không đủ để thắng.** Sáu kênh dùng gần như cùng một tiêu đề về cá nhà táng, kết quả từ khoảng 2 nghìn đến 5,8 triệu view (một phần do ngày đăng khác nhau, xem mục 5).
4. **Công thức "The Deeper You Go", "Never Want to Meet", "Nothing About X Is Normal" xuất hiện rất nhiều trong mẫu.** Dùng chúng khó tạo khác biệt. Lặp một mẫu tiêu đề tự nó không vi phạm chính sách; rủi ro nằm ở **cả kênh** làm nội dung theo khuôn.
5. **Khoảng trống đáng chiếm: "How do we know?"** Mỗi tập là một cuộc điều tra bằng chứng về một con số hoặc bí ẩn nổi tiếng. Đây là giả thuyết định vị, chưa được kiểm nghiệm trên kênh.

## 2. Phương pháp và giới hạn

- 50 truy vấn tiếng Anh ([queries.txt](../data/queries.txt)), tối đa 40 kết quả mỗi truy vấn, bằng yt-dlp. Không tải video hay âm thanh.
- 264 kênh có video dài từ 100 nghìn view được lấy tối đa 40 video gần nhất để tính trung vị. 442 video được lấy chi tiết (ngày, like, chương, heatmap).
- 30 video được đọc transcript tự động để phân tích mở đầu và cấu trúc; 24 thumbnail được xem trực tiếp. **Chưa xem trọn video nào**, nên chưa đánh giá được dựng hình, nhạc hay nhịp cắt.
- Mẫu do công cụ tìm kiếm trả về nên **nghiêng về video thắng**. Không suy ra xác suất thành công.
- Không có dữ liệu về retention, CTR, doanh thu hay quốc gia người xem của đối thủ. View có thể gồm quảng cáo trả tiền; không kiểm chứng được.
- Số sub của video đăng chung nhiều kênh có thể sai (ví dụ OctoLab hiện 932 ở video này và 93.200 ở video khác), nên không dùng tỷ lệ view/sub làm bằng chứng chính.
- Điều khoản YouTube hạn chế truy cập tự động. Xem [báo cáo 06, mục 2.7](06_policy_copyright_monetization.md).

## 3. Video chuẩn để học

### 3.1 Làn sóng 2026
| Video | Ngày đăng | Dài | View | View/ngày | Like/view |
|---|---|---:|---:|---:|---:|
| [Depth Theory – Why You'd Never Want To Meet A Sperm Whale](https://www.youtube.com/watch?v=fGcgWaswMns) | 2026-10-27 | 10′ | 10,75 tr | 191.878 | 0,40% |
| [BlackWater – Scientists Dropped Alligators Into the Deep Sea. Here’s What Ate Them](https://www.youtube.com/watch?v=SDs41Ke3v4Q) | 2026-10-16 | 18′ | 8,13 tr | 121.280 | 0,46% |
| [Squidium – why sperm whales get deadlier the deeper you go](https://www.youtube.com/watch?v=Gg3UcmFSpME) | 2026-11-19 | 29′ | 5,79 tr | 175.593 | 0,35% |
| [Cleo Abram – The New Hunt for the Colossal Squid](https://www.youtube.com/watch?v=0HlLwG2xN_c) | 2026-03-28 | 18′ | 5,91 tr | 21.970 | 2,43% |
| [ApexMorph – The Only Animals That Make Orcas Run Away](https://www.youtube.com/watch?v=Tm8PtCTt2j8) | 2026-10-26 | 10′ | 4,86 tr | 85.342 | 0,21% |
| [BlackWater – Colossal Squid Are Everywhere. We've Been Looking Wrong](https://www.youtube.com/watch?v=-W1Mwd0BWT4) | 2026-06-11 | 16′ | 4,69 tr | 24.152 | 1,56% |
| [BeyondTheBlue – How Long You'd Last in Every Prehistoric Ocean](https://www.youtube.com/watch?v=qrfhhZ-Wvmk) | 2026-10-02 | 18′ | 4,26 tr | 52.533 | 0,45% |
| [ExtinctZoo – The Deadliest Sea Animal From Every Single Period](https://www.youtube.com/watch?v=eWu92oXtxsw) | 2026-07-12 | 41′ | 4,00 tr | 24.523 | 1,12% |
| [Mr. Science – Nothing about Oarfish Is Normal... Here's Why](https://www.youtube.com/watch?v=W9m89Z35Aho) | 2026-06-09 | 24′ | 3,76 tr | 19.161 | 1,34% |
| [Epic Spaceman – I sank to the bottom of the deepest ocean in real time](https://www.youtube.com/watch?v=7zkt-FdPC2Y) | 2026-08-07 | 30′ | 3,43 tr | 25.052 | 2,16% |
| [BeyondTheBlue – Deep Sea Giants Are Everywhere. We've Been Searching Wrong](https://www.youtube.com/watch?v=Q1AJFK_KTxE) | 2026-07-20 | 20′ | 3,16 tr | 20.396 | 0,80% |
| [Spinosnack – I Simulated Megalodon In the Modern Ocean, Chaos Followed](https://www.youtube.com/watch?v=xQbYQQjWR2k) | 2026-03-20 | 19′ | 2,83 tr | 10.228 | 2,08% |
| [OctoLab – Why Sperm Whales Are The Most Bizarre Deep-Sea Creatures](https://www.youtube.com/watch?v=MSzzv3AK7f8) | 2026-10-29 | 35′ | 2,71 tr | 50.193 | 0,28% |
| [Depth Theory – Why Sperm Whales Get Deadlier The Deeper You Dive](https://www.youtube.com/watch?v=CzVCh4nkMpw) | 2026-11-27 | 20′ | 2,32 tr | 92.837 | 0,20% |
| [BeyondTheBlue – The Only 3 Animals That Make Orcas Run Away](https://www.youtube.com/watch?v=OMcUjiSiDJs) | 2026-11-06 | 34′ | 2,17 tr | 47.100 | 1,01% |
| [BlackWater – If the Ocean Is Still Hiding a Giant Predator, It’s Here](https://www.youtube.com/watch?v=h1iWsZIdZwg) | 2026-12-08 | 22′ | 1,97 tr | 140.767 | 0,53% |
| [Stephanie Sammann – This Deep Sea Reptile Shouldn't Exist](https://www.youtube.com/watch?v=8rWk7Z7q32Y) | 2026-07-05 | 36′ | 1,78 tr | 10.493 | 2,65% |
| [nature video – Whale graveyard discovered 7km under the sea](https://www.youtube.com/watch?v=jYDl4c7ZwhQ) | 2026-06-10 | 9′ | 1,68 tr | 8.594 | 1,23% |

### 3.2 Video bền theo thời gian
| Video | Ngày đăng | Dài | View | View/ngày | Like/view |
|---|---|---:|---:|---:|---:|
| [PBS Eons – Why Megalodon (Definitely) Went Extinct](https://www.youtube.com/watch?v=BTPcq2HczVY) | 2018-12-19 | 11′ | 28,13 tr | 9.616 | 1,28% |
| [Kurzgesagt – In a Nutshell – What’s Hiding at the Most Solitary Place on Earth? The Deep Sea](https://www.youtube.com/watch?v=PaErPyEnDvk) | 2019-09-15 | 11′ | 25,89 tr | 9.752 | 2,53% |
| [Mr. Science – Why Deep Sea Creatures Get Creepier the Deeper You Go](https://www.youtube.com/watch?v=mzeN0BXR4e0) | 2025-11-02 | 18′ | 17,39 tr | 41.898 | 1,27% |
| [Astrum Earth – What They Found In the Deepest Place on Earth](https://www.youtube.com/watch?v=HA4_gVHBUXc) | 2025-08-18 | 35′ | 13,41 tr | 27.302 | 0,71% |
| [Real Science – Why Do Deep Sea Creatures Evolve Into Giants?](https://www.youtube.com/watch?v=uYR4ZMlLUwI) | 2022-07-16 | 19′ | 9,47 tr | 5.848 | 2,04% |
| [Natural World Facts – Deep Sea Gigantism / Why the Ocean Breeds Giants](https://www.youtube.com/watch?v=FmR14Yng9kI) | 2022-11-15 | 33′ | 6,85 tr | 4.575 | 2,01% |
| [Caitlin Doughty – The Real Moby Dick Was So Much Worse](https://www.youtube.com/watch?v=QS299VkXZxI) | 2020-05-19 | 37′ | 6,50 tr | 2.700 | 3,28% |
| [Thoughty2 – The Terrifying Story of the Real Moby Dick](https://www.youtube.com/watch?v=eeEJ4HhrB8U) | 2021-05-10 | 21′ | 5,04 tr | 2.458 | 2,50% |
| [Real Science – The Insane Biology of: The Sperm Whale](https://www.youtube.com/watch?v=Hve8_iSDD-o) | 2022-12-10 | 20′ | 4,64 tr | 3.147 | 1,69% |
| [Facts in Motion – How Large Are Blue Whales Really? Size Comparison](https://www.youtube.com/watch?v=qGK6a6_tQEI) | 2019-02-22 | 21′ | 4,22 tr | 1.477 | 1,46% |
| [Casual Geographic – The Science Behind the Gang Wars of Whales](https://www.youtube.com/watch?v=F8_sdvhzmls) | 2025-09-12 | 17′ | 4,21 tr | 9.038 | 2,81% |
| [Astrum Earth – We Were Wrong About Megalodon](https://www.youtube.com/watch?v=7FUbwlfSIWQ) | 2025-12-22 | 23′ | 3,89 tr | 10.648 | 1,36% |
| [Real Science – The Insane Biology of: The Greenland Shark](https://www.youtube.com/watch?v=JUPrdUvB58c) | 2025-01-25 | 26′ | 2,04 tr | 2.930 | 2,24% |
| [Thoughty2 – Blue Whales Shouldn't Exist. So Why Do They?](https://www.youtube.com/watch?v=4U3zda3w1uM) | 2025-11-20 | 16′ | 1,47 tr | 3.709 | 2,96% |
| [Auralis – The Wonder of Whales / For Sleep Documentary (No AI Used)](https://www.youtube.com/watch?v=xkVa1LQhb00) | 2025-05-30 | 72′ | 3,13 tr | 5.475 | 1,11% |

Like/view thấp (0,1–0,4%) ở một số video triệu view là điểm cần thận trọng. Nó có thể đến từ khán giả thụ động, xem trên TV, thị trường khác hoặc quảng cáo; dữ liệu công khai không cho biết nguyên nhân.

## 4. Tỷ lệ trúng của kênh

Tính trên tối đa 40 video gần nhất, chỉ đếm video từ 8 phút, mọi chủ đề.

| Kênh | Số video dài | ≥100 nghìn | ≥1 triệu | Trung vị |
|---|---:|---:|---:|---:|
| Real Science | 40 | 40 | 24 | 1.350 nghìn |
| Astrum Earth | 38 | 38 | 24 | 1.200 nghìn |
| ExtinctZoo | 38 | 38 | 15 | 747 nghìn |
| Natural World Facts | 33 | 33 | 15 | 876 nghìn |
| Mr. Science | 23 | 20 | 14 | 1.100 nghìn |
| BeyondTheBlue | 40 | 32 | 10 | 287 nghìn |
| BlackWater | 11 | 9 | 4 | 952 nghìn |
| Depth Theory | 20 | 13 | 4 | 533 nghìn |
| Auralis | 16 | 13 | 5 | 282 nghìn |
| Spinosnack | 40 | 27 | 3 | 178 nghìn |
| OctoLab | 25 | 12 | 0 | 82 nghìn |
| BIOTA | 38 | 12 | 0 | 27 nghìn |
| Mavora | 40 | 8 | 4 | 26 nghìn |
| GaiaDocs | 40 | 10 | 2 | 13 nghìn |
| DEEPZO | 10 | 2 | 0 | 10 nghìn |
| Wild Lore | 19 | 2 | 1 | 1 nghìn |
| See It First | 21 | 2 | 1 | 3 nghìn |

**Cách đọc:** nhóm trên có kịch bản, góc nhìn hoặc hình ảnh riêng. Nhóm dưới có một hoặc hai video bùng nổ rồi rơi về vài nghìn. BlackWater đáng học nhất về quy mô: 11 video dài, 66 nghìn sub, 9 video từ 100 nghìn view, nhờ câu chuyện khảo sát thực địa.

## 5. Bằng chứng bão hòa

**Cùng một mẫu tiêu đề, kết quả rất khác nhau** ("Why Sperm Whales Get Deadlier the Deeper You Go/Dive"):

| Kênh | Ngày đăng | Tuổi (ngày) | View |
|---|---|---:|---:|
| [Squidium](https://www.youtube.com/watch?v=Gg3UcmFSpME) | 2026-11-19 | 33 | 5.794.745 |
| [Depth Theory](https://www.youtube.com/watch?v=CzVCh4nkMpw) | 2026-11-27 | 25 | 2.321.178 |
| [OctoLab](https://www.youtube.com/watch?v=9Ay5sOs3Akg) | 2026-05-29 | 207 | 333.371 |
| [LetsGoSwimmin'](https://www.youtube.com/watch?v=Bwq2giOrr9I) | 2026-11-22 | 30 | 89.106 |
| [NanDoc](https://www.youtube.com/watch?v=ffTWb3Zp-6Q) | 2026-12-03 | 19 | 4.784 |
| [Life Beyond Seen](https://www.youtube.com/watch?v=aFZ0EqSagx4) | 2026-12-09 | 13 | 1.873 |

**Đề tài "những con vật khiến orca bỏ chạy":**

| Kênh | Ngày đăng | Tuổi (ngày) | View |
|---|---|---:|---:|
| [ApexMorph](https://www.youtube.com/watch?v=Tm8PtCTt2j8) | 2026-10-26 | 57 | 4.864.657 |
| [BeyondTheBlue](https://www.youtube.com/watch?v=OMcUjiSiDJs) | 2026-11-06 | 46 | 2.166.641 |
| [OctoLab](https://www.youtube.com/watch?v=NWynNvusWjY) | 2026-12-17 | 5 | 16.385 |
| [Mavora](https://www.youtube.com/watch?v=U_-GzSeewNM) | 2026-11-18 | 34 | 2.886 |

Một phần chênh lệch là do tuổi video: các bản đăng tháng 12 chưa có đủ thời gian. Cặp so sánh công bằng nhất là Squidium và LetsGoSwimmin', đăng cách nhau 3 ngày, chênh khoảng 65 lần. OctoLab đăng tiêu đề này sớm nhất trong mẫu (tháng 5) nhưng chỉ đạt 333 nghìn, nên "đăng trước" cũng không đủ.

| Mẫu tiêu đề | Số video dài | Số kênh | Trung vị | ≥1 triệu | <50 nghìn |
|---|---:|---:|---:|---:|---:|
| The Deeper You Go/Dive | 43 | 21 | 231 nghìn | 11 | 13 |
| Never Want To Meet | 26 | 15 | 73 nghìn | 3 | 11 |
| Terrified of / Run Away | 34 | 15 | 81 nghìn | 6 | 16 |
| We Were Wrong | 28 | 13 | 36 nghìn | 5 | 15 |
| Nothing About… Is Normal | 38 | 8 | 10 nghìn | 7 | 22 |
| Shouldn't Exist | 44 | 28 | 225 nghìn | 8 | 16 |
| Insane Biology (Real Science) | 23 | 2 | 2,2 triệu | 19 | 1 |

Series gắn với năng lực riêng của một kênh giữ kết quả ổn định hơn hẳn mẫu câu ai cũng dùng được.

## 6. Chủ đề: nhu cầu so với độ đông

Đếm theo từ khóa trong tiêu đề, trên 8.896 video dài gồm cả video lấy từ trang kênh. Từ khóa có thể lẫn video lệch ý.

| Chủ đề | Video | Kênh | Trung vị | ≥1 triệu | Nhận định |
|---|---:|---:|---:|---:|---|
| Gigantism biển sâu | 12 | 10 | 2.640 nghìn | 8 | Tỷ lệ thắng cao, ít video; đã có đối thủ lớn |
| Whale fall, nghĩa địa cá voi | 11 | 9 | 137 nghìn | 4 | **Ít đông, có nguồn 2026** |
| Mực khổng lồ/colossal | 66 | 48 | 203 nghìn | 10 | Đông, đang nóng |
| Cá nhà táng | 87 | 57 | 58 nghìn | 13 | Rất đông từ 11/2026 |
| Megalodon | 151 | 96 | 53 nghìn | 30 | Nhu cầu lớn nhất, nhiễu nhiều |
| Orca | 176 | 69 | 54 nghìn | 26 | Rất đông |
| Mariana | 92 | 49 | 66 nghìn | 19 | Rất đông, lệch KEY |
| Bò sát biển | 66 | 43 | 46 nghìn | 6 | Trung bình |
| Essex, Moby Dick | 22 | 21 | <1 nghìn | 3 | Ba video 4,4–6,5 triệu, phần còn lại yếu: phụ thuộc cách kể |
| Cá voi mõm khoằm | 1 | 1 | 299 nghìn | 0 | **Gần như trống** |
| Perucetus | 9 | 9 | <1 nghìn | 0 | Trống, nhu cầu chưa chứng minh |
| Sứa, siphonophore | 24 | 21 | 5 nghìn | 1 | Yếu |

## 7. Mở đầu: điều các video mạnh làm trong 60 giây

Diễn đạt lại từ transcript, không phải lời thoại để sao chép.

| Kiểu mở | Video | Cơ chế |
|---|---|---|
| Vật chứng rồi nghịch lý | BlackWater, colossal squid | Đưa vật chứng, nêu giả định cũ, phá nó bằng một phép tính, rồi người kể tự đặt mình vào cuộc tìm kiếm |
| Người xem là nhân vật | Depth Theory, sperm whale | Đặt người xem giữa biển, cho họ "cảm thấy" con vật trước khi thấy |
| Lời hứa có luật chơi | Epic Spaceman, rơi 11 km | Nói rõ một cú máy, thời gian thực, và lợi ích khi xem hết |
| Hồ sơ lịch sử | Squidium | Một ngày tháng, một phát hiện trong dạ dày cá voi, rồi chuỗi hệ quả |
| Hành trình một cá thể | Stephanie Sammann, rùa da | Theo một con vật có số liệu thật từ đầu tới cuối |
| Mô phỏng nhập vai | Spinosnack, megalodon | Người xem là cá mập con, hài hước, có áp lực sống còn |

**Lỗi hay gặp:** giới thiệu lần lượt các tầng biển trước khi có câu hỏi, và lặp lại câu "chúng ta biết về Mặt Trăng nhiều hơn đáy biển". BeyondTheBlue còn dùng chính câu đó để phản bác, một cách mở tốt hơn.

Tốc độ đọc trong 16 video đã tính: khoảng 123–203 từ/phút, phần lớn 140–180. Video 15 phút tương ứng khoảng 2.100–2.700 từ.

## 8. Tín hiệu giữ chân: "most replayed"

Heatmap công khai là **mức xem lại tương đối trong từng video, không phải đường retention**. Đỉnh có thể do hay, do khó hiểu, hoặc do người xem tua tới.

- Trên 332 video dài 8–50 phút, trung vị mức xem lại giảm từ 0,71 ở giây đầu xuống 0,17 tại mốc 2% thời lượng, rồi giảm chậm tới 0,09 ở mốc 90%.
- Trong 30 video chuẩn, nhiều đỉnh giữa video rơi vào **khoảnh khắc trả bài bằng hình** hoặc **câu hỏi mở chương mới**:
  - [BlackWater, 5:47](https://www.youtube.com/watch?v=-W1Mwd0BWT4&t=347s): mồi phát sáng hoạt động và con mực xuất hiện.
  - [Cleo Abram, 5:50](https://www.youtube.com/watch?v=0HlLwG2xN_c&t=350s): lần đầu quay được mực khổng lồ.
  - [Depth Theory, 4:54](https://www.youtube.com/watch?v=fGcgWaswMns&t=294s): câu hỏi cá voi có từng tấn công người chưa, dẫn vào chuyện tàu Essex.
  - [Depth Theory, 11:44](https://www.youtube.com/watch?v=CzVCh4nkMpw&t=704s): vết giác mút và bức ảnh cũ làm chứng cứ.
  - [Astrum Earth, 10:12](https://www.youtube.com/watch?v=7FUbwlfSIWQ&t=612s): kết quả làm thay đổi hình dáng megalodon.
- **Giả thuyết thiết kế:** cứ 2–4 phút có một "vật chứng lộ diện", và đặt vật chứng mạnh nhất ở khoảng 30–60% thời lượng. Phải kiểm bằng retention của chính kênh.

## 9. Thời lượng

359 video đợt đầu, chỉ tính video đăng từ 06/2025:

| Thời lượng | Số video | View/ngày trung vị | View trung vị |
|---|---:|---:|---:|
| 8–12 phút | 20 | 8,5 nghìn | 1,58 tr |
| 12–16 phút | 18 | 7,9 nghìn | 2,38 tr |
| 16–22 phút | 22 | 5,9 nghìn | 1,42 tr |
| 22–32 phút | 29 | 10,6 nghìn | 1,53 tr |
| 32–65 phút | 39 | 6,9 nghìn | 1,11 tr |
| trên 65 phút | 34 | 2,1 nghìn | 0,38 tr |

Không có độ dài thắng rõ ràng dưới 65 phút, và đây là mẫu các video đã thắng. **Đề xuất 14–18 phút cho loạt đầu** vì đủ chỗ cho một cuộc điều tra mà chi phí hình còn kiểm soát được. Video ghép dài nên để sau, khi có đủ tập gốc.

## 10. Thumbnail

Quan sát trên 24 thumbnail:

- **Một con vật chiếm phần lớn khung, cạnh một vật nhỏ làm thước** (thợ lặn, tàu lặn, thuyền buồm). Đây là điểm chung mạnh nhất.
- **Nền tối, 2–4 từ chữ lớn, một màu nhấn.** Chữ bổ sung cho tiêu đề chứ không lặp lại.
- **Nét vẽ trắng trên nền đen** (Depth Theory, BeyondTheBlue, Spinosnack) đang bị nhiều kênh dùng chung.
- **Cụm "We Can't Explain" xuất hiện ở bốn thumbnail** của ba kênh. Nên tránh: vừa trùng, vừa thường không đúng.

**Hướng khác biệt đề xuất:** thumbnail kiểu hồ sơ vật chứng. Con vật cộng một thước đo và một con số bị gạch, ví dụ con cá voi với "85 FT?" và vạch đo thật. Cảnh dựng lại không được trông như ảnh chụp thật.

## 11. Định nghĩa để tính lại

- **Video dài:** thời lượng ≥480 giây. Mẫu 8.896 video là hợp nhất theo ID của `yt_search.json`, `yt_channels.json` và `yt_details.json`; view thiếu được tính là 0. Bảng kênh ở mục 4 bỏ video thiếu view.
- **Trung vị:** trung bình hai giá trị giữa khi số phần tử chẵn. **Heatmap:** lấy phần tử thứ ⌊p × số đoạn⌋.
- **Bảng chủ đề** loại tiêu đề hoặc tên kênh chứa: kids, cartoon, octonauts, sleep sounds, minecraft, jurassic world, gta. Kênh được đếm theo ID.
- **Biểu thức khớp tiêu đề** (không phân biệt hoa thường):

```text
deeper you go/dive: the deeper (you|they|it)
never want to meet: never want to meet
terrified of: terrified of|run away|flee
We were wrong: we were (completely )?wrong
nothing normal: nothing about|is normal
shouldn't exist: shouldn.t (exist|be)|should never have existed
insane biology: insane biology

deep-sea gigantism: gigantism|into giants|deep sea giants|antarctic oceans
whale fall/graveyard: whale ?fall|whale graveyard|whale decompos|food falls
giant/colossal squid: (giant|colossal) squid|kraken
sperm whale: sperm whale|cachalot
megalodon: megalodon|\bmeg\b
orca: orca|killer whale
mariana: mariana|deepest place
mosasaur/ichthyosaur/plesio: mosasaur|ichthyosaur|plesiosaur|pliosaur|marine reptile|ichthyotitan
essex/moby: essex|moby
beaked whale: beaked whale
perucetus: perucetus|heaviest animal
siphonophore/jelly: siphonophore|jellyfish|jelly
```

Codex đã tính lại độc lập các bảng này ngày 2026-12-22. Những sai lệch về cỡ mẫu, trung vị và heatmap đã được sửa.

## 12. Đo lại video tham chiếu của dossier

Bổ sung thời lượng mà dossier còn ghi "chưa xác minh". Chỉ 13 trong 23 video dài từ 8 phút; phần còn lại là clip ngắn, dùng tham khảo hình ảnh chứ không làm chuẩn cho video dài.

| Video | Ngày đăng | Thời lượng | View |
|---|---|---:|---:|
| [OctoLab – Why Sperm Whales Are The Most Bizarre Deep-Sea Creatures](https://www.youtube.com/watch?v=MSzzv3AK7f8) | 2026-10-29 | 34:55 | 2.710.405 |
| [OctoLab – Why Sperm Whales Are The Most TERRIFYING Apex Predator On Earth](https://www.youtube.com/watch?v=PCnQ-fpgJoc) | 2026-07-21 | 30:51 | 1.206.611 |
| [Real Science – The Insane Biology of: The Sperm Whale](https://www.youtube.com/watch?v=Hve8_iSDD-o) | 2022-12-10 | 20:02 | 4.635.717 |
| [BeyondTheBlue – Why The Entire Ocean Is Terrified of Sperm Whales](https://www.youtube.com/watch?v=THBIR1dYYTM) | 2026-02-06 | 14:00 | 2.694.656 |
| [nature video – Whale graveyard discovered 7km under the sea](https://www.youtube.com/watch?v=jYDl4c7ZwhQ) | 2026-06-10 | 8:30 | 1.675.794 |
| [EVNautilus – Whale Fall Actively Devoured by Scavengers at Davidson Seamount / Nautilus Live](https://www.youtube.com/watch?v=CZzQhiNQXxU) | 2019-10-16 | 5:05 | 1.866.696 |
| [Schmidt Ocean Institute – Colossal Squid, 1st Live Observation / Searching for New Species in the South Sandwich Islands](https://www.youtube.com/watch?v=lzPoG9H8Hlo) | 2025-04-15 | 1:34 | 3.053.578 |
| [Cleo Abram – First Video of a Colossal Squid. It's a Baby.](https://www.youtube.com/watch?v=V02bJgCH7w8) | 2025-05-10 | 0:44 | 2.412.903 |
| [BeyondTheBlue – Why Squids get Creepier the Deeper you Go](https://www.youtube.com/watch?v=2RQVjLbV0pI) | 2025-10-16 | 13:34 | 2.835.080 |
| [Squidium – Why Squids Get Creepier the Deeper You Go](https://www.youtube.com/watch?v=kY_i9J_LF2E) | 2026-11-14 | 28:23 | 659.078 |
| [MBARI (Monterey Bay Aquarium Research Institute) – MBARI researchers film chance encounter with a rare deep-sea bigfin squid](https://www.youtube.com/watch?v=cEw74DoCv6Q) | 2026-09-02 | 0:51 | 88.285 |
| [Astrum Earth – We Waited 25 Years to See This Creature Again](https://www.youtube.com/watch?v=cHML9Ira1Oc) | 2026-11-23 | 31:57 | 605.666 |
| [Real Science – The Insane Biology of: The Greenland Shark](https://www.youtube.com/watch?v=JUPrdUvB58c) | 2025-01-25 | 26:22 | 2.039.618 |
| [Mr. Science – Nothing about Oarfish Is Normal... Here's Why](https://www.youtube.com/watch?v=W9m89Z35Aho) | 2026-06-09 | 24:24 | 3.755.540 |
| [Natural World Facts – Deep Sea Gigantism / Why the Ocean Breeds Giants](https://www.youtube.com/watch?v=FmR14Yng9kI) | 2022-11-15 | 32:49 | 6.853.069 |
| [BeyondTheBlue – Why Antarctic Oceans Turn Animals Into Giants](https://www.youtube.com/watch?v=4hl75Gr7u40) | 2025-10-24 | 14:01 | 2.900.467 |
| [BeyondTheBlue – Deep Sea Giants Are Everywhere. We've Been Searching Wrong](https://www.youtube.com/watch?v=Q1AJFK_KTxE) | 2026-07-20 | 19:50 | 3.161.344 |
| [National Geographic – See Blue Whales Lunge For Dinner in Beautiful Drone Footage / National Geographic](https://www.youtube.com/watch?v=cbxSBDopVyw) | 2017-04-25 | 1:28 | 16.610.863 |
| [American Museum of Natural History – How Does a Blue Whale Feed?](https://www.youtube.com/watch?v=2pwZsGQ2Ud4) | 2021-04-06 | 6:04 | 115.544 |
| [BBC Earth – Killer Whale's Extraordinary Hunting Technique / Frozen Planet II / BBC Earth](https://www.youtube.com/watch?v=Mj1t0lp4llI) | 2022-10-07 | 3:08 | 5.416.063 |
| [Susan Bird (Way of the Whale) – Sleeping, Bubbling Sperm Whales](https://www.youtube.com/watch?v=iUR6fNZeyy4) | 2020-05-03 | 0:59 | 936.463 |
| [Nature Lens – How Sperm Whales Sleep #shorts](https://www.youtube.com/watch?v=tgxkmJlJ2g8) | 2022-09-23 | 1:00 | 3.853.134 |
| [BBC Earth – Incredible Orca Hunt / Frozen Planet II / BBC Earth](https://www.youtube.com/watch?v=fs8ZveNZQ8g) | 2022-09-11 | 3:19 | 28.033.604 |
