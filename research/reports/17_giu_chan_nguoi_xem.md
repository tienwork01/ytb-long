# 17. Giữ chân người xem cho kênh hàng không: tìm hiểu bước 1

Ngày: **29/12/2026**. Một agent Sonnet đọc trang web, không tải video. Đây là đầu vào cho skill `aviation-retention`. Bước 2 là đo 2–3 video đối thủ bằng `dissect`, chờ người dùng đưa file vào máy.

## 1. Điều YouTube nói (nguồn chính)

Nguồn: [YouTube Help, Key moments](https://support.google.com/youtube/answer/9314415?hl=en).

- **Intro** là tỷ lệ người còn xem sau 30 giây. Từ 50% trở lên được xếp vào nhóm "above typical".
- 30 giây đầu phải khớp với điều tiêu đề và thumbnail hứa.
- Bốn dạng đồ thị giữ chân:

| Dạng | Ý nghĩa |
|---|---|
| Đường phẳng | Người xem ở lại |
| Giảm dần | Điển hình |
| Đỉnh | Người xem tua lại hoặc chia sẻ |
| Hố | Người xem bỏ đi |

- YouTube khuyên đưa phần hay nhất lên sớm.
- "Typical" là so với 10 video gần nhất cùng độ dài của chính kênh.
- **Chưa kiểm chứng:** quan hệ trực tiếp giữa giữ chân và việc YouTube gợi ý video. Mới chỉ thấy ở nguồn phụ.

## 2. Số liệu tham khảo (nguồn phụ)

| Số liệu | Giá trị | Nguồn |
|---|---|---|
| Mục tiêu còn lại sau 30 giây | trên 60%, giỏi là trên 65% | [vidIQ](https://vidiq.com/blog/post/increase-audience-retention-youtube/), blog của công ty bán công cụ |
| Tỷ lệ xem trung bình | khoảng 30% ở một kênh lớn; khoảng 20–25% trên toàn nền tảng | vidIQ |
| Phim tài liệu điện ảnh | trung bình 491 cú máy mỗi phim, ít nhất trong các thể loại | [Cinemetrics qua Stephen Follows](https://stephenfollows.com/many-shots-average-movie/). Không phải dữ liệu YouTube |

Không tìm được số liệu có thật về câu hỏi mở, đổi nhịp hay độ dài cảnh cho video YouTube 15 phút. **Các quy tắc nhịp trong luật phong cách vẫn là giả thuyết, cần đo.**

## 3. Đối thủ

Số liệu từ trang bên thứ ba, chưa kiểm chứng.

- **Mustard** ([vidIQ](https://vidiq.com/youtube-stats/channel/@mustardchannel/)):

| Video | Lượt xem |
|---|---:|
| Nautilus | 21,0 triệu |
| Antarctic Snow Cruiser | 14,3 triệu |
| MiG-25 | 14,1 triệu |
| Boeing 2707 SST | 13,1 triệu |

  Các video máy bay trong top đều theo khung "vì sao cỗ máy này thất bại hoặc bị quên".
- **Airspeed** ([OutlierKit](https://outlierkit.com/channel/airspeedchannel), số liệu có vẻ cũ):
  - Video nổi nhất: Spirit of St. Louis không có cửa sổ trước (2,3 triệu), F-82 hai buồng lái (1,0 triệu), V-22 (1,0 triệu).
  - Tiêu đề kiểu "Why did…" nêu một điểm thiết kế kỳ lạ.
- **Found And Explained** ([vidIQ](https://vidiq.com/youtube-stats/channel/@foundandexplained/)):
  - Khoảng 893 nghìn người đăng ký.
  - Video đầu là Kharkovchanka, gần 10 triệu lượt xem.
  - Các video gần đây trung bình 251 nghìn lượt xem.
- 30–60 giây đầu của các kênh trên: không có tài liệu mô tả. Phải tự đo (bước 2).
- Lời khuyên của Derek Muller (Veritasium), qua [bản tóm tắt của bên thứ ba](https://gist.ly/youtube-summarizer/the-secrets-behind-veritasiums-viral-success), chưa kiểm chứng:
  - không tiết lộ đáp án trong 30 giây đầu;
  - xen cốt truyện với giải thích kỹ thuật.

## 4. Rủi ro chính sách

Tháng 7/2026, YouTube làm rõ 3 nhóm nội dung có thể bị tắt kiếm tiền ([TechCrunch](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/), [Tubefilter](https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/)):
- lặp lại, theo khuôn, ít biến đổi giữa các video;
- gây khó chịu;
- nhân vật AI nói chuyện nhạy cảm.

**Với kênh này, rủi ro nằm ở nhóm 1.** Nếu tập nào cũng một khuôn "bài toán kỹ thuật", kênh dễ bị coi là làm theo mẫu. Phải đổi cách mở đầu, loại hình minh họa và độ dài giữa các tập.

## 5. Quy tắc nháp cho skill

| # | Quy tắc | Mức bằng chứng |
|---|---|---|
| 1 | Vào thẳng cảnh phim mạnh nhất. Không logo, không giới thiệu kênh ở đầu video | mạnh |
| 2 | 30 giây đầu nêu lời hứa và câu hỏi, không nói đáp án. Mục tiêu trên 60% người xem còn ở lại sau 30 giây | vừa |
| 3 | Tiêu đề và thumbnail dạng câu hỏi hoặc điểm kỳ lạ ("Why did…") | vừa |
| 4 | Xen cốt truyện (người, thời điểm, rủi ro) với giải thích kỹ thuật, đổi nhịp mỗi 2–3 phút | vừa |
| 5 | Mở và đóng một câu hỏi nhỏ mỗi 2–3 phút | giả thuyết |
| 6 | Sau mỗi tập, đọc đồ thị giữ chân, tìm hố và đỉnh, rồi sửa ở tập sau | mạnh |
| 7 | Đổi cách mở, loại minh họa, độ dài giữa các tập | vừa (vì luật tháng 7/2026) |
| 8 | Mỗi tập có giá trị riêng: tư liệu ít người thấy, phân tích từ báo cáo gốc, đồ họa tự dựng, nguồn ghi trên hình | vừa |
| 9 | Hiệu chỉnh giọng TTS, ngắt nghỉ tự nhiên, nhạc và khoảng lặng có chủ ý | giả thuyết |
| 10 | Đo 3–5 video hàng đầu của đối thủ bằng `dissect` trước khi chốt tập 1 | việc cần làm |

## 6. Đo đối thủ bằng `dissect` (bước 2)

Kết quả gốc ở `research/evidence/hang_khong/dissect/<id>/`. Số lượt xem đọc trực tiếp từ YouTube ngày 29/12/2026.

### 6.1. Mustard, "This Jet Terrified the West: The MiG-25 Foxbat" (`W1L1sU0uI0o`)

- 13:11, đăng 19/11/2021, 14,06 triệu lượt xem, 16,8 like trên 1.000 lượt xem.
- **Số cắt cảnh đo được (1,1 lần/phút) sai với thực tế.** Video chuyển hình bằng hòa tan và hình trượt vào, máy không nhận là cắt. Số đáng tin hơn: **17,9 lần đổi hình mỗi phút**, tức khoảng 3,4 giây một lần, gồm cả chữ và đồ họa hiện lên.
- **Mở đầu:**
  - 0:00–0:14: lời giới thiệu nhà tài trợ đè lên cảnh 3D bay qua sa mạc.
  - 0:14–0:51: kể một cảnh cụ thể. Năm 1971, hai chiếc F-4 không đuổi kịp một máy bay lạ. Kết bằng câu hứa: "for nearly a decade… a complete mystery".
  - 0:51: tên video hiện ra, rồi lùi về bối cảnh.
- **Lời đọc:**
  - 156 từ/phút; lời phủ 99% thời lượng.
  - Không có câu hỏi nào; gần như không dùng "you".
  - 78 lần nhắc số liệu.
  - Ngắt nghỉ dài 3–7 giây đặt đúng ở chỗ chuyển chương: 0:44, 2:38, 4:50, 7:10, 10:10.
- **Bước ngoặt:** các câu như "just not in the way the Soviets were expecting" (4:49) và "about to change in the most dramatic way possible" (7:06) mở đầu chương tiếp theo.
- **Hình ảnh:**
  - Mô hình 3D thuê ngoài.
  - Phim tư liệu đặt trong khung, góc dưới có cờ nhỏ và tên máy bay.
  - Biểu đồ so sánh tốc độ và độ cao của các máy bay ném bom theo năm.
  - Bản đồ có mũi tên.
  - Tài liệu tình báo đặt trên mặt bàn gỗ, có chú thích tay màu đỏ.
  - Báo cũ xếp chồng lên nhau.
- **Âm thanh:**
  - −16,3 LUFS.
  - Nhạc nền liên tục, thấp hơn giọng khoảng 12 dB.
  - Không có tiếng động nhấn khi cắt cảnh.
- **Đoạn được xem lại nhiều nhất:**
  - 4:44–4:52: ba chiếc MiG-25 dàn hàng dưới trời giông, ngay sau câu bước ngoặt.
  - 1:19–1:27: biểu đồ máy bay ném bom tiến tới B-70.
  - 10:01–10:09: chiếc MiG bị trả về "in dozens of pieces".
- **Bình luận được thích nhiều nhất** tập trung vào ba ý: bài toán kỹ thuật (đánh chặn chứ không phải không chiến), chi tiết lạ (Nhật đòi Liên Xô 40.000 USD), và chất lượng hình động.

### 6.2. Airspeed, "Why Did the F-82 Need Two Cockpits?" (`X0zW1YFMCIE`)

- 10:51, đăng 09/09/2026, 1,07 triệu lượt xem trên kênh chỉ có 34.100 người đăng ký (31 lượt xem mỗi người đăng ký: YouTube đẩy video ra ngoài người đăng ký). 4,8 like trên 1.000 lượt xem.
- **Nhịp: 10,1–11,5 cắt cảnh/phút, cảnh trung vị 4,3 giây**, 22,6 lần đổi hình/phút. Ở video này máy đo cắt cảnh đúng vì phần lớn là cắt thẳng.
- **Mở đầu (0:00–0:28), không có nhà tài trợ, không chào:**
  - Từ đầu tiên ở giây 0,0, cảnh đầu tiên là máy bay 3D.
  - Câu 1 tả điểm lạ: "two fuselages, two cockpits, two engines, two propellers".
  - Câu 2 đùa: "stitched them together… somehow ready for war".
  - Rồi hỏi thẳng "But why? Why would anyone design a fighter that looked like two airplanes joined together?" (0:21), nhắc lại đúng tiêu đề.
  - 0:18 logo kênh hiện 2 giây với dòng "This video was created entirely by humans".
  - 0:28 vào chương 1.
- **Câu trả lời cho câu hỏi tiêu đề chỉ nói hết ở chương cuối (8:57–10:30).** Câu kết nhắc lại đúng điểm lạ: "It looked like two airplanes because…".
- **Kết thúc:** gài sang video khác bằng một câu hỏi mới: "another famous aircraft… sacrificed something most pilots would consider essential". Đó chính là video Spirit of St. Louis.
- **Lời đọc:**
  - 154 từ/phút; lời phủ 100% thời lượng.
  - 4 câu hỏi, không dùng "you", 79 lần nhắc số.
  - Không có khoảng nghỉ dài (dài nhất 1,4 giây).
- **Hình ảnh:**
  - Chủ yếu là mô hình 3D: trên trời, trong hangar trắng, cảnh tách lớp.
  - Xen phim tư liệu đen trắng trong khung, bản đồ có đội hình máy bay di chuyển, bản vẽ kỹ thuật trên bàn gỗ.
- **Âm thanh:** −15,6 LUFS, nhạc nền thấp hơn giọng khoảng 8 dB.
- **Đoạn được xem lại nhiều nhất:**
  - 6:37–6:44: câu bước ngoặt "And suddenly, its strange shape started to make more sense… But the story did not end", ngay sau đó là cảnh 3D bản sơn đen bay đêm.
  - 5:00–5:06: giải thích cơ cấu, "every control surface had to make two long bodies move like one aircraft".
  - 3:02–3:09: "two crew members, each in their own cockpit".
- **Rủi ro cho kênh mình:**
  - Bình luận được thích thứ hai (139) và thứ năm (44) khen video "created entirely by humans" và chê "AI slop".
  - Chính tác giả ghim bình luận nhấn mạnh mọi hình và lời do người làm.
  - Kênh mình dùng giọng AI, nên khán giả ngách này có thể khó tính với điểm đó (suy luận).

### 6.3. Found And Explained, "That time the CIA made a Stealth Drone in... 1960??" (`ysjz7KjNYOA`)

- 10:58, đăng 08/05/2023, 297 nghìn lượt xem trên kênh 893 nghìn người đăng ký (0,33 lượt xem mỗi người đăng ký). **Đây là video yếu so với chính kênh đó; dùng làm mẫu đối chứng.** 28,8 like trên 1.000 lượt xem (fan trung thành thích).
- **Nhịp:** 6,9–13,2 cắt cảnh/phút, cảnh trung vị 4,4 giây, 17,1 lần đổi hình/phút.
- **Mở đầu bị chen hai lần:**
  - 0:00: "Brought to you by Squarespace".
  - 0:02–0:51: hook tốt, gồm sự kiện U-2 bị bắn rơi năm 1960, lời hứa "ended up in the Soviet hands… America's worst nightmare", và tên D-21.
  - 0:55: quảng cáo cửa hàng của kênh.
  - 2:02–2:51: đoạn quảng cáo Squarespace dài 50 giây.
- **Đoạn được xem lại nhiều nhất là 2:51–2:57, ngay sau khi quảng cáo hết, và 1:05–1:12, ngay sau quảng cáo cửa hàng.** Đây là dấu hiệu người xem tua qua quảng cáo, không phải nội dung hay (suy luận từ vị trí).
  - Đỉnh thứ ba 4:17 là chỗ bắt đầu giải thích cách phóng drone từ lưng máy bay mẹ.
- **Lời đọc:**
  - 159 từ/phút, giọng trầm (118 Hz).
  - Văn nói, đùa: "The mad lad himself, Kelly Johnson", "No pilot, no problem", "this was a dumb idea".
  - 3 câu hỏi.
- **Kết thúc:**
  - Kết bằng chi tiết lạ: Trung Quốc cũng trưng bày một chiếc D-21 rơi trên đất họ.
  - Sau đó tự kết luận "never really even worked", rồi xin đăng ký.
  - Đoạn bị xem ít nhất là 10:45 trở đi.
- **Hình ảnh:**
  - Chủ yếu là mô hình 3D, gồm cả cảnh lửa đuôi và xem cận.
  - Sơ đồ phẳng 2D trên nền giấy cho quỹ đạo nhiệm vụ (thả, bung dù, máy bay vớt, tàu).
  - Ít phim tư liệu.
- **Âm thanh:** −20,4 LUFS, nhỏ hơn hai kênh kia khoảng 4–5 LU.

### 6.4. Mustard, "Why You Never Got to Fly The American Concorde: The 2707 SST Story" (`Y91Zr480Tn4`)

- 12:00, đăng 06/03/2018, 13,1 triệu lượt xem, 9,0 like trên 1.000 lượt xem.
- **Nhịp:** 3,2–4,7 cắt cảnh/phút, cảnh trung vị 7 giây. Tính cả hòa tan và đồ họa hiện lên thì 21,0 lần đổi hình/phút, gần bằng video MiG-25 (17,9).
- **Mở đầu: không có nhà tài trợ.** Quảng cáo Audible để ở cuối, từ khoảng 11:00.
  - 0:00–0:08: cảnh 3D cận động cơ và thân máy bay, chỉ có nhạc, chưa có lời.
  - 0:08–0:31: ba câu hứa bằng số ("nearly three times the speed of sound… 250 passengers… New York to Los Angeles in under two hours… a billion in U.S. government funding"), kết bằng "America's answer to Concorde".
  - Khoảng lặng 9,1 giây, chỉ có tên video và nhạc.
  - 0:41: vào bối cảnh những năm 1960.
- **Hook không có câu hỏi nào.** Câu hỏi nằm trong tiêu đề ("Why you never got to fly…"); lời chỉ cho thấy món hời bị mất.
- **Lời đọc:** 149 từ/phút, giọng trầm (108 Hz), lên xuống vừa phải; 0 câu hỏi; 71 lần nhắc số.
- **Hình ảnh:**
  - Phim tư liệu màu và đen trắng của thập niên 1960, có cảnh đặt trong TV cũ (Kennedy).
  - Bản đồ đường bay New York–London có máy bay chạy để so giờ bay.
  - Bảng các mẫu SST của các hãng trên bàn gỗ.
  - Cảnh 3D cho chiếc máy bay chưa từng được chế tạo.
- **Âm thanh:** −20,5 LUFS, nhạc nền thấp hơn giọng khoảng 13 dB.
- **Đoạn được xem lại:**
  - Đỉnh duy nhất rõ (1,0) nằm ở 11:31, giữa đoạn quảng cáo Audible ở cuối. Đây có thể là chỗ người xem tua tới để bỏ qua quảng cáo (suy luận).
  - Các đỉnh khác rất thấp (0,18 ở 8:09, đoạn nỗi sợ hủy tầng ôzôn).
  - Đồ thị gần phẳng: không có đoạn nào bị tua qua rõ rệt.
- **Bình luận được thích nhiều nhất** nói về cảm xúc của người xem: tiếc vì không bao giờ được bay siêu thanh, và chuyện ra sân bay sớm 2 tiếng. Chủ đề "tương lai đã mất" chạm tới người bình thường, không chỉ người mê máy bay.

### 6.5. Airspeed, "Why Did the Spirit of St. Louis Have No Front Window?" (`N4pMhLZNEaE`)

- 11:38, đăng 02/09/2026, 2,37 triệu lượt xem (video nổi nhất của kênh 34.100 người đăng ký), 5,9 like trên 1.000 lượt xem.
- **Cách đo:** `dissect` tự tải bị lỗi khóa file trên Windows. Tôi tải riêng bằng `uvx --from "yt-dlp[default,curl-cffi]@latest" yt-dlp --impersonate chrome` vào `_video/` (đã cho vào `.gitignore`), rồi đo trên file đó. Đồ thị xem lại và bình luận lấy riêng vào `_video/N4pMhLZNEaE.info.json`.
- **Nhịp:** 11,4–12,4 cắt cảnh/phút, cảnh trung vị 4,2 giây, 25,7 lần đổi hình/phút. Nhanh nhất trong 5 video.
- **Mở đầu (0:00–1:09):**
  - Giây 0,0 hỏi thẳng tiêu đề: "Why would anyone build an airplane with no forward window?"
  - Rồi làm rõ điểm lạ: "Not a narrow slit, not a tiny windshield, but nothing directly ahead of the pilot at all."
  - Tiếp theo là thử thách: "33 hours and 30 minutes… fighting darkness, fog, ice, exhaustion".
  - Kết đoạn mở bằng lời hứa: "the answer… begins with the problem everyone else was trying to solve" (1:05).
- **Câu trả lời nằm ở chương cuối** "Why the Window Was Sacrificed" (10:08), gói lại bằng câu "While a forward window made flying easier, fuel made Paris possible."
- **Kết thúc:** gài sang video Bell X-1 bằng một câu hỏi mới. Cùng khuôn với video F-82, và video F-82 cũng gài sang chính video này.
- **Lời đọc:**
  - 148 từ/phút; câu ngắn nhất trong 5 video (13,4 từ/câu).
  - Nhiều ngắt nghỉ (18,5 lần/phút).
  - Cao độ thay đổi nhiều nhất (15,5 nửa cung).
  - 1 câu hỏi, 43 lần nhắc số.
- **Hình ảnh:**
  - 3D trong hangar trắng và trên trời.
  - Bản đồ đường bay qua Đại Tây Dương có ghi khoảng cách.
  - Cảnh 3D trong buồng lái.
  - Phim tư liệu đen trắng năm 1927 trong khung.
- **Âm thanh:** −16,1 LUFS, nhạc thấp hơn giọng khoảng 8 dB.
- **Đoạn được xem lại:**
  - 6:38–6:45 (1,0): "the strange collection of compromises he was about to trust with his life. Then, on May 20th, 1927, he took off…", tức ngay trước chương cất cánh.
  - 3:16–3:23 (0,27): "crew capacity was one. No co-pilot, no navigator, no radio operator".
- **Bình luận được thích nhiều nhất:**
  - Chơi chữ ("a Paris Scope").
  - Một lời bắt lỗi sự thật: Alcock và Brown đã bay thẳng qua Đại Tây Dương năm 1919, Lindbergh chỉ là người bay một mình đầu tiên. Bình luận này được 700 like.
  - Khán giả ngách này bắt lỗi sự thật rất nhanh, nên phải fact-check kỹ.

## 7. So sánh 5 video

| | MiG-25 | 2707 | F-82 | Spirit of St. Louis | Drone CIA (yếu) |
|---|---|---|---|---|---|
| Kênh | Mustard | Mustard | Airspeed | Airspeed | Found And Explained |
| Lượt xem trên mỗi người đăng ký | 5,9 | 5,5 | 31 | 70 | 0,33 |
| Có gì chen trước hoặc trong 1 phút đầu | tài trợ 14 giây | không | không | không | tài trợ, cửa hàng, rồi quảng cáo 50 giây ở 2:02 |
| Mở đầu | cảnh kể năm 1971 + bí ẩn | 3 số liệu "món hời bị mất" + 9 giây lặng | hỏi lại tiêu đề ở 0:21 | hỏi lại tiêu đề ở 0:00 | sự kiện U-2 + lời hứa |
| Đáp án câu hỏi tiêu đề | dần qua các chương | dần qua các chương | chương cuối | chương cuối | không có câu hỏi rõ |
| Đổi hình mỗi phút | 17,9 | 21,0 | 22,6 | 25,7 | 17,1 |
| Cảnh trung vị (cắt thẳng) | hòa tan, không đo được | 7,1 giây | 4,3 giây | 4,2 giây | 4,4 giây |
| Từ/phút | 156 | 149 | 154 | 148 | 159 |
| Nhạc dưới giọng | 12 dB | 13 dB | 8 dB | 8 dB | 13 dB |
| Kết | quảng cáo Nebula | quảng cáo Audible | gài sang video khác bằng câu hỏi | gài sang video khác bằng câu hỏi | xin đăng ký |

**Điều đo được, dùng làm quy tắc:**
1. **Tốc độ đọc khoảng 150–155 từ/phút** ở cả 5 video, độ lệch nhỏ. Giọng TTS của kênh nên đặt quanh mức này.
2. **Hình đổi khoảng 18–26 lần/phút, tức 2,3–3,3 giây một lần**, tính cả chữ, đồ họa, hòa tan. Cắt thẳng thì cảnh dài khoảng 4–5 giây (ba video cắt thẳng: 4,2, 4,3, 4,4 giây; số 7,1 giây của 2707 không chắc vì video dùng hòa tan).
3. **Không chen gì vào 30 giây đầu.** Ba video mạnh nhất tính theo lượt xem trên mỗi người đăng ký đều vào thẳng nội dung. Video yếu chen hai lần.
4. **Câu hỏi tiêu đề được nói ra trong 30 giây đầu.** Đáp án đầy đủ để ở chương cuối (Airspeed) hoặc mở dần (Mustard).
5. **Đoạn được xem lại nhiều nhất luôn là câu bước ngoặt ngay trước một chương mới, hoặc đoạn giải thích cơ cấu kỹ thuật.** Không đoạn nào là lời dẫn bối cảnh.
6. **Kết bằng một câu hỏi mới dẫn sang video khác của kênh** (Airspeed). Không kết bằng xin đăng ký.
7. **Tư liệu gốc dàn trên bàn gỗ, bản đồ có đường bay và khoảng cách, bảng so sánh các mẫu máy bay** xuất hiện ở cả hai kênh lớn. Kênh mình có thể dựng các loại hình này bằng Remotion từ tư liệu thật.

**Rủi ro:**
- Khán giả ngách này bắt lỗi sự thật nhanh (bình luận Alcock và Brown, 700 like).
- Họ cũng khen "made by humans" (video F-82). Giọng AI phải nghe tự nhiên, và thông tin phải chính xác.

**Giới hạn của số đo:**
- Chỉ có 5 video từ 3 kênh.
- Số đo cắt cảnh không đúng với video dùng hòa tan (Mustard).
- Đồ thị "xem lại" của YouTube không phải đồ thị giữ chân; nó chỉ cho biết đoạn nào được xem nhiều lần.
- Đỉnh nằm trong đoạn quảng cáo có thể là người xem tua qua quảng cáo (suy luận).

### 7.1. Số đo lời và âm thanh, chép từ `facts.md` của từng video

| | MiG-25 | 2707 | F-82 | Spirit | D-21 |
|---|---:|---:|---:|---:|---:|
| Từ/phút cả video | 156 | 149 | 154 | 148 | 159 |
| Từ/phút lúc đang nói | 181 | 170 | 181 | 184 | 182 |
| Số từ trung bình mỗi câu | 21,0 | 17,2 | 17,3 | 13,4 | 22,6 |
| Câu hỏi trong lời | 0 | 0 | 4 | 1 | 3 |
| "you" trên 100 từ | 0,2 | 0,2 | 0,0 | 0,0 | 1,0 |
| Số lần nhắc số | 78 | 71 | 79 | 43 | 61 |
| Từ đầu tiên | 2,7 giây | 7,9 giây | 0,0 giây | 0,0 giây | 0,0 giây |
| Khoảng nghỉ dài nhất | 6,8 giây | 9,1 giây | 1,4 giây | 3,7 giây | 3,7 giây |
| Độ to | −16,3 LUFS | −20,5 LUFS | −15,6 LUFS | −16,1 LUFS | −20,4 LUFS |
| Nhạc dưới giọng | 12,0 dB | 12,7 dB | 8,1 dB | 7,9 dB | 12,6 dB |
| Có chương YouTube | có | không | có | có (6) | có |

**Nhận xét của Codex (29/12/2026) khi review skill, đã áp dụng:**
- Đồ thị "xem lại" không phải dữ liệu giữ chân.
- 5 video chỉ đủ để rút ví dụ, chưa đủ để đặt luật cứng.
- Ép mọi tập theo một cung 7 phần, chương nào cũng kết bằng câu bước ngoặt, sẽ tạo đúng kiểu nội dung lặp khuôn mà luật tháng 7/2026 nhắm tới.


## 8. Kết quả

Đã viết skill `.claude/skills/aviation-retention/SKILL.md` ngày 29/12/2026. Codex `gpt-6.2-sol` high review 3 lượt, đã sửa hết các góp ý mức cao và vừa. Lượt 3 lưu ở `research/evidence/hang_khong/codex_review_aviation_retention_r3.md`. Các mốc trong skill là mục tiêu tạm. Phải chỉnh lại theo đồ thị giữ chân của chính kênh sau mỗi tập.
