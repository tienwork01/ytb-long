# 03. Nhu cầu ngoài YouTube cho Ocean Giants

Ngày thu thập: 2026-12-22. Dữ liệu: `/home/acer/Desktop/youtube-long/research/data/cross_platform_videos.csv` (161 dòng: 147 TikTok, 14 Dailymotion, **0 Bilibili**).

## 1. Kết luận chính

1. **TikTok cho thấy nhu cầu lớn.** 68/147 video trong mẫu đạt từ 1 triệu view, trung vị 756,500. Mẫu lấy từ công cụ tìm kiếm nên nghiêng về video nổi; không suy ra xác suất thành công từ tỷ lệ này.
2. **Bilibili chưa đạt mục tiêu (0/35 video có số liệu).** Bilibili trả HTTP 412 và tôi đã dừng. Phần Bilibili trong báo cáo chỉ là tiêu đề tìm được, không phải bằng chứng về độ mạnh.
3. **Cơ chế lặp lại trên cả TikTok và YouTube:** nỗi sợ quy mô/vực sâu, động vật săn mồi thông minh (cá voi sát thủ), con người chạm trán cá voi, và câu hỏi khoa học có một ẩn số rõ ràng (mực khổng lồ/colossal).
4. **Góc đáng thử nhất cho video dài:** cá nhà táng dùng âm thanh làm vũ khí. TikTok có video 2,900,000 view, trong khi video dài cao nhất tôi tìm được bằng một truy vấn YouTube chỉ có 25,189 view.
5. **"Bằng chứng megalodon còn sống" kéo view nhưng không nên làm theo.** Có thể mượn câu hỏi và trả lời trung thực.

## 2. Phương pháp và giới hạn

| Nền tảng | Kết quả khi thử ngày 2026-12-22 | Dùng được |
|---|---|---|
| TikTok (URL cụ thể) | 25 truy vấn WebSearch cho 155 URL; yt-dlp đọc được 151, 4 URL báo IP bị chặn với bài đó (bỏ qua, không thử lại). Loại 3 video lạc đề và 1 video gần như trùng | Có, 147 video |
| TikTok (trang tag) | HTTP 200, chỉ thấy khung trang ở đoạn đầu; không phân tích thêm | Không |
| Bilibili | `popular` chạy được một lần. 10/20 lượt `bilisearch20` lỗi 412; 3/3 lượt gọi API `view` lỗi 412 | Không có số liệu |
| Dailymotion | API công khai chạy tốt | Có, 14 video |
| Reddit | JSON trả 403, RSS trả 404 | Không |
| Facebook | HTTP 400 | Không |
| Instagram | HTTP 200 ở trang tag; không trích được số liệu, không đăng nhập | Không |
| Douyin | Chỉ trả trang chứa mã JavaScript | Không |

- **Sai sót cần biết:** script Bilibili của tôi không dừng ở lỗi 412 đầu tiên mà chạy hết 20 từ khóa (cách nhau 2 giây), rồi gọi API thêm 3 lần trước khi tự dừng. Sau đó tôi không gọi Bilibili nữa và không đổi cách truy cập để lách.
- **Nhãn chủ đề và cơ chế** do tôi gán theo caption/tiêu đề. Tôi không xem nội dung hình ảnh nên không khẳng định hook hình ảnh, chất lượng, hay video nào là AI (trừ khi caption tự ghi).
- Tiêu đề trong CSV rút còn tối đa 14 từ. View là số cộng dồn đến ngày thu, video cũ có lợi thế.
- TikTok không cung cấp vị trí người xem hay tỷ lệ giữ chân ở dữ liệu này, nên **chưa chứng minh được đây là khán giả Mỹ**.
- Số TikTok và Dailymotion: [ĐÃ MỞ NGUỒN GỐC] qua metadata. Số YouTube ở mục 5: [ĐÃ MỞ NGUỒN GỐC] ở mức kết quả tìm kiếm `ytsearch20` của yt-dlp, không mở từng video.

## 3. TikTok: cái gì đang thắng

### 3.1 Theo cơ chế

| Cơ chế | Số video | Trung vị view | Cao nhất | ≥1 triệu | Like/view (trung vị) |
|---|---|---|---|---|---|
| Nỗi sợ quy mô/vực sâu (kinh dị, CGI, thalassophobia) | 10 | 13,950,000 | 188,500,000 | 8/10 | 5.8% |
| Con người đối mặt sinh vật lớn | 12 | 1,528,250 | 28,100,000 | 6/12 | 4.4% |
| Kỳ diệu/cảm xúc dịu | 13 | 1,500,000 | 14,000,000 | 10/13 | 8.5% |
| "Bằng chứng" quái vật chưa kiểm chứng hoặc dựng | 18 | 1,350,000 | 11,400,000 | 10/18 | 3.0% |
| Đối đầu/săn mồi | 13 | 739,900 | 18,300,000 | 6/13 | 3.9% |
| Giải thích khoa học/câu hỏi | 19 | 675,400 | 8,500,000 | 8/19 | 6.8% |
| Âm thanh/bí ẩn | 13 | 660,000 | 7,300,000 | 5/13 | 5.8% |
| Edit phim/nhạc/game | 5 | 529,000 | 1,400,000 | 1/5 | 2.9% |
| Cảnh thật hiếm gặp | 21 | 355,100 | 9,400,000 | 7/21 | 3.7% |
| So kích thước | 13 | 145,400 | 7,900,000 | 3/13 | 2.4% |
| Khác | 5 | 91,900 | 1,500,000 | 2/5 | 9.7% |
| Thủ công/nghệ thuật | 5 | 65,900 | 15,500,000 | 2/5 | 14.0% |

### 3.2 Theo chủ đề (từ 4 video trở lên)

| Chủ đề | Số video | Trung vị view | Cao nhất | ≥1 triệu | Like/view (trung vị) |
|---|---|---|---|---|---|
| sinh vật biển sâu | 5 | 10,100,000 | 188,500,000 | 3/5 | 3.4% |
| cá voi sát thủ | 8 | 5,100,000 | 28,100,000 | 8/8 | 4.7% |
| mực khổng lồ | 4 | 5,050,000 | 11,400,000 | 3/4 | 10.8% |
| cá voi lưng gù | 5 | 2,300,000 | 9,800,000 | 3/5 | 2.7% |
| cá mái chèo | 7 | 2,100,000 | 9,400,000 | 4/7 | 2.5% |
| cá mập voi | 7 | 1,100,000 | 15,500,000 | 5/7 | 8.5% |
| thương long (mosasaurus) | 9 | 951,200 | 3,600,000 | 4/9 | 2.9% |
| livyatan vs megalodon | 6 | 869,950 | 9,500,000 | 3/6 | 3.0% |
| Bloop/âm thanh biển | 10 | 827,400 | 7,300,000 | 4/10 | 4.5% |
| cá voi xanh | 7 | 824,500 | 7,900,000 | 3/7 | 3.5% |
| rãnh Mariana | 7 | 675,400 | 8,400,000 | 3/7 | 1.9% |
| mực colossal | 6 | 610,450 | 1,600,000 | 3/6 | 6.1% |
| megalodon | 9 | 460,300 | 15,200,000 | 4/9 | 2.8% |
| cá voi sát thủ vs cá mập trắng | 4 | 424,850 | 10,200,000 | 1/4 | 3.4% |
| cá nhám phơi nắng | 8 | 346,600 | 1,900,000 | 2/8 | 3.6% |
| xác cá voi (whale fall) | 6 | 310,450 | 6,000,000 | 2/6 | 7.5% |
| cá nhà táng | 10 | 254,600 | 2,900,000 | 4/10 | 6.5% |
| cá voi 52 Hz | 5 | 206,300 | 6,300,000 | 2/5 | 14.6% |
| sứa bóng ma khổng lồ | 9 | 129,800 | 529,000 | 0/9 | 5.9% |
| sứa bờm sư tử | 5 | 69,800 | 893,100 | 0/5 | 3.4% |

Các nhóm này nhỏ (4–21 video), nên thứ hạng chỉ mang tính định hướng.

### 3.3 Ba mươi video nhiều view nhất trong mẫu

| # | View | Like | Bình luận | Giây | Ngày đăng | Nguồn | Nội dung (theo caption) | Chủ đề |
|---|---|---|---|---|---|---|---|---|
| 1 | 188,500,000 | 18,200,000 | 104,300 | 186 | 2025-05-09 | [limitswrldd](https://www.tiktok.com/@limitswrldd/video/7502551430813863210) | Sinh vật biển sâu đáng sợ | sinh vật biển sâu |
| 2 | 130,500,000 | 16,100,000 | 168,500 | 12 | 2021-07-07 | [lights.are.off](https://www.tiktok.com/@lights.are.off/video/6982023570163600645) | Luôn có con cá lớn hơn (CGI) | cá khổng lồ hư cấu |
| 3 | 28,100,000 | 441,900 | 8,818 | 60 | 2023-09-30 | [hatched_break_free](https://www.tiktok.com/@hatched_break_free/video/7284367381814873390) | Chạm trán đáng sợ với cá voi sát thủ | cá voi sát thủ |
| 4 | 19,400,000 | 1,600,000 | 6,904 | 140 | 2024-11-13 | [mrfriend_horror](https://www.tiktok.com/@mrfriend_horror/video/7436709232247901458) | Đừng xem nếu sợ biển sâu (hoạt hình kinh dị) | thalassophobia |
| 5 | 18,300,000 | 705,500 | 20,400 | 60 | 2024-07-17 | [collab](https://www.tiktok.com/@collab/video/7392667193395170603) | Cá voi sát thủ lên kế hoạch săn hải cẩu | cá voi sát thủ |
| 6 | 15,500,000 | 2,200,000 | 5,204 | 63 | 2024-06-28 | [drewsanimations](https://www.tiktok.com/@drewsanimation/video/7385647442005527854) | Làm cá mập voi bằng bìa treo tường | cá mập voi |
| 7 | 15,200,000 | 334,800 | 11,400 | 61 | 2023-07-29 | [darknosense](https://www.tiktok.com/@darknosense/video/7261127475617369350) | Megalodon (video rùng rợn) | megalodon |
| 8 | 14,800,000 | 1,300,000 | 8,536 | 14 | 2021-09-14 | [lights.are.off](https://www.tiktok.com/@lights.are.off/video/7007614515088985350) | Con sứa khổng lồ (kinh dị) | sứa khổng lồ |
| 9 | 14,000,000 | 680,600 | 2,969 | 100 | 2023-06-24 | [animisms](https://www.tiktok.com/@animisms/video/7248283712427855150) | Cá mập voi nhờ con người giúp | cá mập voi |
| 10 | 13,300,000 | 737,900 | 5,199 | 88 | 2026-03-07 | [worldofwater5](https://www.tiktok.com/@worldofwater5/video/7614303469859507487) | Cá voi sát thủ bắt nạt cá đuối | cá voi sát thủ |
| 11 | 13,100,000 | 443,700 | 5,267 | 168 | 2025-11-12 | [ms.world00](https://www.tiktok.com/@ms.world00/video/7571931308784373005) | Sinh vật biển sâu | sinh vật biển sâu |
| 12 | 11,400,000 | 1,400,000 | 2,683 | 70 | 2026-07-30 | [untoldexposed](https://www.tiktok.com/@untoldexposed/video/7668454715293814046) | Tìm thấy mực khổng lồ 100 feet (trích podcast) | mực khổng lồ |
| 13 | 10,200,000 | 782,500 | 5,037 | 91 | 2024-03-05 | [abcnews](https://www.tiktok.com/@abcnews/video/7342868280102702366) | Orca bà 60 tuổi đấu cá mập trắng, cảnh hiếm | cá voi sát thủ vs cá mập trắng |
| 14 | 10,100,000 | 1,900,000 | 7,179 | 44 | 2026-01-30 | [lach_mac](https://www.tiktok.com/@lach_mac/video/7601019671088876807) | Đại dương thật điên rồ | sinh vật biển sâu |
| 15 | 9,800,000 | 262,200 | 5,611 | 41 | 2025-02-13 | [c4news](https://www.tiktok.com/@c4news/video/7470945764861119766) | Người chèo kayak bị cá voi lưng gù ngậm rồi nhả ở Chile | cá voi lưng gù |
| 16 | 9,500,000 | 418,000 | 2,003 | 179 | 2025-07-25 | [pinchaskeene](https://www.tiktok.com/@pinchaskeene/video/7531007690072411406) | Livyatan đấu megalodon | livyatan vs megalodon |
| 17 | 9,400,000 | 206,000 | 2,104 | 14 | 2023-07-20 | [extremeofficial](https://www.tiktok.com/@extremeofficial/video/7258022773115604250) | Cá mái chèo khổng lồ ở vùng nước nông Đài Loan | cá mái chèo |
| 18 | 8,500,000 | 895,400 | 2,309 | 51 | 2026-05-21 | [cleoabram](https://www.tiktok.com/@cleoabram/video/7642381484321557790) | Họ đã tìm ra mực khổng lồ thế nào | mực khổng lồ |
| 19 | 8,400,000 | 156,100 | 8,301 | 10 | 2024-10-29 | [human_generate](https://www.tiktok.com/@human_generate/video/7431118061047958792) | "Phát hiện" sinh vật ở rãnh Mariana | rãnh Mariana |
| 20 | 8,000,000 | 399,900 | 2,851 | 24 | 2025-02-14 | [metrouk](https://www.tiktok.com/@metrouk/video/7471207595441655062) | Người bị cá voi ngậm kể lại trải nghiệm | cá voi lưng gù |
| 21 | 7,900,000 | 769,500 | 3,696 | 15 | 2022-10-23 | [ausgeo](https://www.tiktok.com/@ausgeo/video/7156829443586100481) | Cá voi xanh và họ hàng tí hon | cá voi xanh |
| 22 | 7,300,000 | 483,400 | 8,381 | 61 | 2025-03-25 | [doctornos](https://www.tiktok.com/@doctornos/video/7485787079733972267) | Âm thanh đáng sợ dưới biển | Bloop/âm thanh biển |
| 23 | 6,900,000 | 400,000 | 4,321 | 13 | 2025-08-03 | [extremeofficial](https://www.tiktok.com/@extremeofficial/video/7533961029324180758) | Orca tò mò bám theo người lặn kéo | cá voi sát thủ |
| 24 | 6,300,000 | 919,400 | 2,003 | 54 | 2022-10-30 | [mndiaye_97](https://www.tiktok.com/@mndiaye_97/video/7160392487423446318) | Vẫn còn hy vọng cho chúng ta | cá voi 52 Hz |
| 25 | 6,200,000 | 178,200 | 4,411 | 62 | 2024-04-23 | [mastermindmystery](https://www.tiktok.com/@mastermindmystery/video/7361091023256177952) | Megalodon cuối cùng trong cơ sở dưới nước bỏ hoang | megalodon |
| 26 | 6,000,000 | 163,000 | 318 | 61 | 2025-05-14 | [biblelabz](https://www.tiktok.com/@biblelabz/video/7504258188036853035) | Whale fall | xác cá voi (whale fall) |
| 27 | 5,900,000 | 344,400 | 2,687 | 73 | 2025-02-21 | [oddanny](https://www.tiktok.com/@oddanny/video/7473688781808209183) | Tôi không tin thứ gì có chữ "Tận thế" trong tên | cá mái chèo |
| 28 | 5,100,000 | 377,800 | 2,319 | 42 | 2025-02-22 | [abc7la](https://www.tiktok.com/@abc7la/video/7474031544953474350) | Khách tắm biển Mexico gặp cá mái chèo hiếm | cá mái chèo |
| 29 | 5,000,000 | 173,300 | 1,746 | 29 | 2023-07-19 | [oceanexpo1](https://www.tiktok.com/@deepseacam/video/7257559205731847470) | Cá voi xanh nặng và lớn cỡ nào | cá voi xanh |
| 30 | 4,900,000 | 161,900 | 1,710 | 32 | 2023-11-16 | [longogla](https://www.tiktok.com/@longogla/video/7301850861511118098) | Đoạn phim megalodon "điên rồ nhất" | megalodon |

### 3.4 Đọc kết quả

- **Nỗi sợ quy mô mạnh nhất, nhưng nhiều video là kinh dị hoặc CGI.** Ví dụ [lights.are.off](https://www.tiktok.com/@lights.are.off/video/6982023570163600645) chỉ dài 12 giây và tự gắn thẻ CGI. Đây là nhu cầu về cảm giác, chưa phải nhu cầu về kiến thức.
- **Cá voi sát thủ mạnh đều:** 8/8 video đạt 1 triệu view.
- **Một sự kiện thật lan qua nhiều hãng tin:** vụ người chèo kayak ở Chile bị cá voi lưng gù ngậm rồi nhả ([c4news](https://www.tiktok.com/@c4news/video/7470945764861119766) 9,800,000 view, [metrouk](https://www.tiktok.com/@metrouk/video/7471207595441655062) 8,000,000, [abcworldnews](https://www.tiktok.com/@abcworldnews/video/7471013839518108971) 2,300,000).
- **Khoa học vẫn thắng nếu có hành trình tìm kiếm:** [cleoabram](https://www.tiktok.com/@cleoabram/video/7642381484321557790), cách tìm ra mực khổng lồ, đạt 8,500,000 view.
- **Thời lượng:** nhóm 61–90 giây có trung vị 1,300,000 view, nhóm từ 30 giây trở xuống là 660,000, nhóm trên 90 giây là 408,500. Đây là tương quan, không phải nguyên nhân.
- **Sứa khổng lồ yếu khi làm như khoa học thuần:** sứa bóng ma khổng lồ có 0/9 video đạt 1 triệu.

## 4. Các nền tảng khác

### 4.1 Dailymotion: nhu cầu thấp

16 truy vấn trả về 789 video. Sau khi lọc tiêu đề theo từ khóa biển, chỉ một video vượt 15,000 view. Không nên dùng Dailymotion để chọn đề tài.

| View | Giây | Ngày đăng | Nguồn | Nội dung |
|---|---|---|---|---|
| 494,452 | 30 | 2022-06-15 | [Sureview.tv](https://www.dailymotion.com/video/x8bp1m3) | Sinh vật biển |
| 14,299 | 63 | 2013-12-04 | [ODN](https://www.dailymotion.com/video/x1802un) | Hàng chục cá voi hoa tiêu mắc cạn ở Florida |
| 12,512 | 103 | 2022-07-23 | [KompasTV](https://www.dailymotion.com/video/x8cmr1l) | Cá mái chèo và lời đồn động đất |
| 9,794 | 71 | 2018-02-25 | [Mister Buzz](https://www.dailymotion.com/video/x6f929e) | Cá mái chèo 6 m ở Mexico |
| 6,460 | 56 | 2024-04-11 | [NationalWorld.com](https://www.dailymotion.com/video/x8wo30s) | Cứu cá voi lưng gù mắc cạn |
| 4,539 | 61 | 2023-08-06 | [Live Science](https://www.dailymotion.com/video/x8n1pjd) | Cá mập Greenland ở biển sâu |

### 4.2 Bilibili: chỉ có tiêu đề, chưa có số liệu [CHƯA XÁC MINH]

Các tiêu đề dưới đây đến từ WebSearch; tôi **không mở trang** nào. Chúng cho biết người làm video Trung Quốc đang đặt câu hỏi gì, không cho biết video nào thắng. Công cụ tìm kiếm có nhắc vài con số view, nhưng đó là đoạn tóm tắt nên tôi không dùng.

Về quy mô chung, IT之家 (2026-11-02) đưa tin nội dung khoa học và công nghệ trên Bilibili đạt hơn 2.3 tỷ giờ xem trong một năm; bài không nhắc đến đại dương. [NGUỒN THỨ CẤP] https://www.ithome.com/1/020/903.htm

Các kiểu câu hỏi nổi bật: giới hạn sinh học ("vì sao cá voi xanh không thể lớn thêm 1 mét"), nghịch lý ("hàng triệu mực colossal mà không tìm thấy con nào"), giả định ("Livyatan xuất hiện ở biển hiện đại"), phản bác ("megalodon săn cá voi xanh dễ thế sao").

<details><summary>Danh sách 62 tiêu đề cần kiểm tra số liệu</summary>

| Từ khóa | Tiêu đề gốc (rút gọn) | URL |
|---|---|---|
| 蓝鲸 | 依旧雷霆大肺，地球史上最强数值怪蓝鲸这个版本怎么样？ | https://www.bilibili.com/video/BV1QTkyzeEwJ/ |
| 蓝鲸 | 蓝鲸已经是地球最大，为什么“再大1米”都不行？｜蓝鲸｜动物科普｜神奇动物 | https://www.bilibili.com/video/BV1iAaq6mE3k/ |
| 蓝鲸 | 你知道鲸落是什么吗？蓝鲸的一生告诉你什么才是最美的生命 | https://www.bilibili.com/video/BV1q5411b7n8/ |
| 蓝鲸 | 蓝鲸：地球上最大的动物【斑马百科·极地动物】 | https://www.bilibili.com/video/BV1hViRBfE8c/ |
| 蓝鲸 | 巨大的蓝鲸从身边游过 人类是如此渺小！ | https://www.bilibili.com/video/BV1w8411x7Nr/ |
| 蓝鲸 | 蓝鲸，座头鲸，露脊鲸，体型巨大壮观的须鲸大家族 | https://www.bilibili.com/video/BV1j3uczTET8/ |
| 抹香鲸 大王乌贼 | 抹香鲸捕食大王鱿 | https://www.bilibili.com/video/BV1wx411e7uM/ |
| 抹香鲸 大王乌贼 | 抹香鲸为什么喜欢吃大王乌贼？ | https://www.bilibili.com/video/BV12B4Y6zEtx/ |
| 抹香鲸 大王乌贼 | 发生在深海的巨兽之战，抹香鲸大战巨型乌贼 | https://www.bilibili.com/video/av41082267/ |
| 抹香鲸 大王乌贼 | 【中字】-大王乌贼 珍贵的活体影像 | https://www.bilibili.com/video/BV11W411z7aQ/ |
| 抹香鲸 大王乌贼 | 深海巨兽对决：大王乌贼与抹香鲸谁更强？镜头拍下全过程！ | https://www.bilibili.com/video/BV1Gb411y7k4/ |
| 抹香鲸 大王乌贼 | 震撼！雄性抹香鲸捕食大王乌贼 | https://www.bilibili.com/video/BV1kDpyziEP5/ |
| 抹香鲸 大王乌贼 | 大王乌贼vs抹香鲸，深海的霸主的决战！ | https://www.bilibili.com/video/BV16w411q7WN/ |
| 抹香鲸 大王乌贼 | 世界首次拍摄到大王乌贼捕食的纪录片 | https://www.bilibili.com/video/BV1Dx411F7xK/ |
| 巨齿鲨 | 沧龙，巨齿鲨!？盘点十个曾经的海洋霸主！【动物之最03】 | https://www.bilibili.com/video/av455406960/ |
| 巨齿鲨 | 消失的动物：巨齿鲨。身长18米。体重100吨。大白鲨和远古最大的鲨鱼曾经生活在这里统治这当时海洋 | https://www.bilibili.com/video/BV1ER4y1C7jN/ |
| 巨齿鲨 | 浅谈巨齿鲨系列第六期——巨齿鲨捕猎蓝鲸很轻松？别太激进了 | https://www.bilibili.com/video/BV1nQxXeuENP/ |
| 巨物恐惧症 深海 | 巨物、深海恐惧症！深海巨物的压迫与窒息感！ | https://www.bilibili.com/video/BV1Ht42187o6/ |
| 巨物恐惧症 深海 | 深海恐惧症慎入！身临其境的体验会让人感到窒息！ | https://www.bilibili.com/video/BV1g6421M7zM/ |
| 巨物恐惧症 深海 | 深海恐惧症 | https://www.bilibili.com/video/BV1h9LozqE3k/ |
| 巨物恐惧症 深海 | 深海恐惧症慎入！巨影潜游心胆寒，恐临渊狱魄难安。未知暗处危机伏，恰似冥幽鬼域途... | https://www.bilibili.com/video/BV1ufzhYGEnX/ |
| 巨物恐惧症 深海 | 深海巨物&怪物狂喜症慎入！温馨提示：你可以呼吸！ | https://www.bilibili.com/video/BV1VT4y1b7fG/ |
| 巨物恐惧症 深海 | [深海+巨物恐惧症]即使没有恶意，也会感到恐惧，请酌情观看~ | https://www.bilibili.com/video/BV1MS4y1o7uh/ |
| 巨物恐惧症 深海 | 深海巨物恐惧症慎入！“别轻易测试自己的胆量” | https://www.bilibili.com/video/BV1i34y1V72y/ |
| 巨物恐惧症 深海 | 这就是我怕深海的原因！！！这令人窒息压迫感！！！ | https://www.bilibili.com/video/BV1Eegk6jERS/ |
| 虎鲸 | 纪录片《冰冻星球》 海洋一哥，跟随视频一起走进虎鲸的世界 | https://www.bilibili.com/video/BV1kfH666EAe/ |
| 虎鲸 | 虎鲸纪录片（Long Gone Wild） | https://www.bilibili.com/video/BV1e7411k7iW/ |
| 虎鲸 | 虎鲸的秘密：它为何能称霸海洋？为何对人类哈腰点头？又为何会饿死？所有虎鲸的真相在这里【神秘的海洋 | https://www.bilibili.com/video/BV1Ny4y197p3/ |
| 虎鲸 | 长隆虎鲸六公主“隆珠”诞生微纪录片 | https://www.bilibili.com/video/BV1Pasq6VET3/ |
| 虎鲸 | 身负3条人命，活剥人皮，却被全世界同情，它为何会从“深海精灵”变为“杀人鲸”？ | https://www.bilibili.com/video/BV1ruxkzqETt/ |
| 虎鲸 | 虎鲸，鲸类中的语言大师，能发出62种声音的鲸鱼，你见过吗？ | https://www.bilibili.com/video/BV1c3411q7cw/ |
| 沧龙 | 白垩纪“水龙王”又上新--浅谈沧龙家族奇特新属种 | https://www.bilibili.com/video/BV1jZ421B7EL/ |
| 沧龙 | 把远古沧龙做成六道菜（下） | https://www.bilibili.com/video/BV1cXkSBJE6a/ |
| 沧龙 | 你认识的沧龙是假的，真相比你想的恐怖一万倍！ #科普 | https://www.bilibili.com/video/BV12fzzBXEJR/ |
| 鲸落 | 鲸落（Whale Fall）实录 | https://www.bilibili.com/video/BV1tE41167Mh/ |
| 鲸落 | 【鲸落】1分钟沉浸式感受鲸的声音 | https://www.bilibili.com/video/BV11W4y1r78D/ |
| 格陵兰鲨 | 瑞典钓获体长4.05米体围2.2米估重678公斤的格陵兰睡鲨 | https://www.bilibili.com/video/BV1V841127gA/ |
| 格陵兰鲨 | 科学家在格陵兰岛考察的时候，就曾在附近海域发现一条约有514岁的格陵兰睡鲨，于十五世纪初出生，小 | https://www.bilibili.com/video/BV1qF411Q7j6/ |
| 格陵兰鲨 | 巨型鲸类墓地现世，超1000万具，绵延1200公里 | https://www.bilibili.com/video/BV1bJ7G6fE4j/ |
| 格陵兰鲨 | 因纽特人仅用一根绳子钓格陵兰鲨，腌制鲨鱼肉的方式堪比腌海雀。 | https://www.bilibili.com/video/BV1kt421P7c6/ |
| 格陵兰鲨 | 150岁才性成熟，寿命超过500岁！格陵兰鲨的长寿秘诀，给人类带来怎么样的启示？【老肉杂谈】 | https://www.bilibili.com/video/BV1ZC411B7Bg/ |
| 格陵兰鲨 | 杰瑞米瓦德：杰瑞米硬核海钓格陵兰鲨，追踪北极隐藏巨怪！ | https://www.bilibili.com/video/BV1kbpR6HEQ2/ |
| 格陵兰鲨 | 成年雌性下落不明，深海里隐藏着什么样的秘密？世界上最大的鱼——鲸鲨【老肉杂谈】 | https://www.bilibili.com/video/BV1mC411z7Ao/ |
| 大王酸浆鱿 | 大王酸浆鱿：神秘的深海巨兽 | https://www.bilibili.com/video/BV11HKP6KEgR/ |
| 大王酸浆鱿 | 大王与透明的深海幽灵：酸浆鱿科【睡前软体动物学355】 | https://www.bilibili.com/video/BV1ow4m1f7kZ/ |
| 大王酸浆鱿 | 世界上最大的无脊椎动物，比大王乌贼还要大的大王酸浆鱿，实际却是抹香鲸的主粮 | https://www.bilibili.com/video/BV1Hr4y1o7MW/ |
| 大王酸浆鱿 | 大王酸浆鱿为何长这么大？只能存活450天，这眼睛好霸气啊！ | https://www.bilibili.com/video/BV1Nt411r7FH/ |
| 大王酸浆鱿 | 世界上最大的无脊椎动物，大王酸浆鱿！能长到20米长 | https://www.bilibili.com/video/BV1mwnZeJEgE/ |
| 大王酸浆鱿 | 深海有几百万只大王酸浆鱿人类却一只都找不到 | https://www.bilibili.com/video/BV1Egnq69EY4/ |
| 大王酸浆鱿 | 大王酸浆鱿：最大的无脊椎动物 | https://www.bilibili.com/video/BV1ER4y157Rw/ |
| 大王酸浆鱿 | 成年大王酸浆鱿早被捞到却拍不到活体，每日只吃30克竟让它隐身百年？｜深海生物｜海洋科普 | https://www.bilibili.com/video/BV1R6CTzgEfc/ |
| 皇带鱼 纪录片 | 皇带鱼，人类很难亲眼目睹到的海洋生物。 | https://www.bilibili.com/video/BV1gZ421E7eE/ |
| 皇带鱼 纪录片 | 假如你是皇带鱼，你的生活究竟是怎样的 | https://www.bilibili.com/video/BV19UKHzDEyw/ |
| 皇带鱼 纪录片 | 体长超过10米，相貌极其魔幻，深海巨物之一，带鱼中的帝王——皇带鱼【老肉杂谈】 | https://www.bilibili.com/video/BV1g64y1T72v/ |
| 皇带鱼 纪录片 | 潜水员与深渊使者的海中奇缘！偶遇头戴王冠的皇带鱼可不容易！ | https://www.bilibili.com/video/BV1d4411R7wf/ |
| 皇带鱼 纪录片 | 城崎海洋世界2021年2月7日展示的皇带鱼Regalacus glesne，当日死亡 | https://www.bilibili.com/video/BV1v8411P7Ui/ |
| 皇带鱼 纪录片 | 中国台湾地区近日发现“海魔王”皇带鱼，它在深海生存，很少见到人类。 | https://www.bilibili.com/video/BV1fV4y147Ko/ |
| 利维坦鲸 | 巨齿鲨见到它都要绕道走，这头鲸鱼，才是海洋真正的魔王#科普 #利维坦鲸 | https://www.bilibili.com/video/BV17dAnzjEfk/ |
| 利维坦鲸 | 假如一头利维坦鲸出现在现代海洋，它能重新统治这里吗？ | https://www.bilibili.com/video/BV14U746KE4X/ |
| 利维坦鲸 | 史上最强哺乳动物?唯一能和巨齿鲨一较高下的狠角色——利维坦鲸 | https://www.bilibili.com/video/BV1SN4y1m7S3/ |
| 利维坦鲸 | 利维坦鲸：史上最强大的鲸鱼！巨食性抹香鲸不止这一种 | https://www.bilibili.com/video/BV1pH4y1T72e/ |
| 利维坦鲸 | 【新生代海王】利维坦鲸：抹香鲸超科秘史 | https://www.bilibili.com/video/BV1d24y1g72G/ |

</details>

## 5. Góc nào còn chỗ trên YouTube tiếng Anh?

Tôi kiểm tra bằng 18 truy vấn YouTube, mỗi truy vấn 20 kết quả, lọc video từ 8 phút. Một truy vấn không quét hết YouTube, nên "ít cạnh tranh" bên dưới là giả thuyết.

| Góc | Video dài nhiều view nhất, đúng chủ đề | Nhận định |
|---|---|---|
| Âm thanh cá nhà táng | [Squidium, 25,189 view, 29 phút](https://www.youtube.com/watch?v=LnUYYoRYz1M) | **Có vẻ còn trống nhất**; TikTok có [amz.ocean](https://www.tiktok.com/@amz.ocean/video/7585627491155397919) 2,900,000 view |
| Cá mập voi sinh con ở đâu | [SHARK BYTES, 388,503 view, 12 phút](https://www.youtube.com/watch?v=C8d5OOmtMT8) | Còn chỗ; ẩn số rõ |
| Megalodon có săn nổi cá voi xanh không | [Vividen: Paleontology Evolved, 121,360 view, 13 phút](https://www.youtube.com/watch?v=mQquKmEj-p4) | Còn chỗ; góc phản bác |
| Sứa bóng ma khổng lồ | [Simon's Sea Monsters, 5,565 view, 16 phút](https://www.youtube.com/watch?v=kVovWFrB6-4) | Trống, nhưng TikTok cũng yếu; chỉ nên làm một chương |
| Livyatan ở biển hiện đại | [NOWBORN and NOWRAISED, 459,902 view, 10 phút](https://www.youtube.com/watch?v=EXelQba6Dno) | Đã có vài video; cần góc mới |
| Bị cá voi nuốt | [KPassionate, 1,133,751 view, 13 phút](https://www.youtube.com/watch?v=ZMXuzoMTx4s) | Cạnh tranh vừa |
| Giới hạn kích thước cá voi xanh | [Thoughty2, 1,472,613 view, 16 phút](https://www.youtube.com/watch?v=4U3zda3w1uM) | Đã có nhu cầu và đối thủ |
| Cá mập Greenland | [Real Science, 2,039,621 view, 26 phút](https://www.youtube.com/watch?v=JUPrdUvB58c) | Một video lớn, phần còn lại thấp hơn nhiều |
| Cá mái chèo | [Mr. Science, 3,755,566 view, 24 phút](https://www.youtube.com/watch?v=W9m89Z35Aho) | Đã đông |
| Mực colossal | [Cleo Abram, 5,909,819 view, 18 phút](https://www.youtube.com/watch?v=0HlLwG2xN_c) | **Không trống**, dù là góc nghịch lý thấy ở Bilibili |
| Cá voi sát thủ không giết người | [OctoLab, 8,530,232 view, 34 phút](https://www.youtube.com/watch?v=VtrcKTkhDHU) | Đã đông: 5 video dài trên 1 triệu view |

**Kết luận về Bilibili:** chưa thể nói góc nào "mạnh ở Bilibili mà YouTube chưa khai thác", vì thiếu số liệu Bilibili. Hai góc từ tiêu đề Bilibili đáng kiểm tra tiếp là megalodon đối đầu cá voi xanh và Livyatan trong biển hiện đại.

## 6. Cái gì chỉ hợp video ngắn

- Cú giật hình ảnh vài giây: [lights.are.off](https://www.tiktok.com/@lights.are.off/video/6982023570163600645), [lights.are.off](https://www.tiktok.com/@lights.are.off/video/7007614515088985350).
- Edit phim, nhạc hoặc game: [edits12374624](https://www.tiktok.com/@edits12374624/video/7624307024351874324). Còn có rủi ro bản quyền phim và nhạc.
- Đoạn "bằng chứng" quái vật: [longogla](https://www.tiktok.com/@longogla/video/7301850861511118098), [longogla](https://www.tiktok.com/@longogla/video/7634332471823240456). Với kênh khoa học, trình bày như thật sẽ làm mất uy tín.
- Một cảnh thật đơn lẻ: [extremeofficial](https://www.tiktok.com/@extremeofficial/video/7258022773115604250). Chỉ nên dùng làm điểm mở cho câu chuyện lớn hơn, sau khi có quyền sử dụng.
- So kích thước không có câu chuyện: [our_beautiful_ocean](https://www.tiktok.com/@our_beautiful_ocean/video/7340678705821256992) đạt 1,800,000 view, nhưng like/view của cả nhóm so kích thước chỉ 2.4%.
- Thủ công: [drewsanimations](https://www.tiktok.com/@drewsanimation/video/7385647442005527854). View cao nhưng thuộc nhu cầu khác.

## 7. Chuyển thành ý tưởng video dài

Chỉ mượn chủ đề và cơ chế, không sao chép kịch bản, hình ảnh hay cách dựng. Các dữ kiện khoa học trong ý tưởng đều [CHƯA XÁC MINH] và phải kiểm chứng trước khi viết kịch bản.

| Ưu tiên | Tiêu đề thử nghiệm | Hook thử nghiệm | Cơ chế mượn | Cách giữ mạch video dài |
|---|---|---|---|---|
| 1 | The Whale That Hunts With Sound | "In total darkness, this whale doesn't need to see you." | Âm thanh/bí ẩn + săn mồi | Một chuyến lặn: tìm mồi, khóa mục tiêu, tấn công; tách phần đã đo khỏi phần còn tranh cãi |
| 2 | Could a Megalodon Really Kill a Blue Whale? | "Everyone knows who wins. The fossils aren't so sure." | Đối đầu + phản bác | Xét từng vòng: kích thước, tốc độ, vết cắn hóa thạch, thời điểm cùng tồn tại |
| 3 | Swallowed by a Whale: What Actually Happens | "His father was filming when the whale came up." | Con người gặp nguy | Mở bằng vụ Chile, rồi giải phẫu họng từng loài cá voi |
| 4 | Where Do the World's Biggest Fish Give Birth? | "The biggest fish on Earth has kept one secret." | Ẩn số khoa học | Điều tra theo manh mối, kết bằng điều vẫn chưa biết |
| 5 | Why Nothing Gets Bigger Than a Blue Whale | "What stops a blue whale from growing one more foot?" | Quy mô + giới hạn | Mỗi chương gỡ một giới hạn: tim, thức ăn, nhiệt, sinh sản |
| 6 | Drop Livyatan Into Today's Ocean | "We're putting a dead predator back in the water." | Giả định | Diễn biến theo ngày, tháng, năm; ghi rõ là mô phỏng |
| 7 | The Sounds That Made Scientists Look Down | "In 1997, the ocean made a sound no one could place." | Âm thanh/bí ẩn | Nhiều hồ sơ: Bloop, 52 Hz, cá nhà táng; mỗi hồ sơ có lời giải |
| 8 | One Dive, Every Giant | "Every thousand feet, something bigger is waiting." | Nỗi sợ vực sâu | Lặn liên tục theo độ sâu; sứa bóng ma và mực là các chặng |

Ý tưởng 1 đứng đầu vì có cả tín hiệu TikTok và vẻ ít cạnh tranh trên YouTube. Điểm yếu: tín hiệu TikTok dựa chủ yếu vào một video.

## 8. Việc còn mở

1. **Số liệu Bilibili.** Cần một người mở thủ công các URL ở mục 4.2 và ghi view, like, ngày, thời lượng; hoặc chọn nguồn dữ liệu được Bilibili cho phép.
2. **Nhu cầu của khán giả Mỹ.** Cần Google Trends hoặc dữ liệu YouTube theo quốc gia.
3. **Độ trống của góc âm thanh cá nhà táng.** Cần thêm nhiều truy vấn YouTube trước khi chốt.
4. **Bản quyền** các đoạn phim người xem quay và phim khoa học: chưa kiểm tra trong phần này.
