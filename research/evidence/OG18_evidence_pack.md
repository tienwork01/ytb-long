# OG18 – Hồ sơ bằng chứng: con cá nhà táng đâm chìm tàu Essex

Lập ngày 2026-12-25. Dùng cùng [outline](../outlines/OG18_moby_dick.md). Mỗi câu có dữ kiện trong kịch bản phải mang một mã `C#`. Tất cả nguồn truy cập ngày 2026-12-25; không tải file nào về máy, chỉ đọc trên mạng.

## 1. Kết luận

**Đủ để viết outline, chưa đủ để chốt mọi con số trong kịch bản.** Bốn điều buộc phải giữ:

1. 85 ft là **ước lượng bằng mắt** của một người, Owen Chase. Không có số đo, không có nhân chứng thứ hai nói về cỡ (Nickerson không nêu cỡ trong phần đã đọc).
2. Chiều dài tàu chỉ nói **"a little over 87 feet"**, dẫn mục đăng ký ngày 7/5/1804 (tr. 67 bản in 1937). Bản OCR tôi đọc ghi 87 ft cộng số inch bị hỏng; Codex đọc một bản chép khác ra 87 ft 7 in. Số inch **chưa tự kiểm chứng**.
3. Xương hàm London chỉ được nói là **"purported"** / "said to have come from". Không tìm thấy hồ sơ bảo tàng. Guinness không nêu nguồn; McClain dẫn Carwardine 1995 và gọi chiều dài thân là "purported".
4. 79 ft là con dài nhất **trong một bộ dữ liệu** (McClain 2015), không phải "con dài nhất từng có". Chính bộ dữ liệu săn cá voi có số bị khai sai.

## 2. Sổ nguồn

| Mã | Nguồn | Loại | Mức đã đọc |
|---|---|---|---|
| S1 | Owen Chase 1821, *Narrative of the Most Extraordinary and Distressing Shipwreck of the Whale-Ship Essex*, [Project Gutenberg 61931, bản chữ](https://www.gutenberg.org/cache/epub/61931/pg61931.txt); đối chiếu [whalesite.org](https://whalesite.org/anthology/1821%20-%20Owen%20Chase%20-%20Essex%20Narrative.htm) | Hồi ký nhân chứng, nguồn gốc | Đã đọc và trích nguyên văn từ bản chữ Gutenberg |
| S2 | *Ship Registers of the District of Newburyport, Massachusetts, 1789–1870*, Essex Institute, Salem, 1937, chép từ sổ hải quan Newburyport. [Bản OCR trên archive.org](https://archive.org/stream/shipregistersofd00unse_0/shipregistersofd00unse_0_djvu.txt) | Bản in lại sổ đăng ký tàu, gần nguồn gốc | Đã đọc bản OCR; **chưa xem ảnh trang** |
| S3 | [Wikipedia, Essex (whaleship)](https://en.wikipedia.org/wiki/Essex_(whaleship)) | Bách khoa mở | Đã đọc; dẫn Heffernan 1990 tr. 9–10, **chưa mở được Heffernan** |
| S4 | McClain và cộng sự 2015, *Sizing ocean giants*, PeerJ 3:e715, [DOI](https://doi.org/10.7717/peerj.715), toàn văn qua [Europe PMC PMC4304853](https://europepmc.org/article/PMC/PMC4304853) | Bài bình duyệt | Đã đọc các đoạn liên quan trong toàn văn |
| S5 | [NOAA Fisheries, Sperm Whale](https://www.fisheries.noaa.gov/species/sperm-whale) | Cơ quan chính phủ | Đã đọc (qua agent, chưa tự đối chiếu từng chữ) |
| S6 | [Guinness World Records, Largest jaw (mammal)](https://www.guinnessworldrecords.com/world-records/70469-largest-jaw-mammal) | Kỷ lục, nguồn thứ cấp | Đã đọc nguyên văn |
| S7 | Panagiotopoulou và cộng sự 2016, PeerJ 4:e1895, [DOI](https://doi.org/10.7717/peerj.1895), toàn văn qua Europe PMC PMC4824896 | Bài bình duyệt, mô hình phần tử hữu hạn | Đã đọc toàn văn bằng `paper-lookup` (`jats_to_text.py`) |
| S8 | Clapham & Ivashchenko 2018, *Whaling catch data are not reliable for analyses of body size shifts*, Nat Ecol Evol, [DOI](https://doi.org/10.1038/s41559-018-0534-2) | Bình luận bình duyệt | **Chỉ đọc được tiêu đề và thông tin bài**, nội dung sau tường phí |
| S9 | Ivashchenko & Clapham **2015** (thứ tự tác giả theo OpenAlex), *What's the catch? Validity of whaling data for Japanese catches of sperm whales in the North Pacific*, Royal Society Open Science, [DOI](https://doi.org/10.1098/rsos.150177) | Bài bình duyệt, truy cập mở | Đã đọc tóm tắt qua OpenAlex (`paper-lookup`). Trước đó ghi nhầm là năm 2016 |
| S11 | Burslem và cộng sự 2026, *Headbutting Behavior Between Sperm Whales Documented Using Unoccupied Aerial Vehicles*, Marine Mammal Science, [DOI](https://doi.org/10.1111/mms.70153) | Bài bình duyệt, bài đóng | **Tôi chỉ có tên bài.** OpenAlex: `oa_status: closed`, không có tóm tắt, không có bản trong kho mở; trang OSF chỉ có tên kho dữ liệu. Codex báo có bản thảo đã duyệt (CC BY) ở kho của Đại học St Andrews, trang 2 ghi cảnh húc đầu ở cá nhà táng **non** bằng drone. Tôi không mở được kho đó (bị Cloudflare chặn), nên chưa tự đọc |
| S14 | [Wikipedia, Natural History Museum, London](https://en.wikipedia.org/wiki/Natural_History_Museum,_London) | Bách khoa mở, nguồn thứ cấp | Đã đọc: "officially known as British Museum (Natural History) until 1992" |
| S13 | *Littell's Living Age*, Vol. 31, No. 393, 29/11/1851, "A Ship Sunk by a Whale", in lại từ Panama Herald, [bản chép whalesite.org](https://whalesite.org/anthology/1851_Littells_Ann_Alexander.htm) | Báo cùng thời | Đã mở. Con cá voi "which they had struck was harpooned by the larboard boat", nghiền thuyền rồi đâm thủng tàu |
| S12 | Nguồn Codex dẫn mà tôi chưa tự mở (đều là PDF): bản chép sổ đăng ký trên ldsgenealogy.com (Codex đọc ra 87 ft 7 in); báo năm 1851 về Ann Alexander trong kho Maryland State Archives | Bản chép, báo cũ | **Chưa tự mở**, mở PDF phải hỏi người dùng |
| S15 | [Wikipedia, Rod (unit)](https://en.wikipedia.org/wiki/Rod_(unit)) | Bách khoa mở, nguồn thứ cấp | Đã đọc: "the rod formally is defined as exactly 16.5 feet (international feet)" |
| S10 | Thomas Nickerson, viết 1876, in 1984 *The Loss of the Ship Essex*, [bản OCR archive.org](https://archive.org/stream/wh639.28n53l1984/Wh%20639.28%20N53L%201984_djvu.txt) | Hồi ký nhân chứng thứ hai | Agent đọc khoảng 200.000/240.000 ký tự, không thấy cỡ cá voi |

## 3. Trích nguyên văn

### S1, Chase 1821 (bản chữ Gutenberg)

- Ngày và vị trí: "On the 20th of November, (cruising in latitude 0° 40′ S. longitude 119° 0′ W.) a shoal of whales was discovered off the lee-bow."
- Cỡ và khoảng cách: "I observed a very large spermaceti whale, as well as I could judge, about eighty-five feet in length; he broke water about twenty rods off our weather-bow, and was lying quietly, with his head in a direction for the ship."
- Lần nổi thứ hai, cú đâm đầu: "In less than two or three seconds he came up again, about the length of the ship off, and made directly for us, at the rate of about three knots. The ship was then going with about the same velocity." … "struck the ship with his head, just forward of the fore-chains".
- Nằm cạnh tàu: "came up alongside of her to leeward, and lay on the top of the water, (apparently stunned with the violence of the blow,) for the space of a minute".
- Cú thứ hai: "I should judge the speed of the ship to have been at this time about three knots, and that of the whale about six. He struck her to windward, directly under the cathead, and completely stove in her bows."
- Giữa hai cú: không có số phút. Bơm chạy "not been in operation more than one minute" thì mũi tàu chìm dần; con vật quẫy ở "about one hundred rods to leeward", "remained a short time", rồi quay lại: "saw him about one hundred rods directly ahead of us, coming down apparently with twice his ordinary speed".
- Ý kiến của Chase: "impressions in my mind of decided, calculating mischief, on the part of the whale".
- Người trên tàu: Chương I "she had a crew of twenty-one men"; lúc tàu chìm "The crew of the ship were saved, consisting of twenty human souls."
- Danh sách sống sót trong sách: "The names of all the survivers, are as follows:—Captain George Pollard, junr., Charles Ramsdale, Owen Chase, Benjamin Lawrence, and Thomas Nicholson, all of Nantucket." Đây là năm người trên thuyền; sách nói thêm ba người ở lại đảo Ducie. **Sách không có câu "eight survivors".**

### S2, sổ đăng ký Newburyport (bản OCR, nguyên văn kể cả lỗi)

> "Essex, ship, 288 tons; built Amesbury, 1799; length, 87 ft. Y in.; breadth, 25 ft.; depth, 12 ft. 6 in. Reg. May 7, 1804. David Harris, Sylvanus Macy, of Nantucket, owners; David Harris, master."

- Là tàu Essex của Nantucket: đóng ở Amesbury 1799, chủ ở Nantucket. Trong sách chỉ có một mục Essex đóng ở Amesbury năm 1799.
- "Y" là lỗi OCR ở chỗ số inch; "288 tons" nhiều khả năng là 238 đọc sai (Wikipedia ghi 238 72/95). **Chỉ dùng phần "87 ft."**
- Muốn chốt số inch phải xem ảnh trang của bản 1937. Việc này cần tải ảnh trang, **chưa làm, phải hỏi người dùng.**

### S3, Wikipedia

- Hộp thông tin: "87 ft 7 in (26.7 m)", rộng "24 ft 0 in"; phần chữ: "At only 88 feet (27 m) in length". Đều dẫn Heffernan 1990, tr. 9–10. Bề rộng 24 ft khác sổ đăng ký (25 ft), nên không dựa vào Wikipedia.
- Britannica: agent không mở được (bị chặn). **Chưa kiểm chứng** việc Britannica ghi 87 ft.

### S4, McClain 2015

- "In our data set the longest measured length is 24 m, given for a male caught in the South Pacific in 1933."
- "However, the jaw of the specimen in the Natural History Museum in London is purported to belong to a 25.6 m long individual (Carwardine, 1995)."
- "the maximum reported length for the sperm whale is 24 m but 95% of individuals measured are below 15 m and 75% are below 14.3 m."
- Bảng 3 ("Metrics on intraspecific size distributions"), hàng "Pyseter macrocephalus" (lỗi chính tả của bài), "Total length (m)": 75% = 14.33, 90% = 15.50, 95% = 15.85, Max = 24.00. Phần chữ nói "below 15 m", lệch với bảng; dùng số của bảng: 15,85 m = 52,0 ft. Đây là mọi cá thể đã đo, không riêng con đực.
- Khai sai: "…the Soviet Union reported only slightly more than half the numbers of their actual catches to the IWC (Ivashchenko, Clapham & Brownell, 2011). Some of the larger whales that were caught were reported to be shorter in order to create a more convincing distribution between the largest whales and the smallest whales, which were reported as longer than they were in order to meet length minimums (Ivashchenko, Clapham & Brownell, 2011)." Đoạn này nằm trong mục "Largest Odontocete: Sperm Whale, Physeter macrocephalus", tức là nói về số liệu cá nhà táng.

### S5, NOAA

- Đực trưởng thành "52 feet", "45 tons"; cái "40 feet", "15 tons". Phần khác của trang ghi con cái trưởng thành "up to 35 feet", tự lệch với 40 ft. Tập này chỉ dùng số của con đực.

### S6, Guinness

> "The largest jaw ever recorded on a mammal belongs to the sperm whale or cachalot (Physeter macrocephalus), measuring 5 m (16 ft 5 in) long and exhibited in the British Museum, London, UK. The massive lower jaw belonged to a male whale nearly 25.6 m (84 ft) in length."

- Guinness ghi British Museum, McClain ghi Natural History Museum. Đây không phải mâu thuẫn đáng kể: Natural History Museum trước kia tên là British Museum (Natural History). Guinness không ghi nguồn; McClain dẫn Carwardine 1995. Agent không truy được danh mục của Natural History Museum (API trả 403). **Hiện vật chưa kiểm chứng.**

### S7, Panagiotopoulou 2016

- "The ramming hypothesis was originally proposed by whalers following the sinking of at least 2 whaling ships, the Essex in 1821 and the Ann Alexander in 1851." Bài ghi Essex năm 1821, sai so với Chase (1820); chỉ dùng bài này cho Ann Alexander và cơ học.
- "ramming episodes have not been observed by scientists who study the behavior of sperm whales". Nhưng cùng bài có: "As far as we know, the scientific literature does not include observations of sperm whale ramming behavior, yet there is one documented observation of male-male ramming that we report here … On January 30, 1997, a wildlife pilot, while flying over the Gulf of California, watched two mature males swim directly toward each other … and collide foreh[eads]".
- "Our findings suggest that the connective tissue partitions of the junk may reduce impact stresses and thus potentially function as a protective mechanism during ramming."

## 4. Sổ khẳng định

| Mã | Cách nói được phép (tiếng Anh) | Bằng chứng | Trạng thái |
|---|---|---|---|
| C1 | "November 20th, 1820, just south of the equator in the Pacific." | S1 | Đạt |
| C2 | "Owen Chase judged it at about eighty-five feet." | S1, nguyên văn "as well as I could judge" | Đạt, luôn kèm "judged" / "estimated" |
| C3 | "He first saw it about twenty rods away, roughly three hundred and thirty feet." | S1; S15: rod "formally is defined as exactly 16.5 feet" | Đạt; S15 là nguồn thứ cấp, trang NIST không đọc được qua curl |
| C4 | "Seconds later it surfaced about a ship's length away, and came straight at them." | S1 | Đạt. Chase dùng "a ship's length" để tả khoảng cách lúc con vật nổi lên, không phải để đo nó |
| C5 | "After the first hit, it lay beside the ship for about a minute." | S1 | Đạt |
| C6 | "The ship was doing about three knots. Chase put the whale at about six." | S1, cú thứ hai | Đạt. Cú đầu: cả hai khoảng 3 knot |
| C7 | "Chase was convinced it was deliberate." | S1 | Đạt, trình bày là ý kiến của Chase |
| C7b | "Then it came back from about a third of a mile away." | S1: "about one hundred rods directly ahead"; 100 × 16,5 = 1.650 ft ≈ 0,31 dặm | Đạt; không nói số phút giữa hai cú |
| C8 | "The Essex was a little over eighty-seven feet long." | S2, mục đăng ký 1804: "87 ft." cộng số inch; S12 (Codex) đọc 87 ft 7 in cho cả mục 1799 và 1804 | Đạt cho "a little over 87". **87 ft 7 in chưa tự kiểm chứng**, không đọc thành lời |
| C9 | "All twenty men ended up in the three whaleboats." | S1: "The captain and the second mate, in the other two boats, kept up the pursuit"; "the other boats were discovered rowing up to us"; "twenty human souls", "three open light boats" | Đạt. Lúc rời cảng: 21. "two of which we then had with the ship" là hai thuyền ở cạnh tàu, không phải hai thuyền đi săn |
| C10 | "Eight men survived." | Không có trong S1 | **Chưa kiểm chứng**, không dùng cho đến khi mở nguồn |
| C11 | "NOAA lists males at about fifty-two feet." | S5: "Length 40 feet (females) to 52 feet (males)" | Đạt. Trang không có chữ "fully grown". Tách khỏi C13 |
| C12 | "In one big set of whaling records, the longest was about seventy-nine feet, a male caught in 1933." | S4: 24 m, 1933, South Pacific | Đạt; 24 m = 78,7 ft, nói "about seventy-nine" |
| C13 | "In the study's own table, about ninety-five out of every hundred measured whales were under about fifty-two feet. The text of the same paper gives an even lower cutoff." Cách nói cũ: "In that catch data, the ninety-fifth percentile is about fifty-two feet." Lời đọc dễ hiểu: "ninety-five out of a hundred measured whales were under about fifty-two feet." | S4 bảng 3 và phần chữ | Đạt. Nói "about 95 percent of the sperm whales measured were under fifty-two feet"; không nói "males" vì bảng tính mọi cá thể |
| C14 | "Guinness World Records lists a sixteen-and-a-half-foot jaw in London, from a male of nearly eighty-four feet. A 2015 study calls that body length 'purported'." | S6 (không nêu nguồn), S4 (dẫn Carwardine 1995) | **Hiện vật chưa kiểm chứng.** Lệch tên bảo tàng không phải manh mối: Natural History Museum trước kia tên là British Museum (Natural History) |
| C15 | "Soviet and Japanese whaling records both contain falsified sperm whale lengths." Liên Xô: một số con lớn ghi ngắn đi, con nhỏ ghi dài ra; Nhật: chiều dài con cái ở Bắc Thái Bình Dương không đáng tin theo thống kê | S4 dẫn Ivashchenko 2011 (Liên Xô); S9 tóm tắt bài gốc (Nhật, cá cái) | Đạt. Không nói sổ "giấu" con khổng lồ |
| C16 | "A model of the forehead suggests its tissue may soften the blow on the skull." | S7 | Đạt, giữ "may" |
| C17 | "In 1997, a pilot watched two adult males charge each other and collide head-on." | S7, toàn văn | Đạt. S11 chỉ được nêu tên, chưa đọc nội dung. Câu cũ "chưa ai quan sát cảnh đâm" **sai, đã bỏ** (Codex bắt) |
| C18 | "In 1851, another whaleship, the Ann Alexander, was sunk by a sperm whale that had already been harpooned." | S7; S13 | Đạt |
| C19 | Phép tính góc nhìn: con 52 ft ở 202 ft trông dài bằng con 85 ft ở 330 ft | 330 × 52/85 = 201,9 | Minh họa, phải nói là phép tính giả định |
| C20 | "If it had the same shape and density, an eighty-five-foot whale would weigh about four point four times as much as a fifty-two-footer." | (85/52)³ = 4,37 | Phép tính giả định, phải nói điều kiện |
| C21 | "Owen Chase, first mate of the whaleship Essex … He published his account in 1821." | S1 trang tên sách: "first mate of said vessel"; "1821" | Đạt |
| C22 | "Chase survived." | S1, danh sách người sống sót có "Owen Chase" | Đạt |
| C23 | "After the first hit the ship began to settle, and Chase gave her up as lost. The wreck stayed afloat two more days; they saved bread and water from it." | S1: "the ship had settled down a considerable distance in the water, and I gave her up as lost" (giữa hai cú); "November 22d … the deck of the wreck began to give way"; "six hundred pounds of hard bread … about sixty-five gallons" | Đạt |
| C24 | "As the ship filled and began going over on her side, they shoved a boat off and jumped in. Moments later, she fell over." | S1: "the ship had filled with water, and was going down on her beam-ends: we shoved our boat … all hands jumping in her at the same time, and launched off clear of the ship. We were scarcely two boat's lengths distant from her, when she fell over to windward, and settled down in the water." | Đạt |
| C25 | "Until 1992, London's Natural History Museum was officially called the British Museum (Natural History)." | S14 (thứ cấp) | Đạt |
| C26 | "In 2015, a team of researchers asked how big the ocean's giants really get, and gathered size data on twenty-five of them." | S4 tóm tắt: "What are the greatest sizes that the largest marine megafauna obtain?"; "we review and analyze body size for 25 ocean giants" | Đạt |
| C27 | "This is the attack that helped inspire Moby-Dick." | S7 tóm tắt: "Moby Dick was inspired by historical instances in which large sperm whales … sank 19th century whaling ships"; S7 giới thiệu nêu Essex | Suy ra từ S7, ghi `{I}` trong kịch bản |
| C28 | "Scientists have suggested several jobs for the forehead; in 2016, researchers called ramming the most controversial of them." | S7 tóm tắt: "previous studies have also attributed the complex structural configuration of the spermaceti organ and junk to acoustic sexual selection, acoustic prey debilitation, buoyancy control, and aggressive ramming. Of these additional suggested functions, ramming remains the most controversial" | Đạt |
| C29 | "His own boat had been holed that morning." | S1: "the boat which had been stove was immediately hoisted in, and after examining the hole" | Đạt |
| C30 | "In his words, the whale 'gave us at first no alarm.'" | S1, nguyên văn | Đạt |
| C31 | "Chase thought it was stunned." | S1: "(apparently stunned with the violence of the blow,)" | Đạt |
| C32 | "It hit the ship with its head." | S1: "struck the ship with his head, just forward of the fore-chains" | Đạt |
| C34 | Trên hình: "MOBY-DICK, 1851" | R7, tờ 9 bản in Mỹ (Wikisource đã kiểm): "MOBY-DICK; OR, THE WHALE. BY HERMAN MELVILLE … NEW YORK: HARPER & BROTHERS … 1851." Commons ghi public domain | Đạt |
| C35 | Trên hình: "SPERM WHALING, C. 1852" | Trang Commons của tranh Currier, Bảo tàng Brooklyn (R3), theo agent tra cứu; ghi "c." vì chưa tự xem ngày trên trang bảo tàng | Ghi "c. 1852" |
| C36 | Trên hình: "85 VS 79: ABOUT +6 FT" | Suy ra: 85 − 78,7 = 6,3 (C2, C12) | Suy ra, ghi "about" |
| C37 | Trên hình: "ASSUMED SCALE: 6 FT PERSON" | Thước giả định của hình, không phải dữ kiện | Ghi rõ là giả định |
| C38 | "an eighty-five-foot whale would weigh about a quarter more than a seventy-nine-footer, and about four point four times as much as a fifty-two-footer" (bản 2) | Suy ra: (85/78,7)³ = 1,26 và (85/52)³ = 4,37, cùng hình dạng và mật độ (C2, C12, C11) | Phép tính giả định, lời đọc nêu điều kiện |
| C39 | "Nobody measured it. Eighty-five feet is one man's estimate from the deck, and nothing we found can confirm it or rule it out." (bản 2) | S1: Chase ghi "as well as I could judge", không nêu cách đo (C2); tổng kết C12, C14 | Kết luận từ nguồn đã nêu, không có dữ kiện mới |
| C33 | "For sperm whales, the size data came from whaling records kept by the International Whaling Commission." | S4, phần phương pháp: "Size data obtained for P. macrocephalus came from the International Whaling Commission's (IWC) whaling records (data held by IWC). Extending as far back as the 1880s" | Đạt |

**Không được nói:** "Moby Dick was real"; "scientists confirmed it was 85 feet"; "the biggest sperm whale ever"; "87 feet 7 inches"; "eight survivors" (đến khi có nguồn); "the whale wanted revenge" như sự thật; "the records were faked" cho riêng con 1933.

## 5. Còn mở

1. Ảnh trang sổ đăng ký 1937 để đọc số inch: cần tải ảnh, phải hỏi người dùng.
2. Heffernan 1990 tr. 9–10 (nguồn của Wikipedia): sách in, chưa có bản đọc miễn phí.
3. Danh mục Natural History Museum / British Museum cho xương hàm 5 m.
4. Nguồn cho tám người sống sót (danh sách Chase năm người cộng ba người ở đảo Ducie là tám, nhưng phép cộng này là của mình; cần nguồn ghi rõ).
6. Phần cuối hồi ký Nickerson (khoảng 40.000 ký tự chưa đọc).
