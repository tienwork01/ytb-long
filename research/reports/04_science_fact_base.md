# 04. Cơ sở kiến thức khoa học cho Ocean Giants

Ngày lấy dữ liệu: 2026-12-22. Trạng thái: chỉ nghiên cứu. Bảng dữ liệu: `/home/acer/Desktop/youtube-long/research/data/fact_base.csv`

## 1. Kết luận chính

- Có **97 khẳng định** dùng được cho kịch bản: 47 mức cao, 34 mức vừa, 16 mức tranh cãi.
- Mẫu lặp lại rõ nhất là **con số nổi tiếng thường là ước tính, mô hình hoặc lời kể, không phải số đo**. Ví dụ: megalodon 24,3 m, Perucetus 340 tấn, mực khổng lồ 18 m, cá voi trong vụ Essex 85 ft. Đây có thể là góc riêng của kênh: "how do we know?".
- Các đề tài 2025–2026 có nguồn mạnh nhất: nghĩa địa cá voi Diamantina, ca sinh của cá nhà táng, thị giác cá mập Greenland, sửa chữa DNA ở cá voi đầu cong. Bạch tuộc Creta 7–19 m rất hấp dẫn nhưng kích thước đang bị tranh luận.
- Phần lớn khẳng định mới dựa trên **một** nguồn. Trước khi vào kịch bản, mỗi câu then chốt vẫn cần nguồn thứ hai theo quy trình ở mục 5.

## 2. Cách đọc bảng

**Mức chắc chắn** là đánh giá biên tập của báo cáo này, không phải thang điểm của tác giả nghiên cứu:
- **cao**: số đo hoặc quan sát trực tiếp, hoặc kết luận ổn định của cơ quan chuyên môn.
- **vừa**: ước tính hợp lý, một nghiên cứu, một cá thể, hoặc nguồn thứ cấp đáng tin.
- **tranh cãi**: phụ thuộc mô hình hay ngoại suy, hoặc có phản biện công khai.

**Mức đã mở nguồn.** Cột `opened` là "yes" cho cả 97 dòng, nhưng mức đọc khác nhau:
- 40 dòng dựa trên bài bình duyệt mở được toàn văn. Tôi tìm đúng đoạn chứa số liệu, không đọc trọn từng bài.
- 34 dòng dựa trên bài bình duyệt chỉ đọc abstract, lấy qua API của Europe PMC hoặc Crossref. URL trong bảng là DOI để tra cứu; trang nhà xuất bản không được mở.
- 23 dòng còn lại dựa trên trang cơ quan, viện, bảo tàng, tư liệu 1821, báo chí hoặc Guinness.

**Đơn vị.** "t" là tấn mét (1.000 kg); "US ton" là 2.000 lb. Số imperial phần lớn do tôi quy đổi và làm tròn. dB dưới nước (re 1 µPa) không so trực tiếp được với dB trong không khí.

## 3. Bảng khẳng định

### B. Cá voi xanh

| ID | Câu an toàn (EN) | Số liệu (metric · imperial) | Chắc chắn | Nguồn | Lỗi cần tránh | Giá trị kể chuyện |
|---|---|---|---|---|---|---|
| B01 | The longest reliably measured blue whale was about 109 feet long. | 33.26 m · 109.1 ft | cao | [Motani & Pyenson 2024, Downsizing a heavyweight, PeerJ](https://doi.org/10.7717/peerj.16978) [ĐÃ MỞ NGUỒN GỐC] | Nói cá voi xanh thường dài 110 ft | Mốc thước đo cho cả kênh |
| B02 | In a large dataset of measured blue whales, the biggest was about 108 feet, but 95 percent were under about 89. | tối đa 33 m; 95% ≤27.13 m; 75% ≤25.30 m · max 108 ft; 95% ≤89 ft; 75% ≤83 ft | cao | [McClain et al. 2015, Sizing ocean giants, PeerJ](https://doi.org/10.7717/peerj.715) [ĐÃ MỞ NGUỒN GỐC] | Lấy kỷ lục làm kích thước trung bình; quên rằng số liệu săn bắt có phần bị khai sai | So sánh kỷ lục với con bình thường |
| B03 | No one has ever weighed the very largest blue whales whole; the heaviest piecemeal records run from about 136 to 160 metric tons. | 136.4–160.4 t · 150–177 US tons | vừa | [Motani & Pyenson 2024, Downsizing a heavyweight, PeerJ](https://doi.org/10.7717/peerj.16978) [ĐÃ MỞ NGUỒN GỐC] | Nói 200 tấn như số cân thật | Làm sao cân một con cá voi? |
| B04 | A model puts the largest blue whales measured by length at roughly 270 metric tons, but that is a calculation, not a weigh-in. | ~270 t (mô hình) · ~298 US tons (model) | tranh cãi | [Motani & Pyenson 2024, Downsizing a heavyweight, PeerJ](https://doi.org/10.7717/peerj.16978) [ĐÃ MỞ NGUỒN GỐC] | Trộn số mô hình với số cân | Dạy khán giả phân biệt đo và ước tính |
| B05 | NOAA lists Antarctic blue whales at up to 110 feet and more than 330,000 pounds. | tới ~33.5 m; >150 t · up to 110 ft; >330,000 lb | cao | [NOAA Fisheries, Blue Whale](https://www.fisheries.noaa.gov/species/blue-whale) [ĐÃ MỞ NGUỒN GỐC] | Áp số Nam Cực cho mọi quần thể | Bản tóm tắt chuẩn cho khán giả Mỹ |
| B06 | A preserved blue whale heart weighed about 440 pounds, not the size of a car. | 199.5 kg; cao ~1.5 m · 440 lb; ~5 ft tall | vừa | [Guinness World Records, Largest heart](https://www.guinnessworldrecords.com/world-records/largest-heart) [NGUỒN THỨ CẤP] | Tim to bằng xe Volkswagen Beetle | Phá huyền thoại trong 20 giây |
| B07 | In one tagged blue whale, the heart slowed to as few as two beats a minute during dives. | 2 nhịp/phút (thường 4–8) · 2 bpm (typically 4–8) | cao | [Goldbogen et al. 2019, Extreme bradycardia and tachycardia, PNAS](https://doi.org/10.1073/pnas.1914273116) [ĐÃ MỞ NGUỒN GỐC] | Nói mọi cá voi xanh luôn 2 nhịp/phút; đây là một cá thể | Âm thanh nhịp tim làm hook |
| B08 | At the surface, that same whale's heart raced to 25 to 37 beats a minute, near its estimated maximum. | 25–37 nhịp/phút · 25–37 bpm | cao | [Goldbogen et al. 2019, Extreme bradycardia and tachycardia, PNAS](https://doi.org/10.1073/pnas.1914273116) [ĐÃ MỞ NGUỒN GỐC] | Bỏ qua pha nhịp nhanh | Tương phản lặn và nổi |
| B09 | Some of the biggest blue whales may eat up to 6 tons of krill a day. | tới ~5.4 t/ngày (nếu là tấn Mỹ) · up to 6 tons/day | vừa | [NOAA Fisheries, Blue Whale](https://www.fisheries.noaa.gov/species/blue-whale) [ĐÃ MỞ NGUỒN GỐC] | Nói quanh năm ngày nào cũng ăn vậy | Khổng lồ ăn thứ tí hon |
| B10 | Before whaling, baleen whales in the Southern Ocean may have eaten about 430 million metric tons of krill a year. | 430 triệu t/năm (ước tính) · ~474 million US tons/yr | vừa | [Savoca et al. 2021, Baleen whale prey consumption, Nature](https://doi.org/10.1038/s41586-021-03991-5) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Trình bày như số đếm được | Cá voi định hình đại dương |
| B11 | Filter feeding on dense prey swarms is a leading explanation for why whales got so big. | không có số · n/a | vừa | [Goldbogen et al. 2019, Why whales are big but not bigger, Science](https://doi.org/10.1126/science.aax9044) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Nói to chỉ vì nước nâng đỡ | Câu trả lời cho 'why so big' |
| B12 | A roughly 69-foot fin whale had an esophagus only about 4 inches across on the outside. | ~10 cm ở cá voi vây ~21 m · ~4 in in a ~69 ft whale | cao | [Fin whale esophagus morphology 2024, Integrative Organismal Biology](https://doi.org/10.1093/iob/obae020) [ĐÃ MỞ NGUỒN GỐC] | Cá voi tấm sừng nuốt được người; suy từ cá voi vây sang cá voi xanh như số đo | Myth 'swallowed by a whale' |
| B13 | New Zealand blue whale song has dropped in pitch since the 1960s, and no one is certain why. | -0.13 Hz/năm, 1964–2025 · -0.13 Hz per year | vừa | [Blue whale song frequency in Aotearoa New Zealand 2026, JASA Express Letters](https://doi.org/10.1121/10.0041948) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Khẳng định một nguyên nhân duy nhất | Bí ẩn mở |

### S. Cá nhà táng và tàu Essex

| ID | Câu an toàn (EN) | Số liệu (metric · imperial) | Chắc chắn | Nguồn | Lỗi cần tránh | Giá trị kể chuyện |
|---|---|---|---|---|---|---|
| S01 | The longest sperm whale in a major size dataset was 24 meters, but about 95 percent were under 16. | 24 m; 95% ≤15.85 m (Bảng 3; phần chữ của bài ghi 15 m) · 78.7 ft; 95% ≤52 ft | vừa | [McClain et al. 2015, Sizing ocean giants, PeerJ](https://doi.org/10.7717/peerj.715) [ĐÃ MỞ NGUỒN GỐC] | Lấy 24 m làm cỡ con đực thường | Kỷ lục cũ và quần thể sau săn bắt |
| S02 | A mature male sperm whale is typically about 52 feet long; females are much smaller. | đực ~15.8 m, ~41 t; cái ~12 m · male 52 ft, 45 tons; female 40 ft | cao | [NOAA Fisheries, Sperm Whale](https://www.fisheries.noaa.gov/species/sperm-whale) [ĐÃ MỞ NGUỒN GỐC] | Bỏ qua khác biệt đực/cái | Khởi tạo nhân vật |
| S03 | In a study of 37 tagged sperm whales, a typical dive lasted about 45 minutes, followed by about 9 minutes at the surface. | 45 phút lặn; 9 phút nghỉ · 45 min; 9 min | cao | [Watwood et al. 2006, Deep-diving foraging behaviour of sperm whales, J Animal Ecology](https://doi.org/10.1111/j.1365-2656.2006.01101.x) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Dùng kỷ lục làm điển hình | Cấu trúc tập theo một lần nín thở |
| S04 | In three study regions, average maximum dive depths ranged from about 2,100 to 3,200 feet. | 644–985 m · 2,113–3,232 ft | cao | [Watwood et al. 2006, Deep-diving foraging behaviour of sperm whales, J Animal Ecology](https://doi.org/10.1111/j.1365-2656.2006.01101.x) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Nói lần nào cũng lặn 3 km | Thang độ sâu |
| S05 | A 2003 study measured sperm whale sonar clicks at up to 236 underwater decibels, the loudest sound then known from any animal. | 236 dB re 1 µPa (rms) · same unit | vừa | [Mohl et al. 2003, The monopulsed nature of sperm whale clicks, JASA](https://doi.org/10.1121/1.1586258) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | So thẳng dB dưới nước với dB trong không khí; nói click giết người | Âm học, có cảnh báo đơn vị |
| S06 | Male sperm whale slow clicks may carry up to about 43 miles in deep water. | tới ~70 km (mô hình) · ~43 mi (modeled) | vừa | [Extreme rhythm keeping in sperm whale slow clicks 2026, Ann NY Acad Sci](https://doi.org/10.1111/nyas.70289) [ĐÃ MỞ NGUỒN GỐC] | Nói đã ghi được hội thoại xuyên đại dương | Phát hiện 2026 |
| S07 | Researchers analyzed 8,719 sperm whale codas and found at least 143 combinations in regular use. | 8.719 coda; ≥143 tổ hợp · 8,719 codas; ≥143 combinations | vừa | [Sharma et al. 2024, Contextual and combinatorial structure in sperm whale vocalisations, Nature Communications](https://doi.org/10.1038/s41467-024-47221-8) [ĐÃ MỞ NGUỒN GỐC] | Nói AI đã dịch được tiếng cá voi | 'Alphabet' không phải ngôn ngữ |
| S08 | A 2026 study argues that sperm whale codas pattern in some ways like human vowels. | 2 loại: a và i · 2 types: a and i | tranh cãi | [The phonology of sperm whale coda vowels 2026, Proc R Soc B](https://doi.org/10.1098/rspb.2025.2994) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Nói cá voi nói nguyên âm như người | Tranh luận 2026 |
| S09 | In 2026, scientists described a whole sperm whale unit, relatives and non-relatives, helping lift a newborn. | 1 ca sinh; 2 dòng mẹ · 1 birth; 2 matrilines | cao | [Cooperation by non-kin during birth underpins sperm whale social complexity 2026, Science](https://doi.org/10.1126/science.ady9280) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Khái quát từ một ca thành luật | Cảnh cảm xúc có bằng chứng |
| S10 | On November 20, 1820, a sperm whale rammed and sank the Nantucket whaleship Essex. | 20/11/1820 · Nov 20, 1820 | cao | [Owen Chase 1821, Narrative of the Whale-Ship Essex (transcription)](https://whalesite.org/anthology/1821%20-%20Owen%20Chase%20-%20Essex%20Narrative.htm) [ĐÃ MỞ NGUỒN GỐC] | Nói Moby Dick là chuyện thật nguyên vẹn | Mở tập lịch sử Mỹ |
| S11 | First mate Owen Chase judged the whale to be about 85 feet long, which is longer than the longest in modern datasets. | ~25.9 m (mắt nhìn) · ~85 ft (by eye) | tranh cãi | [Owen Chase 1821, Narrative of the Whale-Ship Essex (transcription)](https://whalesite.org/anthology/1821%20-%20Owen%20Chase%20-%20Essex%20Narrative.htm) [ĐÃ MỞ NGUỒN GỐC] | Dùng 85 ft như số đo | Nhân chứng đáng tin đến đâu? |
| S12 | Engineering models suggest tissue in a sperm whale's forehead can reduce stress on the skull during ramming. | không có số · n/a | tranh cãi | [Panagiotopoulou et al. 2016, Architecture of the sperm whale forehead, PeerJ](https://doi.org/10.7717/peerj.1895) [ĐÃ MỞ NGUỒN GỐC] | Nói đầu tiến hóa để đâm tàu | Cơ chế cho cú đâm Essex |

### Q. Mực, bạch tuộc và thân mềm

| ID | Câu an toàn (EN) | Số liệu (metric · imperial) | Chắc chắn | Nguồn | Lỗi cần tránh | Giá trị kể chuyện |
|---|---|---|---|---|---|---|
| Q01 | The longest scientifically verified giant squid is about 39 feet long. | 12 m · 39.4 ft | cao | [McClain et al. 2015, Sizing ocean giants, PeerJ](https://doi.org/10.7717/peerj.715) [ĐÃ MỞ NGUỒN GỐC] | Khẳng định 18 m hay 60 ft là đã đo | Myth lớn nhất về mực |
| Q02 | The median giant squid in one dataset was about 24 feet long, tentacles included. | trung vị 7.29 m · median 23.9 ft | cao | [McClain et al. 2015, Sizing ocean giants, PeerJ](https://doi.org/10.7717/peerj.715) [ĐÃ MỞ NGUỒN GỐC] | Luôn dùng con lớn nhất | So với xe bán tải |
| Q03 | One statistical study argues a 66-foot giant squid is plausible, but nobody has verified one. | 20 m (ngoại suy) · 66 ft (extrapolated) | tranh cãi | [Paxton 2016, Unleashing the Kraken, Journal of Zoology](https://doi.org/10.1111/jzo.12347) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Biến 'plausible' thành 'discovered' | Hai nhà khoa học, hai đáp án |
| Q04 | The heaviest well-documented colossal squid weighed 1,091 pounds. | 495 kg; dài 4.2 m · 1,091 lb; 13.8 ft | cao | [McClain et al. 2015, Sizing ocean giants, PeerJ](https://doi.org/10.7717/peerj.715) [ĐÃ MỞ NGUỒN GỐC] | Lẫn giant với colossal squid | Dài nhất khác nặng nhất |
| Q05 | The first confirmed footage of a colossal squid in the wild, from 2025, shows a one-foot juvenile. | 30 cm; sâu 600 m · ~1 ft; 1,968 ft deep | cao | [The Conversation 2025, First confirmed footage of a colossal squid](https://theconversation.com/a-century-after-its-discovery-scientists-capture-first-confirmed-footage-of-a-colossal-squid-in-the-deep-254584) [NGUỒN THỨ CẤP] | Dùng thumbnail con trưởng thành khổng lồ | 100 năm từ mô tả tới footage |
| Q06 | The colossal squid was first described in 1925 from remains found in a sperm whale's stomach. | 1925 · 1925 | cao | [The Conversation 2025, First confirmed footage of a colossal squid](https://theconversation.com/a-century-after-its-discovery-scientists-capture-first-confirmed-footage-of-a-colossal-squid-in-the-deep-254584) [NGUỒN THỨ CẤP] | Nói loài được phát hiện nhờ tàu ngầm | Cá voi là nhà sưu tập mẫu |
| Q07 | The first published photos of a live giant squid in the wild were taken about 3,000 feet down off Japan. | 900 m; mực dài >8 m; công bố 2005 · 2,953 ft; >26 ft; published 2005 | cao | [Kubodera & Mori 2005, First-ever observations of a live giant squid in the wild, Proc R Soc B](https://pmc.ncbi.nlm.nih.gov/articles/PMC1559985/) [ĐÃ MỞ NGUỒN GỐC] | Nói 2012 là lần đầu ghi nhận sống | Cuộc săn ảnh |
| Q08 | In 2019, a U.S. team filmed a giant squid at least 10 to 12 feet long. | 3–3.7 m · 10–12 ft | cao | [NOAA Ocean Exploration 2019, Here Be Monsters](https://oceanexplorer.noaa.gov/expedition-feature/19biolum-logs-jun20/) [ĐÃ MỞ NGUỒN GỐC] | Thổi kích thước con trong video | Mồi giả phát sáng e-jelly |
| Q09 | A giant squid eyeball has been documented at about 10.6 inches across. | ~27 cm; đồng tử 9 cm · ~10.6 in; pupil 3.5 in | cao | [Nilsson et al. 2012, A unique advantage for giant eyes in giant squid, Current Biology](https://doi.org/10.1016/j.cub.2012.02.031) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Nói 40 cm như số đo | Cận cảnh thị giác |
| Q10 | Giant eyes may help squid spot an approaching sperm whale from about 400 feet away, though researchers have debated that idea. | >120 m, dưới độ sâu 600 m (mô hình) · >394 ft (modeled) | tranh cãi | [Nilsson et al. 2013, reply on giant squid eyes, BMC Evolutionary Biology](https://doi.org/10.1186/1471-2148-13-187) [ĐÃ MỞ NGUỒN GỐC] | Trình bày giả thuyết như sự thật | Cuộc chạy đua vũ trang |
| Q11 | A living colossal squid's eyes are estimated at about the size of a soccer ball. | ~27 cm · ~10.6 in | vừa | [Te Papa, The eyes of the colossal squid](https://www.tepapa.govt.nz/digital-museum/explore-digital-museum/colossal-squid/anatomy-colossal-squid/eyes-colossal-squid) [ĐÃ MỞ NGUỒN GỐC] | Bằng bánh xe | Đạo cụ so sánh quen với người Mỹ |
| Q12 | In 2026, researchers reported giant squid DNA in six seawater samples off Western Australia. | 6 mẫu; khảo sát tới 4.510 m · 6 samples; survey to 14,797 ft | vừa | [ScienceDaily 2026, Giant squid discovery off Australia (Curtin University release)](https://www.sciencedaily.com/releases/2026/05/260513221807.htm) [NGUỒN THỨ CẤP] | Nói vừa quay hay bắt được con mực | Truy tìm bằng DNA |
| Q13 | Fossil jaws suggest some Cretaceous octopuses reached roughly 23 to 62 feet. | ~7–19 m (tính từ hàm) · ~23–62 ft (calculated) | tranh cãi | [Ikegami et al. 2026, Earliest octopuses were giant top predators in Cretaceous oceans, Science](https://doi.org/10.1126/science.aea6285) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Nói tìm thấy bạch tuộc 19 m nguyên con | 'Real Kraken' 2026 |
| Q14 | Not every cephalopod expert accepts the 62-foot octopus estimate. | 19 m bị nghi ngờ · 62 ft questioned | tranh cãi | [The Conversation 2026, Were enormous octopuses apex predators in ancient oceans?](https://theconversation.com/were-enormous-octopuses-apex-predators-in-ancient-oceans-281518) [NGUỒN THỨ CẤP] | Bỏ phản biện | Twist giữa tập |

### J. Sứa và siphonophore

| ID | Câu an toàn (EN) | Số liệu (metric · imperial) | Chắc chắn | Nguồn | Lỗi cần tránh | Giá trị kể chuyện |
|---|---|---|---|---|---|---|
| J01 | Some siphonophores are reported to reach about 100 feet or more. | >30 m · >98 ft | cao | [Mapstone 2014, Global diversity and review of Siphonophorae, PLOS ONE](https://doi.org/10.1371/journal.pone.0087737) [ĐÃ MỞ NGUỒN GỐC] | Gọi là một con sứa | Một động vật hay nhiều? |
| J02 | In 2020, a siphonophore's outer ring was estimated at 154 feet long off Australia. | ~47 m (ước tính từ ROV) · ~154 ft (ROV estimate) | vừa | [Newsweek 2020, 150-foot string-like organism](https://www.newsweek.com/otherworldly-150-foot-long-string-like-organism-deep-sea-millions-interconnected-clones-1496512) [NGUỒN THỨ CẤP] | Nói đã đo chính thức 120 m | Ứng viên động vật dài nhất |
| J03 | The famous 120-foot lion's mane jellyfish comes from one account published in 1865. | 36.6 m · 120 ft | tranh cãi | [McClain et al. 2015, Sizing ocean giants, PeerJ](https://doi.org/10.7717/peerj.715) [ĐÃ MỞ NGUỒN GỐC] | Trình bày như kỷ lục hiện đại | Một con số sống 160 năm |
| J04 | The giant phantom jelly trails arms that can grow to more than 33 feet; MBARI says it has seen it only nine times. | >10 m; 9 lần gặp · >33 ft; 9 sightings | cao | [MBARI, Giant phantom jelly](https://www.mbari.org/animal/giant-phantom-jelly/) [ĐÃ MỞ NGUỒN GỐC] | Bịa hành vi săn người | Cảnh bí ẩn nửa đêm |

### M. Megalodon và cá mập

| ID | Câu an toàn (EN) | Số liệu (metric · imperial) | Chắc chắn | Nguồn | Lỗi cần tránh | Giá trị kể chuyện |
|---|---|---|---|---|---|---|
| M01 | The largest megalodon may have reached about 80 feet, if a set of assumptions holds. | ~24.3 m (giả định) · ~79.7 ft (hypothetical) | tranh cãi | [Shimada et al. 2025, Reassessment of Otodus megalodon, Palaeontologia Electronica](https://doi.org/10.26879/1502) [ĐÃ MỞ NGUỒN GỐC] | Nói 'scientists confirm 80-foot megalodon' | Phân rã cách ra con số |
| M02 | Earlier studies put megalodon's maximum length somewhere between about 49 and 66 feet. | 15–20 m · 49–66 ft | vừa | [Shimada et al. 2025, Reassessment of Otodus megalodon, Palaeontologia Electronica](https://doi.org/10.26879/1502) [ĐÃ MỞ NGUỒN GỐC] | Chọn một số và giấu khoảng | Biểu đồ khoảng ước tính |
| M03 | Megalodon was probably more slender than a scaled-up great white. | cột sống 11.1 m ở một mẫu · vertebral column ~36 ft in one specimen | vừa | [Shimada et al. 2025, Reassessment of Otodus megalodon, Palaeontologia Electronica](https://doi.org/10.26879/1502) [ĐÃ MỞ NGUỒN GỐC] | Vẽ great white phóng to | Tái dựng hình dáng trước/sau |
| M04 | At 80 feet, one model puts megalodon at about 94 metric tons. | ~94 t · ~104 US tons | tranh cãi | [Shimada et al. 2025, Reassessment of Otodus megalodon, Palaeontologia Electronica](https://doi.org/10.26879/1502) [ĐÃ MỞ NGUỒN GỐC] | Ghép chiều dài mới với cân nặng kiểu cũ | Giá của sự khổng lồ |
| M05 | One study estimates megalodon pups were around 12 feet long at birth. | 3.6–3.9 m · 11.8–12.8 ft | tranh cãi | [Shimada et al. 2025, Reassessment of Otodus megalodon, Palaeontologia Electronica](https://doi.org/10.26879/1502) [ĐÃ MỞ NGUỒN GỐC] | Nói đã tìm thấy sơ sinh nguyên con | Em bé to hơn người |
| M06 | A 3D model of a 52-foot megalodon came out at about 68 US tons. | 15.9 m; 61.56 t · 52 ft; ~68 US tons | tranh cãi | [Cooper et al. 2022, O. megalodon 3D modeling, Science Advances](https://doi.org/10.1126/sciadv.abm9424) [ĐÃ MỞ NGUỒN GỐC] | Không nói mô hình dựa trên great white | Hai mô hình đối đầu |
| M07 | The best-dated fossils suggest megalodon died out about 3.6 million years ago. | ~3.6 triệu năm · ~3.6 million years | cao | [Boessenecker et al. 2019, Early Pliocene extinction of O. megalodon, PeerJ](https://doi.org/10.7717/peerj.6088) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Megalodon còn sống ở Mariana | Myth còn sống |
| M08 | Chemistry in fossil teeth indicates megalodon ran warmer than the surrounding sea. | không ghi số trong abstract · n/a | vừa | [Endothermic physiology of extinct megatooth sharks 2023, PNAS](https://doi.org/10.1073/pnas.2218153120) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Nói máu nóng y như thú | Động cơ đắt đỏ |
| M09 | Nitrogen isotopes suggest megalodon fed higher up the food web than any known marine species. | δ15N 22.9 ± 4.4‰ · same unit | vừa | [Cenozoic megatooth sharks occupied extremely high trophic positions 2022, Science Advances](https://doi.org/10.1126/sciadv.abl6529) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Nói chỉ ăn cá voi | Siêu săn mồi |
| M10 | In the Early Pliocene, great whites and megalodon seem to have fed at similar levels, so they may have competed. | không có số · n/a | tranh cãi | [McCormack et al. 2022, Trophic position of O. megalodon and great white sharks, Nature Communications](https://doi.org/10.1038/s41467-022-30528-9) [ĐÃ MỞ NGUỒN GỐC] | Nói great white đã giết megalodon | Nghi phạm tuyệt chủng |
| M11 | A 2026 study supports a megalodon nursery along the ancient western Mediterranean. | 1 vùng (Reverté) · 1 site (Reverté) | vừa | [The Iberian fossil record of O. megalodon 2026, Biology Letters](https://doi.org/10.1098/rsbl.2025.0640) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Nói mọi răng nhỏ đều là nhà trẻ | Phát hiện 2026 |
| M12 | The largest reliably measured whale shark was about 62 feet long. | 18.8 m · 61.7 ft | vừa | [McClain et al. 2015, Sizing ocean giants, PeerJ](https://doi.org/10.7717/peerj.715) [ĐÃ MỞ NGUỒN GỐC] | Nói 20 m là đã đo chuẩn | Cá lớn nhất còn sống |
| M13 | At least 14 great whites near Mexico carried scars left by large squid. | ≥14 cá thể · ≥14 sharks | cao | [White sharks and large squids at Guadalupe Island 2020, Scientific Reports](https://doi.org/10.1038/s41598-020-74294-4) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Nói thủ phạm chắc chắn là giant squid | Trận đấu không ai thấy |

### P. Sinh vật biển tiền sử

| ID | Câu an toàn (EN) | Số liệu (metric · imperial) | Chắc chắn | Nguồn | Lỗi cần tránh | Giá trị kể chuyện |
|---|---|---|---|---|---|---|
| P01 | Perucetus was announced as a contender for the heaviest animal ever, at 85 to 340 metric tons. | 85–340 t (2023) · 94–375 US tons | tranh cãi | [Motani & Pyenson 2024, Downsizing a heavyweight, PeerJ](https://doi.org/10.7717/peerj.16978) [ĐÃ MỞ NGUỒN GỐC] | Dừng ở tin 2023 | Mở vụ án |
| P02 | A 2024 reanalysis cut Perucetus to about 60 to 70 metric tons at 17 meters long. | 60–70 t; tới 98–114 t nếu dài 20 m · 66–77 US tons; 108–126 at 66 ft | vừa | [Motani & Pyenson 2024, Downsizing a heavyweight, PeerJ](https://doi.org/10.7717/peerj.16978) [ĐÃ MỞ NGUỒN GỐC] | Vẫn gọi nặng hơn cá voi xanh | Khoa học tự sửa sai |
| P03 | Basilosaurus grew to about 49 to 59 feet and ate smaller whales. | 15–18 m · 49–59 ft | cao | [Voss et al. 2019, Stomach contents of Basilosaurus isis, PLOS ONE](https://doi.org/10.1371/journal.pone.0209021) [ĐÃ MỞ NGUỒN GỐC] | Vẽ như rắn biển hay bò sát | Bằng chứng trong dạ dày |
| P04 | Livyatan was a sperm whale relative with teeth more than 14 inches long. | >36 cm; đầu dài 3 m · >14 in; ~10 ft head | cao | [Lambert et al. 2010, The giant bite of a new raptorial sperm whale, Nature](https://doi.org/10.1038/nature09067) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Nói đã có bằng chứng đánh nhau với megalodon | Đối thủ cùng thời |
| P05 | Ichthyotitan may have been about 82 feet long, based on pieces of jawbone. | ~25 m · ~82 ft | vừa | [Lomax et al. 2024, The last giants, PLOS ONE](https://doi.org/10.1371/journal.pone.0300289) [ĐÃ MỞ NGUỒN GỐC] | Nói dài hơn cá voi xanh, hay có bộ xương đủ | Cô bé tìm xương hàm |
| P06 | A fossil flipper suggests one large ichthyosaur was built to hunt quietly. | vây dài ~1 m · ~3.3 ft flipper | vừa | [Lindgren et al. 2025, Adaptations for stealth in the wing-like flippers of a large ichthyosaur, Nature](https://doi.org/10.1038/s41586-025-09271-w) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Nói bơi hoàn toàn im lặng | Thợ săn tàng hình 2025 |
| P07 | The TV-famous 82-foot Liopleurodon is not supported; one reconstructed specimen is about 19 feet. | 5.83 m, 1.8 t so với 25 m · 19 ft, ~2 US tons vs 82 ft | cao | [Body reconstruction and size estimation of plesiosaurs 2026, PeerJ](https://doi.org/10.7717/peerj.21146) [ĐÃ MỞ NGUỒN GỐC] | Dùng số 25 m của phim | Myth hoài niệm 1999 |
| P08 | The heaviest plesiosaur in a 2026 study weighed about 14 US tons. | 12.824 kg; 10.35 m · 28,272 lb; 34 ft | vừa | [Body reconstruction and size estimation of plesiosaurs 2026, PeerJ](https://doi.org/10.7717/peerj.21146) [ĐÃ MỞ NGUỒN GỐC] | Pliosaur 25 tới 45 tấn | Xếp hạng lại quái vật |
| P09 | Dunkleosteus may have topped out around 13 and a half feet, not 30. | ~4.1 m; điển hình 3.4 m · ~13.5 ft; typical 11 ft | vừa | [Engelman 2023, A Devonian Fish Tale, Diversity](https://doi.org/10.3390/d15030318) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Vẫn vẽ dài 10 m | Quái vật bị thu nhỏ |

### D. Kỷ lục lặn

| ID | Câu an toàn (EN) | Số liệu (metric · imperial) | Chắc chắn | Nguồn | Lỗi cần tránh | Giá trị kể chuyện |
|---|---|---|---|---|---|---|
| D01 | The deepest dive recorded in one tagging study of Cuvier's beaked whales was 9,816 feet. | 2.992 m · 9,816 ft | cao | [Schorr et al. 2014, Record-breaking dives of Cuvier's beaked whales, PLOS ONE](https://doi.org/10.1371/journal.pone.0092633) [ĐÃ MỞ NGUỒN GỐC] | Gán kỷ lục cho cá nhà táng | Nhân vật bất ngờ |
| D02 | One Cuvier's beaked whale stayed down for 222 minutes. | 222 phút · 3 h 42 min | vừa | [PBS North Carolina 2020, Record breaking whale dive](https://www.pbsnc.org/blogs/science/record-whale-dive/) [NGUỒN THỨ CẤP] | Nói loài này thường lặn gần 4 giờ | Đồng hồ đếm trên màn hình |
| D03 | The median foraging dive for these whales was 59 minutes. | 59 phút (3.680 lượt lặn) · 59 min (3,680 dives) | cao | [Quick et al. 2020, Extreme diving in mammals, J Experimental Biology](https://doi.org/10.1242/jeb.222109) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Chỉ nêu kỷ lục | Bình thường đã phi thường |

### L. Tuổi thọ

| ID | Câu an toàn (EN) | Số liệu (metric · imperial) | Chắc chắn | Nguồn | Lỗi cần tránh | Giá trị kể chuyện |
|---|---|---|---|---|---|---|
| L01 | The largest Greenland shark tested was estimated at 392 years old, give or take 120. | 392 ± 120 năm (95.4%) · 392 ± 120 years | vừa | [Nielsen et al. 2016, Eye lens radiocarbon in the Greenland shark, Science](https://doi.org/10.1126/science.aaf1703) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Nói 'a 512-year-old shark'; nói sinh năm 1505 | Dạy khoảng bất định |
| L02 | Greenland sharks live at least 272 years, making them the longest-lived vertebrates known. | ≥272 năm · ≥272 years | cao | [Nielsen et al. 2016, Eye lens radiocarbon in the Greenland shark, Science](https://doi.org/10.1126/science.aaf1703) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Nói động vật sống lâu nhất; quên chữ vertebrate | Câu an toàn nhất |
| L03 | Greenland sharks may not reach sexual maturity until around age 156. | ≥156 ± 22 năm · ≥156 ± 22 years | vừa | [Nielsen et al. 2016, Eye lens radiocarbon in the Greenland shark, Science](https://doi.org/10.1126/science.aaf1703) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Bỏ sai số | Vì sao dễ tổn thương |
| L04 | Despite the stories, Greenland sharks aren't blind: a 2026 study found an intact visual system. | cá thể >100 tuổi · over 100 years old | cao | [The visual system of the Greenland shark 2026, Nature Communications](https://doi.org/10.1038/s41467-025-67429-6) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Ký sinh làm mù mọi con | Myth cập nhật 2026 |
| L05 | Greenland shark hearts show heavy signs of aging, yet the animals appeared healthy. | tuổi thọ ~300 năm theo bài · ~300-year lifespan cited | vừa | [Resilience to cardiac aging in Greenland shark 2026, Aging Cell](https://doi.org/10.1111/acel.70505) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Nói loài này không lão hóa | Nghịch lý trái tim |
| L06 | Bowhead whales can live more than 200 years, longer than any other mammal. | >200 năm · >200 years | cao | [Evidence for improved DNA repair in the long-lived bowhead whale 2025, Nature](https://doi.org/10.1038/s41586-025-09694-5) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Trích 211 tuổi như giấy khai sinh | Sinh trước Nội chiến Mỹ |
| L07 | Bowhead cells repair broken DNA unusually well, which may help explain their long lives. | không có số · n/a | vừa | [Evidence for improved DNA repair in the long-lived bowhead whale 2025, Nature](https://doi.org/10.1038/s41586-025-09694-5) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Hứa chữa ung thư cho người | Khoa học 2025 |
| L08 | A bowhead taken in 2007 carried a lance fragment patented in 1879, and was estimated at 115 to 130 years old. | mảnh ~9 cm; 115–130 tuổi · 3.5 in; 115–130 yr | vừa | [AP via NBC News 2007, Netted whale hit by lance a century ago](https://www.nbcnews.com/id/wbna19195624) [NGUỒN THỨ CẤP] | Nói mảnh vỡ chứng minh 200 tuổi | Vật chứng xuyên thế kỷ |

### O. Orca săn mồi

| ID | Câu an toàn (EN) | Số liệu (metric · imperial) | Chắc chắn | Nguồn | Lỗi cần tránh | Giá trị kể chuyện |
|---|---|---|---|---|---|---|
| O01 | In May 2022, orcas killed at least two white sharks in South Africa in just over an hour. | ≥2 con trong ~71 phút · ≥2 in ~71 min | cao | [Towner et al. 2023, Direct observation of killer whales preying on white sharks, Ecology](https://doi.org/10.1002/ecy.3875) [ĐÃ MỞ NGUỒN GỐC] | Nói mọi orca đều săn cá mập trắng | Drone bắt được khoảnh khắc |
| O02 | DNA from bite wounds confirmed orcas fed on a white shark in Australia. | 1 xác; sự kiện 10/2023 · 1 carcass; Oct 2023 | cao | [Genetic evidence of killer whale predation on white sharks in Australia 2025, Ecology and Evolution](https://doi.org/10.1002/ece3.70786) [ĐÃ MỞ NGUỒN GỐC] | Suy từ hình ảnh mà không nêu DNA | Pháp y biển |
| O03 | Off California, brief orca visits pushed white sharks away from a hunting site. | đảo Southeast Farallon · Southeast Farallon Island | cao | [Jorgensen et al. 2019, Killer whales redistribute white shark foraging pressure, Scientific Reports](https://doi.org/10.1038/s41598-019-39356-2) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Nói cá mập bỏ đi vĩnh viễn | Bối cảnh Mỹ |
| O04 | But a 12-year Australian record shows white sharks also vanish for weeks without a known orca attack. | vắng 69 ngày sau orca; dài nhất 92 · 69 days after orcas; longest 92 | vừa | [Absence or avoidance? White shark response to killer whale predation risk 2026, Wildlife Research](https://doi.org/10.1071/wr25088) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Quy mọi vắng mặt cho orca | Twist 2026 |
| O05 | Orcas have been documented killing blue whales, including an adult, off Western Australia. | 3 ca, 2019 và 2021 · 3 kills, 2019 and 2021 | vừa | [CNN 2022, Orcas killing an adult blue whale (reporting Marine Mammal Science)](https://edition.cnn.com/2022/02/06/australia/orcas-hunt-kill-adult-blue-whale-intl-scli) [NGUỒN THỨ CẤP] | Nói chuyện xảy ra thường xuyên | Vua bị hạ |
| O06 | In one Antarctic study, wave-washing orcas took 12 of the 16 Weddell seals they attacked. | 12/16 (75%); TB 4.1 đợt sóng · 12 of 16 (75%); avg 4.1 waves | cao | [Pitman & Durban 2011, Pack ice killer whales, Marine Mammal Science](https://doi.org/10.1111/j.1748-7692.2010.00453.x) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Áp tỷ lệ này cho mọi orca | Phối hợp chiến thuật |
| O07 | Fossils show large orca relatives equipped to hunt big prey lived more than two million years ago. | 7.2–7.7 m; 2.6–2.1 triệu năm · 24–25 ft; 2.6–2.1 million yr | vừa | [A large orca from the Lower Pleistocene 2026, PeerJ](https://doi.org/10.7717/peerj.21890) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Nói đó chính là orca hiện đại | Nguồn gốc kẻ săn mồi |

### W. Whale fall

| ID | Câu an toàn (EN) | Số liệu (metric · imperial) | Chắc chắn | Nguồn | Lỗi cần tránh | Giá trị kể chuyện |
|---|---|---|---|---|---|---|
| W01 | A whale skeleton on the deep seafloor can support life for years to decades. | nhiều năm tới nhiều thập kỷ · years to decades | cao | [NOAA Ocean Service, What is a whale fall?](https://oceanservice.noaa.gov/facts/whale-fall.html) [ĐÃ MỞ NGUỒN GỐC] | Nói luôn đủ 100 năm | Cái chết nuôi sự sống |
| W02 | In 2019, researchers found a whale fall more than 10,000 feet down off California. | 3.238 m · 10,623 ft | cao | [NOAA Ocean Service, What is a whale fall?](https://oceanservice.noaa.gov/facts/whale-fall.html) [ĐÃ MỞ NGUỒN GỐC] | Nói tìm có chủ đích | Phản ứng của nhóm lặn |
| W03 | In 2026, scientists reported a deep-sea whale graveyard stretching about 750 miles. | ~1.200 km; 476 hóa thạch; 4.616–7.001 m · ~746 mi; 15,144–22,969 ft deep | cao | [A 5.3-million-year-old deep-sea whale necropolis in the Diamantina Zone 2026, Nature](https://doi.org/10.1038/s41586-026-10546-z) [ĐÃ MỞ NGUỒN GỐC] | Nói cá voi tới đó để chết | Phát hiện 2026 mạnh nhất |
| W04 | The oldest dated whale fossils there are about 5.3 million years old. | ≥5.3 triệu năm · ≥5.3 million years | cao | [A 5.3-million-year-old deep-sea whale necropolis in the Diamantina Zone 2026, Nature](https://doi.org/10.1038/s41586-026-10546-z) [ĐÃ MỞ NGUỒN GỐC] | Nói 476 xác đang phân hủy; chỉ 5 cộng đồng hiện sống | Kho lưu trữ tiến hóa |

### A. Âm thanh bí ẩn

| ID | Câu an toàn (EN) | Số liệu (metric · imperial) | Chắc chắn | Nguồn | Lỗi cần tránh | Giá trị kể chuyện |
|---|---|---|---|---|---|---|
| A01 | The Bloop, recorded in 1997, was an icequake, not a monster. | hydrophone cách nhau >3.219 km · >2,000 mi apart | cao | [NOAA Ocean Service, What is the bloop?](https://oceanservice.noaa.gov/facts/bloop.html) [ĐÃ MỞ NGUỒN GỐC] | Vẫn nói chưa giải thích | Myth kinh điển |
| A02 | Icequakes can be loud enough to register on sensors more than 3,000 miles away. | >5.000 km · >3,107 mi | cao | [NOAA PMEL, Icequakes (Bloop)](https://www.pmel.noaa.gov/acoustics/sounds/bloop.html) [ĐÃ MỞ NGUỒN GỐC] | Nói chỉ sinh vật mới kêu to vậy | Vì sao ai cũng tưởng quái vật |
| A03 | The so-called 52-hertz whale called at about 51.75 hertz. | 51.75 Hz; 5–7 giây · 51.75 Hz; 5–7 s | cao | [NOAA PMEL, 52 Hz sound](https://www.pmel.noaa.gov/acoustics/whales/sounds/sounds_52blue.html) [ĐÃ MỞ NGUỒN GỐC] | Nói tần số đó cá voi khác không nghe được | Âm thanh gốc NOAA |
| A04 | For 12 years, scientists tracked one unusual whale call across the North Pacific, always from a single source. | 12 năm; tới 11.062 km/mùa · 12 yr; up to 6,874 mi/season | cao | [WHOI Oceanus 2005, A Lone Voice Crying in the Watery Wilderness](https://www.whoi.edu/oceanus/feature/a-lone-voice-crying-in-the-watery-wilderness/) [ĐÃ MỞ NGUỒN GỐC] | Khẳng định nó cô đơn hay đã tìm ra nó | Tách dữ liệu khỏi cảm xúc |

### G. Gigantism và khác

| ID | Câu an toàn (EN) | Số liệu (metric · imperial) | Chắc chắn | Nguồn | Lỗi cần tránh | Giá trị kể chuyện |
|---|---|---|---|---|---|---|
| G01 | Across aquatic mammals, evolution seems to pull body size toward roughly 1,100 pounds. | ~500 kg · ~1,100 lb | vừa | [Gearty, McClain & Payne 2018, Energetic tradeoffs, PNAS](https://doi.org/10.1073/pnas.1712629115) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Nói xuống nước là cứ to mãi | Vì sao không to hơn? |
| G02 | Cold, oxygen-rich water may help explain polar giants, but the evidence is mixed. | 4 loài amphipod trong thí nghiệm · 4 amphipod species tested | tranh cãi | [Will giant polar amphipods be first to fare badly 2019, Phil Trans R Soc B](https://doi.org/10.1098/rstb.2019.0034) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | Một nguyên nhân cho mọi loài | Giả thuyết và phản ví dụ |
| G03 | The giant isopod can reach about 20 inches. | 50 cm · 19.7 in | cao | [McClain et al. 2015, Sizing ocean giants, PeerJ](https://doi.org/10.7717/peerj.715) [ĐÃ MỞ NGUỒN GỐC] | Nói dài cả mét | Họ hàng của pill bug |
| G04 | The Japanese spider crab has a leg span of up to about 12 feet. | 3.7 m · 12.1 ft | cao | [McClain et al. 2015, Sizing ocean giants, PeerJ](https://doi.org/10.7717/peerj.715) [ĐÃ MỞ NGUỒN GỐC] | Lẫn sải chân với thân | So với khung thành bóng rổ |
| G05 | The longest confirmed oarfish in a major review was about 26 feet. | 8 m · 26.2 ft | cao | [McClain et al. 2015, Sizing ocean giants, PeerJ](https://doi.org/10.7717/peerj.715) [ĐÃ MỞ NGUỒN GỐC] | Nói 11–17 m là đã đo | Nguồn gốc rắn biển |
| G06 | A Japanese study found hardly any link between oarfish sightings and earthquakes. | không tương quan đáng kể · n/a | cao | [Orihara et al. 2019, Is Japanese folklore a real precursor of earthquakes?, BSSA](https://doi.org/10.1785/0120190014) [ĐÃ MỞ NGUỒN GỐC: chỉ abstract] | 'Doomsday fish' báo động đất | Myth theo thời sự |

## 4. Phát hiện mới 2025–2026

| Phát hiện | Vì sao đáng làm | Giới hạn phải nói |
|---|---|---|
| Nghĩa địa cá voi Diamantina, [Nature 2026](https://doi.org/10.1038/s41586-026-10546-z) | Dải ~1.200 km, 476 hóa thạch, niên đại tới ít nhất 5,3 triệu năm (W03, W04) | Chỉ 5 cộng đồng whale fall hiện đại; không phải nơi cá voi chủ ý tới chết |
| Bạch tuộc Creta 7–19 m, [Science 2026](https://doi.org/10.1126/science.aea6285) | "Real Kraken" có hóa thạch hàm thật (Q13) | Chiều dài tính từ hàm; [có chuyên gia nghi ngờ](https://theconversation.com/were-enormous-octopuses-apex-predators-in-ancient-oceans-281518) (Q14) |
| Cá nhà táng hỗ trợ ca sinh, [Science 2026](https://doi.org/10.1126/science.ady9280) | Câu chuyện cảm xúc có dữ liệu drone (S09) | Một ca, một đơn vị xã hội |
| Codas giống nguyên âm, [Proc B 2026](https://doi.org/10.1098/rspb.2025.2994) | Nối tiếp "phonetic alphabet" 2024 (S07, S08) | Đã có [bài PNAS 2026 phản đối so sánh với ngôn ngữ người](https://doi.org/10.1073/pnas.2609992123); tôi mới đọc tiêu đề |
| Slow clicks đi xa tới ~70 km, [Ann NYAS 2026](https://doi.org/10.1111/nyas.70289) | Âm học dễ minh họa (S06) | Tầm xa là kết quả mô hình |
| Cá mập Greenland: [thị giác](https://doi.org/10.1038/s41467-025-67429-6), [tim](https://doi.org/10.1111/acel.70505), [bộ gen](https://doi.org/10.1073/pnas.2601272123), đều 2026 | Ba nghiên cứu mới cho một tập (L04, L05) | Tuổi vẫn dựa trên ước tính 2016 |
| Sửa chữa DNA ở cá voi đầu cong, [Nature 2025](https://doi.org/10.1038/s41586-025-09694-5) | Vì sao thú to sống lâu ít ung thư (L07) | Thí nghiệm tế bào và ruồi giấm, không phải liệu pháp |
| Megalodon: [24,3 m](https://doi.org/10.26879/1502) (2025), [nhà trẻ ở Iberia](https://doi.org/10.1098/rsbl.2025.0640) (2026) | Hình dáng và vòng đời đang được viết lại (M01–M05, M11) | Tác giả tự gọi ước tính 24,3 m là giả định |
| Colossal squid sống, [2025](https://theconversation.com/a-century-after-its-discovery-scientists-capture-first-confirmed-footage-of-a-colossal-squid-in-the-deep-254584) | 100 năm chờ đợi (Q05, Q06) | Con non 30 cm |
| DNA mực khổng lồ ngoài Tây Úc, [2026](https://www.sciencedaily.com/releases/2026/05/260513221807.htm) | Tìm quái vật không cần nhìn thấy (Q12) | Chỉ mở thông cáo, chưa mở bài gốc |
| Plesiosaur được cân lại, [PeerJ 2026](https://doi.org/10.7717/peerj.21146) | Số mới để sửa Liopleurodon 25 m (P07, P08) | Khối lượng từ mô hình cơ thể |
| Vây "tàng hình" của Temnodontosaurus, [Nature 2025](https://doi.org/10.1038/s41586-025-09271-w) | Mô mềm hiếm của ichthyosaur lớn (P06) | Lợi ích âm học là suy luận từ mô hình |
| Nhịp tim khi lao đớp mồi, [PNAS 2026](https://doi.org/10.1073/pnas.2613082123) | Cập nhật nghiên cứu tim 2019 (B07, B08) | Chưa đưa vào bảng khẳng định |
| Cá mập trắng cũng vắng mặt khi không có orca, [Wildlife Research 2026](https://doi.org/10.1071/wr25088) | Phản đề cho câu chuyện orca (O04) | Riêng quần đảo Neptune, Úc |

## 5. Myth-busting xếp theo tiềm năng làm video

Thứ hạng là **nhận định biên tập** dựa trên ba điểm: khán giả Mỹ đã nghe chuyện này chưa, có nguồn mạnh để phá không, và có hình ảnh để kể không. Đây không phải dự báo lượt xem.

| Hạng | Myth | Thực tế | Hook ví dụ | ID |
|---:|---|---|---|---|
| 1 | Megalodon còn sống dưới biển sâu | Hóa thạch định tuổi tốt nhất dừng ở ~3,6 triệu năm; bằng chứng còn cho thấy nó ấm hơn nước xung quanh | "Megalodon isn't hiding. Here's how we know." | M07, M08 |
| 2 | Khoa học "xác nhận" megalodon 80 ft | Ước tính trên nhiều giả định; các nghiên cứu trước cho 15–20 m | "The 80-foot megalodon comes with a catch." | M01–M06 |
| 3 | Mực khổng lồ dài 60 ft | Con dài nhất được xác minh: 12 m | "The biggest giant squid ever verified is shorter than you think." | Q01–Q03 |
| 4 | Con cá voi đâm Essex dài 85 ft | Là ước lượng bằng mắt; dài hơn mọi con trong bộ dữ liệu McClain | "Was the real Moby Dick impossibly big?" | S10–S12, S01 |
| 5 | The Bloop là quái vật | Động đất băng (icequake) | "The scariest sound in the ocean had a boring name." | A01, A02 |
| 6 | Perucetus nặng hơn cá voi xanh | Tính lại còn 60–70 t ở chiều dài 17 m | "The heaviest animal ever lost its title in seven months." (cần kiểm mốc thời gian trước khi dùng) | P01, P02 |
| 7 | Cá voi 52 Hz là con cô đơn nhất thế giới | Dữ liệu cho thấy một nguồn âm; "cô đơn" là diễn giải | "Nobody knows if the loneliest whale is lonely." | A03, A04 |
| 8 | Tim cá voi xanh to bằng ô tô | Mẫu tim đã cân: ~440 lb | "We finally weighed a blue whale's heart." | B06–B08 |
| 9 | Cá mập Greenland 512 tuổi | 392 ± 120; câu an toàn là "ít nhất 272 năm" | "How do you guess a shark's birthday?" | L01–L04 |
| 10 | Liopleurodon dài 25 m | Mẫu được dựng lại: ~5,8 m | "TV lied to you about this sea monster." | P07, P08 |
| 11 | Cá voi nuốt chửng được người | Thực quản cá voi vây ~21 m chỉ rộng ~10 cm; chưa mở nguồn cho cá nhà táng | "Could a whale actually swallow you?" | B12 |
| 12 | Oarfish báo động đất | Nghiên cứu Nhật gần như không thấy liên hệ | "The doomsday fish has a terrible track record." | G06 |
| 13 | AI đã dịch được tiếng cá nhà táng | Tìm ra cấu trúc, chưa tìm ra nghĩa | "Whales have an alphabet. We can't read it." | S07, S08 |
| 14 | Dunkleosteus dài 10 m | Ước tính mới: tối đa ~4,1 m | "This sea monster shrank by half." | P09 |

## 6. Quy trình fact-check cho kịch bản

1. **Tách câu.** Mỗi con số, chữ "first", "largest", "only", "never" là một khẳng định riêng và phải có ID.
2. **Mở nguồn gốc.** Tìm đúng đoạn chứa con số. Nếu chỉ đọc được abstract, ghi rõ. Snippet của công cụ tìm kiếm và nội dung do AI tóm tắt không tính là nguồn.
3. **Tìm nguồn thứ hai độc lập.** Hai bài báo cùng đưa một thông cáo chỉ là một nguồn. Với phát hiện mới, nguồn thứ hai nên là chuyên gia không tham gia nghiên cứu.
4. **Phân loại con số:** đo trực tiếp, ước tính từ một phần cơ thể, mô hình, hay lời kể.
5. **Tìm phản biện.** Tra tên loài kèm "reassessment", "reply", "correction" và năm gần nhất.
6. **Kiểm đơn vị.** Tấn mét hay US ton; chiều dài tổng hay chiều dài áo; dB dưới nước hay trong không khí.
7. **Kiểm hình ảnh.** Kích thước, màu, số vây, tuổi con vật phải khớp lời đọc. Cảnh dựng lại phải gắn nhãn.
8. **Đọc lại bản cuối.** Người kiểm tra không phải người viết. Lưu ngày kiểm; kiểm lại nếu video đăng sau hơn 3 tháng.

**Khi hai nguồn mâu thuẫn:** nêu khoảng, nói lý do khác nhau, không lấy trung bình.

| Loại bằng chứng | Cách nói trên video | Tránh |
|---|---|---|
| Đo trực tiếp | "The longest reliably measured..." | "Blue whales are 110 feet long." |
| Ước tính có sai số | "About 392, give or take 120 years." | "A 512-year-old shark" |
| Mô hình | "One model puts it at..." | "Scientists confirmed..." |
| Một cá thể | "In one tagged whale..." | "Blue whales always..." |
| Đang tranh luận | "Some researchers think... others disagree." | Chỉ kể phía hấp dẫn hơn |
| Chưa biết | "Nobody knows yet." | Lấp chỗ trống bằng suy đoán |

## 7. Nhà khoa học và tổ chức có tài liệu mở

Đã mở được trong phiên này. "Mở để đọc" **không** có nghĩa được dùng lại hình hay video; phải kiểm giấy phép từng tài sản.

| Tổ chức hoặc nhóm | Dùng cho |
|---|---|
| [NOAA Fisheries](https://www.fisheries.noaa.gov/species/blue-whale), [NOAA Ocean Service](https://oceanservice.noaa.gov/facts/whale-fall.html), [NOAA Ocean Exploration](https://oceanexplorer.noaa.gov/expedition-feature/19biolum-logs-jun20/), [NOAA PMEL Acoustics](https://www.pmel.noaa.gov/acoustics/sounds/bloop.html) | Hồ sơ loài, whale fall, giant squid 2019, Bloop, 52 Hz |
| [MBARI](https://www.mbari.org/animal/giant-phantom-jelly/), [Schmidt Ocean Institute](https://schmidtocean.org/new-species-discovered-during-exploration-of-abyssal-deep-sea-canyons-off-ningaloo/), [WHOI](https://www.whoi.edu/oceanus/feature/a-lone-voice-crying-in-the-watery-wilderness/) | Sinh vật biển sâu, siphonophore, cá voi 52 Hz |
| [Te Papa](https://www.tepapa.govt.nz/digital-museum/explore-digital-museum/colossal-squid/anatomy-colossal-squid/eyes-colossal-squid) | Colossal squid |
| [Europe PMC](https://europepmc.org/), PeerJ, PLOS ONE | Tìm và đọc bài bình duyệt mở |

Nhà nghiên cứu nên theo dõi: Craig McClain (kích thước), Jeremy Goldbogen (sinh lý cá voi), Ryosuke Motani và Nicholas Pyenson (khối lượng cá voi hóa thạch), Kenshu Shimada (megalodon), Dean Lomax (ichthyosaur), Dan-Eric Nilsson (mắt mực), Alison Towner (orca và cá mập trắng), Robert Pitman và John Durban (orca Nam Cực), Edith Widder và Sönke Johnsen (quay phim biển sâu).

## 8. Đối chiếu với dossier hiện có

- **Khớp nguồn:** số liệu lặn của Watwood (OG01), Diamantina (OG02), colossal squid 30 cm ở 600 m (OG03), 392 ± 120 năm (OG04), siphonophore 150 ft là ước tính (OG13).
- **Nên bổ sung:** OG04 thêm ba nghiên cứu 2026 về mắt, tim và bộ gen; OG06 thêm nghiên cứu động đất (G06).
- **Thiếu trong backlog:** megalodon, Essex, orca săn cá mập trắng, Perucetus và bò sát biển. Cả năm đều có nguồn đủ mạnh trong bảng này.
- **Chưa kiểm lại:** nghiên cứu 1.853 loài trong OG07.

## 9. Điểm chưa xác minh

- [CHƯA XÁC MINH] Bài gốc về orca giết cá voi xanh ([DOI](https://doi.org/10.1111/mms.12906)): trang chặn truy cập, chỉ xác nhận được tiêu đề. O05 dựa trên CNN.
- [NGUỒN THỨ CẤP] Lần lặn 222 phút: abstract gốc không nêu con số này; lấy từ PBS North Carolina.
- [CHƯA XÁC MINH] Bài gốc Watkins 2004 về 52 Hz: chỉ xác nhận tiêu đề; nội dung lấy từ WHOI và NOAA PMEL.
- [CHƯA XÁC MINH] Cá voi đầu cong 211 tuổi: abstract George 1999 chỉ nói bốn con trên 100 tuổi. Không dùng con số 211.
- [CHƯA XÁC MINH] Hải cẩu voi lặn 2.388 m: chưa mở được nguồn gốc, đã loại khỏi bảng.
- [NGUỒN THỨ CẤP] Siphonophore ~47 m và tổng >120 m: ước tính của đoàn khảo sát qua Newsweek.
- Trang Smithsonian Ocean, Smithsonian Magazine, NHM và Nantucket Historical Association trả lỗi 403, nên không được dùng làm nguồn.
- Không tìm cảnh quay cá nhà táng đánh nhau với mực khổng lồ. Đừng nói cảnh đó tồn tại hay không tồn tại khi chưa kiểm tra.
- McClain 2015 cảnh báo một phần dữ liệu săn cá voi trước 1972 bị khai sai, nên phân bố kích thước cá voi lớn cần dùng thận trọng.
