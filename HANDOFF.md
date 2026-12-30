# Bàn giao: Ocean Giants

Đọc file này trước khi làm bất cứ việc gì. Cập nhật lần cuối: 25/12/2026, 22:05.

Kênh YouTube video dài cho khán giả Mỹ, định vị "How do we know?" (làm sao biết sinh vật biển lớn cỡ nào). Đã dựng: **OG16, "How Big Was Megalodon, Really?"** (62 cảnh) và **OG22, "Could Anything Get Bigger Than a Blue Whale?"** (67 cảnh, 13:14), 1080p30.

**Tập 1 đã chốt: người dùng duyệt bản 4 ngày 24/12/2026. Không sửa phim nữa nếu người dùng không yêu cầu. Chưa đăng.** **Tập 2 (OG22): đã dựng xong bản 6 ngày 25/12/2026, chờ người dùng xem. Chưa đăng.** Dữ liệu cảnh ở `studio/episodes/og22.json` (67 cảnh), tranh và clip khai trong `studio/sources/og22.json`.

## 1. Bắt đầu từ đâu

1. Đọc mục 2 (luật) và mục 3 (trạng thái).
2. Xem trạng thái thật, đừng tin bảng trong file này nếu nó đã cũ:

   ```bash
   cd studio
   uv run python pipeline/ready_scenes.py --episode og16
   ```

   `passed` nghĩa là video khớp với JSON, giọng đọc, tư liệu và mã `src/` hiện tại, và đúng file đó đã qua bộ kiểm. `not verified` là dựng rồi nhưng chưa kiểm. Dòng khác nói lý do phải dựng lại. Lệnh này **không** biết khi mã trong `blender/` thay đổi: sửa mã 3D thì phải tự vẽ lại cảnh 3D đó.
3. Đọc `studio/CONTRACT.md` (định dạng JSON và luật hình ảnh) và skill `.claude/skills/verify-ocean-studio/SKILL.md`.
4. Làm tiếp theo mục 4.

## 2. Luật phải giữ

- Báo cáo cho người dùng bằng tiếng Việt có dấu. Mọi chữ và lời trong video là tiếng Anh Mỹ.
- Không bịa dữ liệu. Mỗi con số trong video phải có trong `facts` của JSON, kèm nguồn.
- Hình phải phân biệt rõ: hóa thạch có thật, phần suy đoán, sinh vật đang sống. Cảnh 3D luôn có nhãn RECONSTRUCTION hoặc ILLUSTRATION.
- Chưa được làm nếu người dùng chưa đồng ý: xuất bản, dùng dịch vụ mất phí, tải thêm file, cài thêm gói. Đã được phép cài: Remotion, Kokoro, Tesseract, chỉ trong dự án.
- Được tải video YouTube để nghiên cứu đối thủ (người dùng cho phép ngày 29/12/2026). Chỉ học nhịp và cấu trúc, không dùng lại hình hay lời của video gốc, không dùng cookie của trình duyệt.
- Không gửi tên, email hay thông tin dự án ra dịch vụ ngoài. **Ngoại lệ người dùng đồng ý ngày 29/12/2026:** được đưa lời đọc của các tập lên Google Colab (tài khoản Colab của người dùng, qua Chrome của người dùng) để tạo giọng và căn mốc thời gian. Không đưa tư liệu, kịch bản đầy đủ hay thông tin khác.
- Bên dựng hình không sửa `studio/verify/`. Bên viết bộ kiểm chỉ đọc `CONTRACT.md`, không đọc mã dựng hình.
- Kiểm trượt thì xem khung hình để biết cảnh sai hay thước đo sai, rồi sửa đúng chỗ. Không nới sai số cho qua.

## 3. Trạng thái

| Phần | Tình trạng |
|---|---|
| Phim tập 1 (OG16) | **Xong bản 4**, chưa xuất bản: `studio/out/og16/ban-4.mp4` (giống `full.mp4`) và `ban-4.srt`. Bản cũ để so: `ban-3.mp4`, `ban-2.mp4`, `ban-1.mp4` |
| Số đo bản 3 | 14:54, 26.816 khung, 1080p30, −14,8 LUFS, đỉnh −2,4 dBTP |
| Kiểm chứng | 62/62 cảnh đạt; thử bộ kiểm 15/15 lỗi cài sẵn bị bắt; 76 bài thử của bộ kiểm đạt |
| Điểm hình ảnh | Chấm mù 24/12, người chấm mới: bản 3 được 6,4, bản 2 được 5,6 (lượt trước: bản 2 6,1, bản 1 5,0). Điểm giữa các lượt không so trực tiếp được. Đối thủ ở lượt khác: 6,5 và 8,3 |
| Ảnh AI | 3 ảnh ChatGPT, gốc ở `studio/sources/ai/`, xuất bằng `pipeline/ai_stills.py`, dùng ở 0-05, 4-04, 8-01, 8-05, nhãn AI ILLUSTRATION. Chạy lại script này làm cả 4 cảnh thành cũ |
| Review Codex bản 2 | FIX FIRST. Đã sửa khoảng trống ở 13:02, 13:32. Răng và chữ 11:32 đã xem lại: không phải lỗi. Còn lại: hình lặp, cột sống liền dễ gây hiểu là đủ xương, nhãn nhỏ trên điện thoại. Chưa review lại sau lần sửa cuối |
| Thumbnail | Đã duyệt: `studio/out/thumbnails/og16/g-80ft-from-this.jpg`, `studio/out/thumbnails/og22/d4-105ft-art.jpg` |
| Phim tập 2 (OG22) | **Xong bản 6**, chưa đăng, người dùng chưa xem: `studio/out/og22/ban-6.mp4` (giống `full.mp4`) và `ban-6.srt`. 13:14, 23.807 khung, 67/67 cảnh đạt, đỉnh −2,99 dBFS. Đã sửa mã chung `src/kit/Shots.tsx`, `src/scenes/BarsScene.tsx`, `src/episode.ts` |
| Điểm tập 2 | Bản 5: 7,0 (Claude), 6,5 (Codex). Bản 6, cùng đề bài: 7,0 và 7,0. Lỗi còn lại: `research/evidence/studio/og22_blind_score.md` |
| Máy Windows | Đã cài và chạy thử ngày 25/12/2026: 0-02 của OG22 trượt kiểm độ dày viền vì khung JPEG, đã sửa bằng khung PNG và nay đạt, xem mục 4 việc 5 |
| KEY mới (nghiên cứu riêng) | **Người dùng chốt ngày 28/12/2026:** hàng không và cỗ máy thời Chiến tranh Lạnh, có 30 tập (báo cáo 12). Phương án 2 đã kiểm và không mạnh hơn (báo cáo 13). Vòng dò ngách thứ ba cũng không thấy ngách nào hơn rõ (báo cáo 14). Đã tải 5 file (khoảng 34 MB), làm 3 khung mẫu và chấm mù: Codex 7,5/10, Claude mới 6/10 (`research/evidence/hang_khong/khung_mau_cham_mu.md`). Chưa có tên kênh, chưa có kịch bản |
| Bộ kiểm | Mã `src/` đã đổi khi làm tập 2, nên `ready_scenes.py --episode og16` báo cảnh cũ; phim OG16 đã chốt không bị ảnh hưởng, đừng dựng lại. `red_test.py` bắt 8/8 lỗi cài sẵn; bài thử của bộ kiểm: 104 bài, 2 bài cũ trượt (`test_round16`, cảnh 8-01 và 6-05) |

**Yếu nhất:** đĩa đốt sống lặp ở 6:32 đến 7:37, biểu đồ giữ lâu ở 3:12 đến 3:47, cá trong suốt lặp nhiều; nhãn AI nên to hơn và có nền tối.

**So công cụ AI với máy này (24/12, cùng một yêu cầu: megalodon 54 ft cạnh thợ lặn 6 ft, đúng ra gấp 9 lần):**

| | Giống thật | Tỉ lệ cá so với người | Video |
|---|---|---|---|
| Máy này | Kém | 9,0, đo được | Có |
| ChatGPT Plus | Rất tốt | 8,8 | Menu không có mục tạo video |
| Gemini miễn phí | Rất tốt | 3,4, sai | Khóa, đòi nâng cấp 132.000 ₫/tháng |

Mỗi công cụ chỉ thử một ảnh. Ảnh ChatGPT đã tải và dùng trong bản 3.

## 4. Việc tiếp theo

0. **Tập 2: bản 6 đã sửa hết lỗi "phải sửa", chờ người dùng xem, nghe và chốt (25/12/2026).** Danh sách còn lại ở `research/evidence/studio/og22_blind_score.md`; muốn lên điểm rõ phải làm thêm hình hoặc clip mới. Trang tạp chí Panama Canal Review 1962 (govinfo.gov) phải xin phép tải trước.
1. **Bản 4 của tập 1 đã được người dùng chốt ngày 24/12/2026.** 62/62 cảnh đạt. Đã ghép 8 clip Gemini, 6 tranh ChatGPT mới và hai cảnh 3D vẽ lại (`xray-swim`, `body-fades`). Chấm mù: 6,6 so với 5,6 của bản 3 (Claude), 7,3 so với 7,0 (Codex); chi tiết và điểm còn yếu ở `research/evidence/studio/og16_blind_score_cut4.md`. Kịch bản cảnh trước khi ghép: `studio/build/backup/og16-truoc-ghep-ban4-20261224.json`.
   Thay đổi của bản 4: bỏ nhãn AI và dòng ghi ChatGPT theo yêu cầu người dùng, chỉ còn chữ ILLUSTRATION; 3 tranh vẽ ở 4-01, 4-02, 4-03; cảnh quay cá thật và chữ trục to hơn ở 2-02 đến 2-04; thợ lặn 6 ft ở 0-02, 0-03. Khi đăng vẫn phải khai báo nội dung AI ở phần cài đặt của YouTube.
   **Cảnh Gemini:** người dùng chấp nhận giữ dấu Gemini, không xóa, cắt hay che. 8 clip đã nằm trong bản 4 ở các vị trí sau; clip gốc ở `studio/sources/ai-video/`, clip hỏng ở `unused/`.
   - 0-05 cảnh đầu: emerge, từ giây 5,5. 8-01 cảnh đầu: front, từ giây 3.
   - 1-04 tại "team": flank, chỉ dùng 6 giây đầu, sau đó vây bị vỡ hình.
   - 4-04 tại "eighty-foot": below, từ giây 1. 5-07 tại "harder": pass, từ giây 2.
   - 6-08 từ đầu đến "so": away, chỉ dùng 7 giây đầu, sau đó hiện con cá thứ hai. 7-05 tại "but": haze.
   - 8-05: diver, dời chữ sang trái khoảng x 640 vì chữ hiện nằm đúng chỗ dấu Gemini (khoảng 1740, 900).
   **Hai cảnh 3D kiểu mới đã vẽ đủ:** `xray-swim` 780 khung, `body-fades` 570 khung, dùng ở 0-05, 1-01, 3-02, 3-07, 6-03. Bản 3D cũ: `studio/build/backup/shots3d-truoc-natural-20261224/`.
   **6 tranh ChatGPT mới đã ghép:** 1-06 clay-tooth, 2-05 scan-lab, 4-04 old-photos, 5-02 fossil-tray, 6-06 shark-shadow, 8-07 dusk-cliff.
   Clip cá mập trắng có sẵn mà chưa dùng: white-below, white-rise, white-dive, white-jaws, white-boat, white-bait.
2. Chờ quyết định: tải khoảng 14 file tư liệu thật (khoảng 155 MB), giọng đọc, tên kênh.
   **KEY hàng không:** đã có khung mẫu và điểm chấm mù. Việc tiếp theo:
   - Luật phong cách đã viết ngày 28/12: `docs/LUAT_PHONG_CACH_HANG_KHONG.md` (5 loại cảnh, cỡ chữ, màu, nguồn phim, nhãn nguồn, số, kiểm trước và sau khi dựng). Chưa áp vào tập nào; chưa kiểm quyền dùng font Bahnschrift, Consolas.
   - Skill cho kênh: `research/reports/15_skill_cho_kenh_hang_khong.md`. 9 skill dùng lại được; `ocean-shot-look` và `verify-ocean-studio` phải viết bản hàng không; studio thiếu 4 loại cảnh (bản vẽ chuyển động, trang tài liệu, thẻ thông số, bản đồ); `remotion-best-practices` ghi ở mục 7 nhưng máy này chưa cài; chưa có công cụ tra NTRS. Skill phân tích ngược video đối thủ (mục 5): nên thử `dissect` và `reverse-engineer-video` trên file người dùng tự đưa vào; chưa cài, cần xin phép (khoảng 600 MB gói Python). Mục 6: 13 nhu cầu, phần lớn không có skill sẵn; danh sách tự viết và danh sách cần xin phép ở mục 7.
   - Giọng đọc: `research/reports/16_giong_doc.md`. Kokoro hạng khoảng 76/116 (Elo 1062) trên Artificial Analysis. Đề xuất nghe mù 4 nhánh: Kokoro hiện tại, Phonon 31M (Apache 2.0, chạy CPU, Elo 1107), Ming-3.0-tts 0.5B (MIT, chỉnh cảm xúc bằng lời, CPU chưa kiểm), ElevenLabs v4 (Elo 1344, khoảng 22 USD/tháng). Người dùng bỏ mọi lựa chọn mất phí và yêu cầu chạy được trên máy (mục 6 báo cáo 16): Phonon gần như chắc chạy được (65 MB và chương trình `ptts` cho Windows 8 MB); Ming chưa chắc vì tác giả chỉ thử trên GPU. Người dùng chọn thử trên Colab: notebook `research/scripts/giong_doc/thu_giong_colab.ipynb` (sinh từ `build_notebook.py`) cho Kokoro, Phonon, Qwen3-TTS 1.7B và Ming 0.5B đọc cùng đoạn văn mẫu về CID 1984, đo tốc độ, chỉnh cùng âm lượng, đóng gói nghe mù. Codex đã review 2 lượt, đã sửa. Đã chạy trên Colab ngày 29/12/2026, bằng Chrome của người dùng: 13 mẫu. Gói nghe mù ở `Downloads\nghe_mu.zip`, đáp án chưa mở ở `Downloads\dap_an_CHUA_MO.zip`. Phonon RTF khoảng 0,4 trên CPU; Qwen và Ming khoảng 2,1–2,6 trên T4. Chấm tự động (UTMOS, Whisper, cao độ) xếp mẫu 01 đầu nhóm; mở đáp án: mẫu 01 là Qwen3-TTS VoiceDesign `design_tense`. Chờ người dùng nghe các mẫu 01, 08, 13, 02, 04 và chốt. Đang làm: skill `aviation-retention` (cách giữ chân người xem). Bước 1 tìm hiểu xong: `research/reports/17_giu_chan_nguoi_xem.md`. Người dùng cho phép tải video YouTube ngày 29/12/2026. Bước 2 đang chạy `dissect` trên 3 video: Mustard MiG-25 (`W1L1sU0uI0o`), Airspeed F-82 (`X0zW1YFMCIE`), Found And Explained drone CIA 1960 (`ysjz7KjNYOA`), Mustard Boeing 2707 (`Y91Zr480Tn4`) và Airspeed Spirit of St. Louis (`N4pMhLZNEaE`, video nổi nhất kênh, 2,37 triệu lượt xem), hai video sau do người dùng yêu cầu thêm, kết quả ở `research/evidence/hang_khong/dissect/`. Đã đo xong cả 5 video ngày 29/12/2026; kết quả và bảng so sánh ở mục 6–7 của báo cáo 17. Đã viết skill `.claude/skills/aviation-retention/` (Codex review 3 lượt, đã sửa). Chưa áp vào tập nào; các mốc là mục tiêu tạm, chỉnh theo đồ thị giữ chân sau mỗi tập. Ý tưởng nội dung: `research/reports/18_y_tuong_noi_dung.md` (29/12/2026): 3 mảng, 10 tập đầu (tập 1 đề xuất CID), câu gài nối tập. Rà lại trùng: X-15 trùng mạnh (Real Engineering 8,88 triệu) nên xếp xuống; Found And Explained đã có X-29 (63 nghìn). Người dùng chọn CID làm tập 1 (AV01). Tìm thẳng trên YouTube thấy CID đã có video "Aerospace, Casually" 138 nghìn và khoảng 10 kênh nhỏ; Trieste, M2-F2 cũng đã có video lớn (báo cáo 18 mục 8). Người dùng chọn giữ CID, đổi góc. Đã có bảng sự thật `research/evidence/hang_khong/cid/su_that.md` (chưa kiểm chéo Codex), tư liệu và quyền `.../cid/tu_lieu_va_quyen.md`, outline v1 `research/outlines/AV01_cid.md` (góc: hai nhiên liệu cùng lúc và 0,1 giây ở động cơ số 3). Người dùng chọn tiêu đề "NASA's Anti-Fireball Fuel Had to Be Two Fuels at Once" và cho tải phim, PDF (29/12/2026). Đã tải bản xem trước phim NASA, 4 PDF báo cáo, báo cáo hàng không 1985 (`research/sources/hang-khong/cid/tai-ve/`, không vào git). Phim NASA có cảnh trong buồng lái và khoang khách (14:40–21:18). Outline v1.3 sau Codex review lượt 1 và đối chiếu PDF; lời FAA 1985 đã có nguồn gốc. Người dùng đổi tiêu đề thành "The NASA Crash Fuel That Had to Be Two Fuels at Once". Kịch bản v1 (`research/scripts/AV01_script_v1.md`, 1.329 từ), Codex review (`research/evidence/hang_khong/cid/codex_review_script_r1.md`, 17 góp ý), kịch bản v2 (938 từ, khoảng 7 phút). Lưu ý: `codex exec` lỗi nếu đầu vào có byte không phải UTF-8; lọc bằng `iconv -f UTF-8 -t UTF-8 -c` trước. Người dùng chọn thêm nội dung có nguồn. Kịch bản v2.2 (`research/scripts/AV01_script_v2.md`): Codex review lượt 2 không còn lỗi mức cao, đã sửa 11 góp ý; 1.076 từ, khoảng 8 phút có giữ hình. Người dùng yêu cầu bản dài hơn hai lần: v3.1 (thêm F28–F32), rồi v4.2 (`research/scripts/AV01_script_v4.md`, thêm chương "Before Edwards" về lịch sử AMK trước 1984 từ FAA-CT-81-11, FAA-CT-81-181, NASA CR-168081; tài liệu ở `research/sources/hang-khong/cid/tai-ve/amk_*`). Codex lượt 4 tìm 1 lỗi cao (thử nghiệm trước 1984 bị kể quá thành công), đã sửa; lượt 5 xác nhận không còn lỗi cao. Bản v4.3 đã chạy lại bảng kiểm của 5 skill (ghi ở cuối file kịch bản); Codex lượt 6 xác nhận không còn lỗi cao hoặc vừa. Còn thiếu: câu gài sang tập 2. **Người dùng duyệt kịch bản v4.3 ngày 29/12/2026.** Bảng cảnh v2.2 (`research/storyboards/AV01_storyboard_v2.md`, 87 cảnh, khoảng 11:35): Codex review 3 lượt, không còn lỗi cao. Phim tràn khung chỉ khoảng 22% vì tập giải thích cơ chế và lịch sử: người dùng chọn giữ như hiện tại (29/12/2026). Người dùng cho tải phim 1080p; đang cắt 21 đoạn vào `studio/sources/footage/av01/` (gitignore), khoảng 1,8 GB. Lưu ý: ffmpeg trong vòng lặp đọc heredoc phải có `-nostdin`. Đã tải xong 21 đoạn và kiểm khung 1080p (bảng cảnh v2.3, mục "Kiểm khung"): V11 là một cú máy liên tục; V07 cần LƯỚI; động cơ trong V07 phù hợp với động cơ số 3 (suy luận). Người dùng yêu cầu làm thumbnail và chuẩn bị studio (29/12/2026).
- **Thumbnail OG18 (tập 3, worktree `krill`, 30/12/2026):** chấm mù theo tiêu chí kéo bấm, đặt giữa 6 thumbnail đối thủ thật (`research/evidence/studio/og18_thumbnail_clicktest/`): v5 viền vàng được 8 (Claude) và 9 (Codex), thắng đối thủ trong feed. Người dùng chọn sửa dòng phụ thành ESSEX WHALE: mẫu mới `krill/studio/out/thumbnails/og18/v6-85ft-essex-whale.jpg` (mục `v6-85ft-essex-whale` trong `og18-thumbnails.json`, khóa `pop` mới trong `pipeline/thumbnails.py` làm tối mặt biển và làm rõ thân cá trong viền). Thay đổi ở `krill` chưa commit.
- **Thumbnail (30/12/2026):** người dùng chê bộ "21,000 RPM" không kích thích bấm; tiêu chí số 1 là sức kéo bấm, trung thực là điều kiện chặn. Làm lại từ phim NASA thật: `studio/pipeline/av01_thumb_plates2.py` (lấy median 3–7 khung liền nhau để khử hạt, cắt 16:9, làm nét, vùng tối dưới chữ, mũi tên đỏ; `--round3` cho nền f và g), chữ có viền đen (`stroke` mới trong `src/Thumbnail.tsx`, Ocean Giants không đổi). Chấm mù 3 vòng bằng Codex và agent Claude mới, đặt giữa 6 thumbnail đối thủ (`research/evidence/hang_khong/cid/thumbnail_clicktest/`, ảnh thử ở `build/` không vào git). Hai bên lệch nhau; mẫu ổn định nhất: cánh đâm vào thân + ANTI-FIRE FUEL (8 và 7,5). 3 mẫu chung kết: `studio/out/thumbnails/av01/final-1..3*.jpg`, xem chung ở `finalists.jpg`. **Người dùng chọn final-1 (30/12/2026)** làm thumbnail chính: `studio/out/thumbnails/av01/final-1-wingimpact-antifire.jpg`. Khi đăng vẫn nên bật Test & Compare với final-2, final-3. Bộ cũ giữ để so: a/b/b2-*-21000rpm.jpg, cấu hình bộ cũ ở `research/evidence/hang_khong/cid/thumbnail_clicktest/round1/thumbnails_round1.json`; ảnh `finalists.jpg` chỉ có ở máy.
- **Studio:** thêm `look: "aviation"` (nền lưới) và 4 dạng hình trong `shots`: phim `fit: contain`, trang tài liệu (`page`, tô câu, che số trang, phóng to), bản vẽ (`drawing`, bước theo mốc, `src/drawings/`), thẻ (`card`). Đặc tả ở mục "Additions for the aviation channel" của `studio/CONTRACT.md`. Tập thử `studio/episodes/av01.json` 2 cảnh (3-02, 0-02), giọng Kokoro tạm (`am_michael`; chưa chốt giọng). Codex review mã dựng hình lượt 1, đã sửa (giao điểm lưới, khung trang theo tọa độ màn hình, phim không cắt). Bộ kiểm cho các quy tắc mới do một agent độc lập viết trong `studio/verify/` (chỉ đọc CONTRACT): `aviation_*.py` (grid, shots, frames, page, drawing, overlays), `test_aviation.py`; danh sách bước của bản vẽ ở `studio/drawings.json` (thêm bản vẽ mới phải thêm vào đây). Chạy trong `studio/`: `uv run python verify/verify.py --episode episodes/av01.json --scene ID --report verify/av01_verify_report.json`; bài thử `uv run python -m unittest discover -s verify -p "test_*.py" -t .` mất khoảng 1 giờ.
  - **Lỗi thật bộ kiểm bắt, đã sửa bên dựng hình:** dòng ghi nguồn nằm trên giấy trắng (khung trang y 70–960); tên tác giả lệch `rights.json`; trang đứng yên (phóng 1,00→1,08 trước mốc tô câu, +2%/10 s sau đó); OCR đọc sai mã lưu trữ (bỏ khỏi dòng ghi nguồn, đưa vào mô tả); chuyển cảnh cắt cụt khi đổi nhãn (look aviation nay luôn mờ dần 9 khung, Ocean Giants giữ nguyên); hai nét bản vẽ không đậm hẳn.
  - **Luật mới trong CONTRACT (30/12/2026):** bước bản vẽ đo trong ô của nó (`drawings.json`), đo từ lúc hình đậm hẳn; nét bản vẽ đậm hẳn, chỉ 3 màu; thẻ chỉ có lưới; dòng ghi nguồn REDRAWN ghi mã báo cáo và FIG. N.
  - **Codex review 4 lượt** (`research/evidence/hang_khong/cid/codex_review_verifier_r1.md` đến `r4.md`). Lượt 4 vẫn kết luận NO vì còn ca hình đúng bị báo trượt (an toàn) và vài khe nhỏ; đã sửa 3 lỗi để lọt hình hỏng ở lượt 4, rồi dừng vòng review. Giới hạn còn lại ghi ở `studio/verify/AVIATION_LIMITS.md`: gặp trượt lạ khi dựng thì đọc file này trước.
  - **Kết quả 30/12/2026:** cả 2 cảnh đạt mọi dòng AV01; trượt còn lại là 14 mục `rights.*` của blue-whale và body (không thuộc AV01, `rights.json` worktree này thiếu); 25 bài thử cũ lỗi vì thiếu `build/og16`.
- **Môi trường worktree này:** đã `npm ci` (352 MB) và `uv` tạo `.venv` cho studio từ lock có sẵn; Kokoro tự tải trọng số. `public/assets/rights.json` trong worktree này mới tạo, chỉ có mục AV01 (bản gốc của Ocean Giants nằm trên máy Linux).
- **Lỗi đã gặp:** trong `Sequence` của Remotion, `useCurrentFrame()` tính từ đầu `Sequence`, phải cộng khung bắt đầu khi so với mốc lời đọc. Bộ kiểm đọc "21,000" thành 2 số: viết "21 THOUSAND RPM". Khoảng 1.600 từ, khoảng 12:30 có giữ hình. Chờ người dùng duyệt kịch bản (bước 3 `docs/QUY_TRINH.md`). yt-dlp toàn cục bản cũ bị lỗi 403; `dissect` tự chuyển sang `uvx yt-dlp --impersonate chrome` thì tải được. Khi `dissect` tải lỗi khóa file trên Windows, tải trước bằng `uvx --from "yt-dlp[default,curl-cffi]@latest" yt-dlp --impersonate chrome` vào `research/evidence/hang_khong/dissect/_video/` (đã gitignore) rồi đo trên file.
   - Chọn tập 1 trong 18 tập giữ ở báo cáo 12; nên chọn tập có phim NASA chuyển số tốt, như CID 1984.
   - Muốn so trực tiếp với đối thủ thì cần người dùng chụp khung hình Airspeed, Found And Explained, Mustard.
   File tải về và khung mẫu nằm ở `research/sources/hang-khong/` (không vào git). Wikimedia trả lỗi 429 nếu ffmpeg tua qua mạng; dùng `research/scripts/hang_khong/webm_ranges.py` để lấy đúng khoảng byte.
3. Trước khi xuất bản: người nghe kiểm giọng và nhạc, xác nhận giấy phép clip cá mập chanh trên Vimeo, khai báo nội dung AI, ghi nguồn tư liệu trong mô tả.
4. Sửa cảnh nào thì chạy lại, trong `studio/`:

   ```bash
   uv run python pipeline/render.py --episode og16 --scene ID
   uv run python pipeline/verify_scenes.py --episode og16
   uv run python pipeline/assemble.py --episode og16
   ```

   Cảnh 3D mới phải làm mẫu và được Codex cùng một agent mới duyệt mù trước, không hỏi người dùng (skill `ocean-shot-look`). Sửa mã 3D thì chuyển thư mục khung cũ trong `build/shots3d/` sang `build/backup/` rồi chạy `uv run python pipeline/shots3d/finish_shot.py CANH SO_KHUNG`. Sửa `verify/` thì chạy lại `pipeline/red/red_test.py`.

5. **Thử trên Windows 11 thật ngày 25/12/2026** (Node 24.21, uv 0.14, không WSL, không Blender): `test_file_lock.py` đạt 4/4; tạo giọng và dựng 0-02 chạy được; `verify_scenes.py --episode og22` trượt 0-02 vì viền trắng của cá voi `real` chỉ khoảng 3 px thay vì 6 px (`style.real.stroke.settled` 2,97, `final` 2,93, sai số cho phép 2,5). Nguyên nhân (đo trên 11 khung cuối): Chrome dựng viền đúng (ảnh tĩnh PNG đo 4,6 px), nhưng Remotion mặc định chuyển khung sang JPEG trước khi mã hóa, và ảnh JPEG trên Windows làm lệch màu ở mép viền ra ngoài khoảng màu bộ kiểm chấp nhận. Thêm `--image-format=png` cho 4,36 px, `--jpeg-quality=100` cho 4,30 px. **Đã sửa:** thêm `--image-format=png` vào `QUALITY` trong `pipeline/remotion_site.py`; dựng lại 0-02 (27 giây) thì `PASS 0-02`, viền đo 4,46 px. Mọi cảnh dựng sau này đều qua PNG; `red_test.py` chỉ với 8 lỗi cài ở cảnh 2-06 của OG16 (cảnh duy nhất không cần `public/assets`): bắt 8/8, cảnh 2-06 sạch đạt hết. 7 lỗi ở 2-02, 3-02, 3-05, 5-03, 7-06 chưa chạy được trên máy này vì thiếu tư liệu. Đã thử lại trên Linux cùng ngày: `PASS 0-02`, viền đo 4,46 px.
   **Mã đã sửa để chạy cả Windows (25/12/2026).** Khóa file ở `pipeline/file_lock.py`, gọi Remotion và Blender qua `pipeline/tools.py`; `finish_shot.sh` thay bằng `finish_shot.py`. Mã `blender/` và `verify/` đổi, nên mẫu 3D đã duyệt phải làm lại nếu vẽ tiếp, và `ready_scenes.py` báo các cảnh cũ chưa kiểm; phim đã xong không đổi.

## 5. Công nghệ

| Việc | Công cụ | Ghi chú |
|---|---|---|
| Ghép cảnh, chữ, biểu đồ | Remotion 4.0.551, React 19, TypeScript | Mã ở `studio/src/` |
| Giọng đọc | Kokoro 0.9.4, giọng `am_michael` | Chạy trên máy, miễn phí, cho cả mốc thời gian từng từ |
| Hình 3D | Blender 5.3.1 (snap), chạy nền bằng Python | Mã ở `studio/blender/`, 17 cảnh khai báo trong `render_shot.py` |
| Nhạc nền | `pipeline/score.py`, tự tổng hợp bằng numpy | Chưa ai nghe kiểm |
| Màu ấm cho hóa thạch | `pipeline/shots3d/museum_light.py` | numpy, vì ffmpeg của Remotion thiếu `colorchannelmixer` |
| Mã hóa, dò video | `npx remotion ffmpeg` và `ffprobe` | Máy không cài ffmpeg riêng |
| Đọc chữ trên khung hình | Tesseract qua tesserocr | Dùng trong bộ kiểm |
| Môi trường | Python 3.12 (`studio/.venv`, `uv.lock`), Node 22 | Phiên bản khóa trong `pyproject.toml`, `package.json` |
| Người kiểm chéo | Codex CLI | Viết `studio/verify/` |

Máy: GTX 1650 Ti 4 GB, 8 luồng CPU, RAM 16 GB.

**Chia việc giữa máy nhà và Colab (KEY hàng không, người dùng chốt ngày 29/12/2026):**

| Bước | Làm ở đâu | Lý do |
|---|---|---|
| Tạo giọng (Qwen3-TTS, nếu chốt giọng này) | Colab miễn phí, T4 | Cần GPU NVIDIA; máy Windows chỉ có AMD RX 550 |
| Căn mốc từng từ (WhisperX) | Colab, cùng phiên | Có GPU thì nhanh |
| Xử lý phim lưu trữ, tiếng cũ (ffmpeg) | Máy nhà | CPU, file lớn |
| Dựng Remotion, bộ kiểm, ghép, thumbnail, QA | Máy nhà | Remotion gần như chỉ dùng CPU; Colab chỉ 2 nhân, phải tải lại tư liệu mỗi phiên, cấm Remotion Studio trên bản miễn phí |

- Mỗi tập chỉ đưa lời đọc lên Colab. Mang về file WAV và mốc thời gian từng từ.
- Chia lời theo cảnh, xong đoạn nào lưu ngay đoạn đó vào Drive hoặc tải về, vì Colab tắt máy là mất file.
- Tạo giọng sớm, không để sát ngày đăng, vì Colab không bảo đảm cấp GPU.
- Giới hạn Colab và cách tăng tốc (gom nhiều câu một lượt, float16): `research/reports/16_giong_doc.md`.
- Chưa đo tốc độ dựng Remotion trên Colab.

**Dòng chảy:** `episodes/og16.json` → giọng đọc → cảnh 3D và tư liệu thật vào `public/assets` → Remotion ra `out/og16/ID.mp4` → bộ kiểm đo trên MP4 → ghép thành `full.mp4`.

Lệnh ít dùng:

```bash
uv run python voice/synthesize.py --episode episodes/og16.json
uv run python pipeline/cut_footage.py
uv run python pipeline/shots3d/encode_shot.py --frames build/shots3d/TEN_CANH
npx tsc --noEmit
```

Lệnh đầu tạo lại giọng đọc, chạy khi đổi lời, và sẽ làm các cảnh đổi lời thành cũ. Lệnh thứ hai cắt tư liệu theo `sources/cuts.json`.

## 6. Bản đồ thư mục

| Đường dẫn | Nội dung |
|---|---|
| `research/reports/00_BAO_CAO_TONG_HOP.md` | Điểm vào của phần nghiên cứu |
| `research/scripts/OG16_script_v2.md`, `OG16_narration_v2.md` | Kịch bản đã duyệt |
| `research/evidence/OG16_evidence_pack.md` | Bằng chứng khoa học cho từng con số |
| `research/reports/08_...`, `09_...` | Báo cáo xưởng video, danh sách tư liệu thật miễn phí |
| `research/evidence/studio/` | Kết quả kiểm và nhật ký quyết định (bản cũ, chưa cập nhật lượt này) |
| `studio/CONTRACT.md` | Hợp đồng chung giữa bên dựng và bên kiểm |
| `studio/episodes/` | Dữ liệu từng tập; sửa nội dung video ở đây |
| `studio/pipeline/`, `src/`, `blender/`, `voice/` | Mã dựng hình và tiếng |
| `studio/verify/` | Bộ kiểm độc lập |
| `studio/public/assets/rights.json` | Bản quyền của từng file |

Mã, kịch bản, bằng chứng và luật nằm trong git từ 25/12/2026. Phim, tư liệu, tranh gốc và khung hình 3D **không** ở trong git: file bị ghi đè là mất, nên sao lưu trước khi sửa lớn. Cài máy mới: `docs/CAI_MAY_MOI.md`. Thứ tự làm một tập: `docs/QUY_TRINH.md`.

## 7. Skill và cách dùng

| Lúc nào | Skill |
|---|---|
| Kiểm cảnh, trước khi nói "xong" | `verify-ocean-studio` (của dự án) |
| Tra bài báo khoa học | `paper-lookup` (không gọi Unpaywall, không gửi email) |
| Khóa nguồn cho từng câu | `evidence-lock` |
| Viết kịch bản dài, giữ người xem | `long-form-youtube`, sau đó `humanizer` |
| Tiêu đề và thumbnail | `titles-and-thumbnails` |
| Quy tắc phim tài liệu, bản quyền, nhãn tái dựng | `documentary-montage-production` |
| Chọn nguồn hình, làm mẫu và vẽ cảnh 3D | `ocean-shot-look` (của dự án) |
| Hướng nhìn, cỡ cảnh, hướng di chuyển giữa các cảnh | `cinematic-shot-direction` |
| Nhịp cắt, việc của từng cảnh, cắt tiếng trước hình | `editing-montage` |
| Nhãn, số, thời gian giữ chữ | `motion-graphics-direction` |
| Bảng âm thanh theo mốc, sổ bản quyền âm thanh | `sound-design-foley` |
| Chuyển động vật thể 3D, kiểm khung hình khi máy quay chạy | `blender-animation`, `blender-camera-framing` |
| Dựng 3D và ánh sáng | `blender-core`, `blender-lighting-lookdev`, `blender-asset-qa` |
| Sửa component Remotion, bản đồ, phụ đề, dựng | `remotion-best-practices` (cửa vào), `remotion-markup`, `remotion-maps`, `remotion-captions`, `remotion-render`… (cài 29/12/2026) |
| Kiểm sự thật kịch bản trước khi đăng | `fact-check-workflow` (cài 29/12/2026) |
| Tạo giọng, mốc từng từ trên Colab bằng Chrome của người dùng | `colab-voice` (của dự án, viết 29/12/2026; phần làm tập thật ở mục 7 của skill chưa thử) |
| Phân tích ngược video đối thủ (link YouTube hoặc file) | `dissect`, `reverse-engineer-video` (cài 29/12/2026) |
| Khung tập, mở đầu, kết, nhịp lời và hình, kiểm bản dựng bằng `dissect`, đọc đồ thị giữ chân (KEY hàng không) | `aviation-retention` (của dự án, viết 29/12/2026 từ 5 video đối thủ; mục tiêu tạm) |
| OCR bản scan, đổi bản vẽ sang SVG, tách nền thumbnail | `tools/media/media_tools.py` (`ocr`, `trace`, `cutout`) |
| Nhịp dựng và ghép phim | `ecc:video-editing` |
| Hai người review độc lập | `ecc:santa-method` |
| Giao việc cho Codex | `delegate-coding` |
| Trước khi viết mã | `coding-standards` |

Các con số trong skill viết kịch bản và tiêu đề là giả thuyết, không trích như sự thật. Skill mới phải đọc kiểm an toàn trước khi cài.

**Cài ngày 29/12/2026, người dùng yêu cầu "cài toàn bộ skill và công cụ hỗ trợ":**
- **15 skill**, đọc kiểm trong thư mục cách ly trước khi chép:
  - 12 skill Remotion từ `remotion-dev/skills`, commit `f5a5c35`. Bỏ `remotion-license` (có luồng mua giấy phép) và `remotion-saas`.
  - `fact-check-workflow`, MIT, commit `a357198`.
  - `dissect`, MIT, commit `c18fbe2`.
  - `reverse-engineer-video`, MIT, simcraft commit `426b190`.
  - Đầu mỗi skill có ghi chú luật dự án. `dissect` được nhận link YouTube từ 29/12/2026, không dùng cookie.
- **Sửa cho chạy được trên máy này:**
  - `dissect`: ghim `numpy<2.4`.
  - `reverse-engineer-video`: venv riêng có `av<16`, đổi `-filter_script:v` thành `-/filter:v` cho ffmpeg 9.
  - Cả hai đã chạy thử trên video mẫu.
- **Công cụ trong `tools/media`** (uv, Python 3.12):
  - OCRmyPDF 17.16, đọc trang bằng pypdfium2, không cần Ghostscript.
  - vtracer 1.1, rembg 2.0.98 với mô hình `isnet-general-use`. Đã xóa mô hình mặc định `bria-rmbg`: giấy phép cấm thương mại theo hiểu biết của Claude, **chưa mở trang giấy phép để kiểm**.
  - Tesseract 5.4.0 giải nén từ bộ cài UB Mannheim vào `tools/media/bin/tesseract`, không chạy bộ cài.
  - Cả 3 lệnh đã thử thật.
  - `bin/`, `models/`, `.venv/` không đưa vào git.
- **Giấy phép Remotion:** miễn phí cho cá nhân và tổ chức tối đa 3 người. Nếu kênh thuộc công ty trên 3 người thì phải mua giấy phép công ty. **Người dùng cần xác nhận.**
- **WhisperX** không cài vào máy, chạy trên Colab.

Bốn skill `sound-design-foley`, `motion-graphics-direction`, `editing-montage`, `cinematic-shot-direction` lấy ngày 25/12/2026 từ `calesthio/generative-media-skills` (MIT, commit `8c85352d`), đã đọc hết trước khi cài. Phần chúng nói về nhãn AI, Shorts hay quảng cáo không áp dụng: nhãn trên hình chỉ là ILLUSTRATION hoặc RECONSTRUCTION.

**Đề xuất, chưa được duyệt:** tranh hiện chỉ phóng to và trượt. Có thể tách tranh thành nhiều lớp chạy khác tốc độ; thử một cảnh, chấm mù, rồi mới làm cả tập.

**Chấm mù:** đưa cho agent mới, chưa biết gì, các bộ khung hình giấu tên của ta và đối thủ; chấm 0 đến 10 theo rõ ý, chữ, độ thật, đa dạng, muốn xem tiếp; bắt nêu lỗi cụ thể. Không nói bộ nào của mình. Mỗi vòng dùng agent mới. Đối thủ ở báo cáo 08 là Astrum Earth và Real Science. Ảnh đối thủ của vòng trước nằm trong thư mục tạm và **đã mất**, phải lấy lại.

## 8. Phong cách hình đã chốt

- Hóa thạch đứng riêng: ánh đèn bảo tàng, tông nâu vàng. Danh sách cảnh ở `FOSSILS_ON_THEIR_OWN` trong `encode_shot.py`.
- Cá mập tái dựng: nước xanh, thân trong suốt. Đốt sống màu hổ phách là phần có hóa thạch; sụn màu xanh lơ là suy đoán.
- Nét đứt xanh lơ là suy đoán. Vật còn sống hoặc dùng để so cỡ màu trắng.
- Tư liệu thật chiếm trọn màn hình, có nhãn LIVING và tên loài.
- Nền nhãn góc phải trên là một bóng mờ ở góc. Dải tối ngang màn hình đã thử và trông như vết bẩn.

## 9. Bài học để làm nhanh hơn

- **Chốt hình trước khi dựng hàng loạt.** Lãng phí lớn nhất của OG16 là vẽ lại 3D sau mỗi lần đổi hình. Vẽ vài khung mẫu, chấm mù, chốt, rồi mới dựng hết:

  ```bash
  blender --background --factory-startup --python-exit-code 1 --python blender/render_shot.py -- --shot xray-swim --frames 780 --step 200 --out /thu/muc/tam
  ```
- 3D khoảng 1,7 giây mỗi khung; toàn bộ gần 9.000 khung mất khoảng 4 tiếng một luồng. Ghép một cảnh mất 0,5 đến 2,5 phút.
- Số mẫu mỗi khung: 12 cho cảnh dưới nước, 20 cho hóa thạch cận, đặt sẵn trong `render_shot.py`. Đo ngày 23/12: 12 mẫu nhanh hơn khoảng 30%, lệch không đáng kể (PSNR từ 51 dB ở mọi cảnh nước); hóa thạch cận lệch nhiều hơn (46 dB) nên giữ 20.
- Tăng số luồng Remotion lên 6 hoặc 8 làm chậm hơn mặc định.
- Hơn hai tiến trình Blender thì vật thể biến mất hoặc sập. `finish_shot.py` bắt được khung hỏng; nếu in FAIL sau 8 lượt thì chạy lại.
- `build/machine.lock` là khóa chung: các cảnh 3D chạy cùng nhau được, còn dựng và kiểm video thì chạy một mình. Lệnh bị tắt ngang có thể để lại thư mục tạm `build/site-*` khoảng 740 MB, xóa được khi không có gì đang chạy. Nếu lệnh báo "Waiting for the 3D or video job", việc khác đang chạy; không xóa file khóa.
- Đừng đánh bóng mãi cá mập 3D. Người chấm luôn đòi thêm hình thật, con người, ánh sáng ban ngày.
- Bài thử của bộ kiểm xanh hết vẫn từng để lọt 5/9 lỗi cài sẵn. Phải chạy `red_test.py` và xem bằng mắt.
- Muốn dừng: tắt tiến trình cha (shell, `finish_shot.py`, `render.py`) trước, tiến trình con sau. Khung 3D đã vẽ được giữ lại; cảnh Remotion đang dở phải dựng lại.
- Giữ máy không ngủ khi dựng lâu.
- **Xem ảnh tĩnh trước khi dựng:** `pipeline/preview_stills.py --episode og22 --scene ID`. Khoảng 30 giây cho 13 cảnh, bắt được phần lớn lỗi bố cục.
- Sửa thông số trong JSON của cảnh trước; đụng vào `src/` là mọi cảnh thành cũ và phải dựng lại hết (67 cảnh khoảng 37 phút).
- Ghép xong phải đo đỉnh âm thanh của cả phim: tiếng nhịp tim đè lời từng đẩy đỉnh lên −0,42 dBFS mà bộ kiểm không báo.
- Bóng chữ rộng 60 px làm tối dòng bên cạnh; nét đứt chạm vạch mốc làm bộ kiểm trượt. Dời hình, đừng sửa bộ kiểm.
- Hình minh họa tự vẽ bằng Python cho tập 2: `season_strip.py`, `wire_body.py`, `plain_body.py`, `tape_pictures.py`.

## 10. Đang chờ người dùng quyết định

- Tải thêm khoảng 14 file tư liệu thật, tổng khoảng 155 MB (danh sách nền ở báo cáo 09). Chưa trả lời thì không tải.
- Có dùng ảnh mỏ sét Gram giấy phép CC BY-SA hay không.
- Giọng đọc, cách lấy dữ liệu YouTube, duyệt outline OG18.
- Cấu hình kênh đã nghiên cứu, có sẵn chữ để dán: `research/reports/10_cau_hinh_kenh.md`. Tên kênh đã chốt 26/12/2026: **True Fathoms** (chưa tra USPTO trực tiếp, chưa kiểm @handle). Ảnh đại diện, banner, watermark ở `studio/out/brand/`, mã ở `studio/brand/`.
- Trước khi xuất bản: xác nhận giấy phép clip cá mập chanh trên Vimeo; nghe kiểm nhạc và giọng; tìm nguồn gốc con số tàu Essex 87 ft cho OG18.
- **KEY mới (27/12/2026), người dùng chốt ngày 28/12/2026:** hàng không và cỗ máy thời Chiến tranh Lạnh, kể bằng tư liệu thật của chính phủ Mỹ. Đây là nghiên cứu riêng, không ràng buộc với Ocean Giants. Báo cáo: `research/reports/11_key_moi_hang_khong.md`. Phương án 2 là lịch sử doanh nghiệp.
  - **Người dùng giữ KEY sau khi biết điểm yếu (28/12):** chưa đạt ngưỡng 3 kênh mới của ZFOT (chỉ Airspeed), tư liệu phần lớn SD, dễ trùng đề tài, RPM chưa có số riêng. Không mở vòng dò ngách mới.
  - **Vòng dò ngách thứ ba (28/12, `14_do_ngach_vong_3.md`):** kiểm thêm 14 ngách và hơn 60 kênh, không ngách nào hơn rõ hàng không. Chỉ hoạt hình giải thích tiền đạt 3 kênh mới (Crayon Capital, Casual Finance, Primate Economics), nhưng không có phim thật, dính luật AI persona tài chính, RPM đo thật 2,01 USD. Ngoài lề: ngách thú săn mồi, đại dương có 2 kênh mới giữ view (BeyondTheGreen, Depth Theory), hữu ích cho Ocean Giants.
  - **Vòng kiểm thứ hai** (`12_kiem_vong_2_hang_khong.md`): ngoài Airspeed không có kênh mới nào bứt lên, nên ngách là thị trường sâu chứ không bỏ ngỏ. Có 30 tập (18 giữ, 12 có thể; ngày 28/12 đã kiểm trùng nốt, Pogo chuyển xuống có thể).
  - **Phương án 2 đã kiểm vòng 2 ngày 28/12** (`13_kiem_vong_2_doanh_nghiep.md`): không mạnh hơn hàng không.
    - Tính đúng ngách chỉ có 1 kênh mới giữ được view (Crayon Capital).
    - RPM đo thật 2,01 USD (AIR, 3 kênh).
    - Tư liệu khó hơn, kênh thắng dùng hoạt hình vẽ.
    - Kiểm trùng không làm trọn được vì công cụ không lấy được toàn bộ video của kênh đối thủ.
  - **Khung mẫu và chấm mù xong ngày 28/12** (`research/evidence/hang_khong/khung_mau_cham_mu.md`).
  - **Còn chờ người dùng:** tên kênh mới; chọn tập 1; có chụp khung hình đối thủ để chấm so sánh không.

## 11. Làm tập mới

Các tập đã duyệt: OG16, OG18, OG02, OG08, OG22.

Tập 4 là **OG02 (xác cá voi dưới đáy biển)**, người dùng chọn ngày 26/12/2026. Chưa có outline, kịch bản hay hình riêng. Bảy clip cá voi xanh của NOAA (`studio/public/assets/blue-whale-*.mp4`, phạm vi công cộng) đã đưa lên git để dùng lại; đó là cá voi sống, không phải cảnh xác cá voi.

Tập 2 là **OG22 (cá voi xanh)**, theo lời hẹn cuối tập 1. Hồ sơ nghiên cứu và outline **v5**: `research/outlines/OG22_blue_whale_limit.md`. Bản v3 đã được duyệt hướng ngày 23/12/2026; v5 mở đầu bằng vụ cá voi ở kênh đào Panama năm 1921, đã sắp lại chương theo kết quả đo độ cuốn hút (ghi trong outline), và đã được duyệt ngày 23/12/2026. Kịch bản v1: `research/scripts/OG22_script_v1.md`, bản đọc sạch `OG22_narration_v1.md`, Codex PASS ở vòng 5, **người dùng đã duyệt 23/12/2026** (sau đó sửa một đoạn về Harmer, xem lịch sử soát). Bảng cảnh v1 (80 cảnh, khoảng 12:51): `research/storyboards/OG22_storyboard_v1.md`, Codex PASS ở vòng 9; sau khi tải tư liệu còn chỉnh vài cảnh (vòng 10–11, xem cuối bảng cảnh), **người dùng đã duyệt 23/12/2026**. Người dùng **không muốn gửi thư xin phép hay chờ ai**: chỉ dùng tư liệu có giấy phép sẵn; cảnh quay cá voi xanh lấy từ B-roll NOAA Fisheries (public domain). Người dùng đã duyệt bảng cảnh; 9 tư liệu đã tải về `research/sources/og22/media/` kèm `rights.json`. Cảnh mẫu 5-02 (cú đớp): người dùng đã cho dựng, rồi bảo **dừng 23/12/2026** khi đang dựng khung hình cuối. Mã: `studio/blender/creature/blue_whale/`, `ocean/whale_skin.py`, `shots/gulp.py`; mô hình đã chỉnh thêm khi làm thumbnail nên khung hình cũ đã xóa, phải dựng lại đủ 150. Chưa ghép video, chưa soát. **Cập nhật 25/12/2026: đã dựng xong cả tập, xem mục 3.**

**24/12/2026, người dùng đã duyệt danh sách hình (nay đã dựng xong video):** danh sách hình AI cho tập 2, 7 clip Gemini và 11 tranh ChatGPT: `research/storyboards/OG22_generated_assets_plan.md` (v2, đã sửa theo Codex). Luật "không dùng hình AI" trong bảng cảnh đã bỏ. Tệp để ở `research/sources/og22/generated/`, kết luận từng tệp trong `README.md` ở đó. **Đã xong 11/11 tranh và 7/7 clip** lúc 17:23 ngày 24/12/2026; V5 và V6 phải kèm dòng KRILL SIZE AND DENSITY NOT TO SCALE. **Cách làm cảnh 3D mới (24/12/2026):** đọc skill `ocean-shot-look` trước khi dựng cảnh Blender; kết quả đo ở `research/reports/09_lam_canh_3d_that_hon.md`. Người dùng giao việc duyệt mẫu cho Codex và một agent độc lập, không muốn tự duyệt. `xray-swim` và `body-fades` đã được cả hai chọn (vòng 4 và 5), vẽ lại Full HD dở dang, đang tạm dừng; xem trạng thái ở mục 4 việc 1. Khung và clip cũ ở `studio/build/backup/shots3d-truoc-natural-20261224/`. `whale-pass` mới có mẫu, chưa duyệt vòng cuối, chưa vẽ lại. Đã thử Muse (muse.ai, của Meta) ngày 24/12/2026: lần đầu báo tạo video không có ở quốc gia/khu vực này, thử lại sau khi tải lại trang thì báo hết hạn mức video 7 ngày, không nêu giờ đặt lại; không bấm nâng cấp.

1. Gom bằng chứng, ghi nguồn cho từng con số.
2. Chốt cặp tiêu đề và thumbnail (ý tưởng), viết outline, xin duyệt.
3. Viết kịch bản, cho Codex kiểm chéo, xin duyệt.
4. Lập bảng cảnh, tìm tư liệu thật có giấy phép dùng được trước, 3D chỉ bù chỗ thiếu.
5. Viết `studio/episodes/<id>.json` theo `CONTRACT.md`, tạo giọng đọc.
6. Làm 4 đến 6 khung mẫu, chấm mù, chốt phong cách.
6b. **Thumbnail (bắt buộc):** khai trong `studio/episodes/<id>-thumbnails.json`, dựng nền ở `blender/shots/`, chạy `uv run python pipeline/thumbnails.py --episode <id>`. Ra `studio/out/thumbnails/<id>/`, kèm `phone-size.png`. Cho Codex và một người soát độc lập chấm, chọn một, sửa theo góp ý. **So trực tiếp với trang tìm kiếm YouTube trước khi chọn.** Tập 2: bản đề xuất là `d4-105ft-art.jpg`, nền do công cụ tạo ảnh có sẵn trong Codex CLI vẽ (người dùng yêu cầu dùng công cụ tạo ảnh vì người dựng 3D trông như mô hình), chữ do Remotion đặt. Codex và một agent độc lập đều chấm đạt, **người dùng đã duyệt ngày 23/12/2026**. Điểm yếu: ở cỡ điện thoại cá voi hơi lẫn vào mặt nước. Ảnh gốc và prompt ở `research/sources/og22/generated/`; nền ghi `"generated": true` trong JSON để bỏ qua Blender. Đây là minh họa AI: không dùng làm tư liệu, và khai báo AI khi đăng. Đã loại `b1-too-big` (quá giống đối thủ), `d1` và `d3` (sai ý hoặc sai cơ học). `c-105ft` là bản 3D dự phòng. Tập 1: bản đề xuất là `g-80ft-from-this.jpg` trong `studio/out/thumbnails/og16/`, cùng cách làm, **người dùng đã duyệt ngày 23/12/2026** (Codex và một agent độc lập đều chấm đạt ngày 23/12/2026). Đã thay `e` (đốt sống giống đĩa đá, vách đất có vân tranh vẽ) và loại `f` (vẫn giống bát). Điểm yếu còn lại của `g`: đốt sống còn khoảng 3/4 trong khi mảnh thật quan trọng nhất chỉ khoảng 1/3 một mặt, nên phần mô tả phải ghi là minh họa; vòng tăng trưởng hơi giống thớ gỗ. Kinh nghiệm: tạo ảnh mới, đừng sửa chồng nhiều lần vì sinh vân xoáy. Ảnh gốc, prompt và script ghép ở `research/sources/og16/generated/`. Tập chỉ có nền AI thì chạy thêm `--keep-plates`.
7. Dựng, kiểm, ghép, review như mục 4. Cảnh trượt thì không ghép.
