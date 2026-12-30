# Bàn giao: Ocean Giants

Đọc file này trước khi làm bất cứ việc gì. Cập nhật lần cuối: 26/12/2026, gộp OG22 bản 6 và kênh True Fathoms từ máy khác; OG18 bản 6 được chốt.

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
- Không dùng yt-dlp hoặc tự động lấy dữ liệu YouTube cho đến khi người dùng chốt cách lấy.
- Không gửi tên, email hay thông tin dự án ra dịch vụ ngoài.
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
| Thumbnail | Đã duyệt: `studio/out/thumbnails/og16/g-80ft-from-this.jpg`, `studio/out/thumbnails/og22/d4-105ft-art.jpg`, `studio/out/thumbnails/og18/v6-85ft-essex-whale.jpg` (30/12/2026: chấm mù kéo bấm giữa 6 thumbnail đối thủ, v5 viền vàng được 8 và 9; v6 đổi dòng phụ thành ESSEX WHALE và làm rõ cá bằng khóa `pop`) |
| Phim tập 2 (OG22) | **Xong bản 6**, chưa đăng, người dùng chưa xem: `studio/out/og22/ban-6.mp4` (giống `full.mp4`) và `ban-6.srt`. 13:14, 23.807 khung, 67/67 cảnh đạt, đỉnh −2,99 dBFS. Đã sửa mã chung `src/kit/Shots.tsx`, `src/scenes/BarsScene.tsx`, `src/episode.ts` |
| Điểm tập 2 | Bản 5: 7,0 (Claude), 6,5 (Codex). Bản 6, cùng đề bài: 7,0 và 7,0. Lỗi còn lại: `research/evidence/studio/og22_blind_score.md` |
| Tập 3 (OG18) | Outline v4.2 đã duyệt (25/12/2026): `research/outlines/OG18_moby_dick.md`; bằng chứng `research/evidence/OG18_evidence_pack.md`; khóa nguồn từng câu `research/evidence/OG18_evidence_lock.md` (58 câu, 43 trích trực tiếp, 15 suy ra); review `research/evidence/OG18_codex_outline_review.md` (5 vòng `codex exec`, rồi 5 vòng Orca worker, vòng cuối PASS). Đã dùng skill paper-lookup, evidence-lock, documentary-montage-production, long-form-youtube, titles-and-thumbnails. Kịch bản v1 và bảng cảnh v1 (65 cảnh, khoảng 9:43) đã duyệt. Tư liệu đã tải; tranh và clip AI xong (`research/sources/og18/generated/README.md`); cảnh 3D `sperm-perspective` và bản `-near` đã vẽ đủ 180 khung. **Bản 6 đã ghép và được người dùng chốt ngày 26/12/2026:** `studio/out/og18/ban-6.mp4` (giống `full.mp4`) và `ban-6.srt`, 9:58,5, 1080p30, −15,4 LUFS, đỉnh −1,4 dBTP, 64/64 cảnh đạt. Chấm mù bản 6: 7,5 (Claude), 8,0 (Codex). Chưa ai nghe lời đọc |
| Máy Windows | Đã cài và chạy thử ngày 25/12/2026: 0-02 của OG22 trượt kiểm độ dày viền vì khung JPEG, đã sửa bằng khung PNG và nay đạt, xem mục 4 việc 5 |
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

00. **Tập 3 (OG18): bản 6 đã ghép ngày 26/12/2026 (`studio/out/og18/ban-6.mp4`, 9:58,5, 64/64 cảnh đạt, −15,4 LUFS, đỉnh −1,4 dBTP). Chấm mù (Claude/Codex): bản 1 7,0/7,2, bản 2 7,0/7,5, bản 3 7,0/7,6, bản 4 7,5/7,7, bản 5 7,5/7,8, bản 6 7,5/8,0; lỗi còn lại ở `research/evidence/studio/og18_blind_score.md`. Báo cáo dựng từng bản: `studio/build/og18/report-cut4.md`, `-cut5.md`, `-cut6.md`. Khi đăng, ghi tác giả, link giấy phép, link nguồn và "đã cắt, phóng, thêm chữ" cho các ảnh CC: Barathieu (CC BY-SA 2.0), Delso (CC BY-SA 4.0), Sailko (CC BY 3.0), KKPCW/Kyu3 ảnh sọ Nagoya (CC BY-SA 4.0); khai báo nội dung AI ("altered or synthetic content"). **Người dùng chốt bản 6 ngày 26/12/2026, không sửa tiếp: không dựng lại OG18.** Thumbnail: bản đề xuất `studio/out/thumbnails/og18/v5-85ft-outline-yellow.jpg` (nền AI v5 tạo bằng Codex CLI, prompt ở `research/sources/og18/generated/thumb/README.md`; cá dài 96% thân tàu, viền vàng nét đứt, chữ 85 FT? / CHASE'S ESTIMATE). Chấm mù v5: Codex 8, Claude 7,5, cả hai chọn bản này; đã sửa theo góp ý (viền dày 20 px, chữ trắng có nét viền tối; thêm `width` cho outline và `stroke` cho từng chữ trong `src/Thumbnail.tsx`, mặc định giữ nguyên, 10 bản og18 khác dựng lại giống từng byte). Đã loại a1/a2 (đuôi cá dựng như cá thường, da vảy), v3 (cá quá mảnh ở 168 px), v4 (cá dài hơn tàu). Người dùng duyệt thumbnail v5 ngày 26/12/2026. Mô tả video (chương, nguồn, credit ảnh CC, ghi chú AI): `research/publish/OG18_youtube_description.md`. Khi tải lên: bật "Altered or synthetic content"; chưa ai nghe kiểm giọng và nhạc. Đề xuất chưa làm: đưa bảng OPEN QUESTION về cuối phim. Còn trong `src/`: credit cố định 27 px, thước dừng ở 80 ft (`src/kit/Ruler.tsx`), vật có cue trong cảnh lengths hiện bằng hiệu ứng quét. Chưa ai nghe lời đọc.**
    - Bản 1 (lịch sử): G10, G11 giữ lại đến khi có nguồn OG08, nên câu hẹn tập 4 ở cuối phim vẫn chưa có hình riêng.**
    - Dữ liệu: `studio/episodes/og18.json` (63 cảnh), `studio/sources/og18.json`; báo cáo dựng `studio/build/og18/report.md`. Sơ đồ 2D: `pipeline/og18_plates.py` ra `public/assets/shot-og18-plate-*.png`. 10 thẻ chữ có ảnh làm tối phía sau vì bộ kiểm bắt cảnh `shots` phải có hình.
    - 3D thêm theo lựa chọn của người dùng (26/12/2026): `open-sea-empty` (2-01, 250 khung), `sperm-head-section` (6-07, 294 khung, cuối câu chuyển sang ảnh sọ Nagoya vì clip ngắn hơn lời), `sperm-head-impact` (6-09, 300 khung, có máy quay tiến chậm để không đứng hình). Chấm mù: biển trống đạt vòng 1; mặt cắt đạt vòng 3; cảnh va trượt 3 vòng, người dùng cho vòng 4, Codex đổi sang USE khi có nhãn WITH/WITHOUT PARTITIONS, rồi thêm vòng 5 cho chuyển động máy quay (cả hai USE). Giải phẫu còn "chưa kiểm chứng": xem `og18-3d-more/studio/build/reference/REPORT.md` (đã gộp vào nhánh).
    - Clip Muse mới: G5 (8 s), G13 (10 s), G6a, G6b. Muse cho clip dài tới 10 s nếu ghi độ dài trong lời yêu cầu. Hạn mức Muse 01 đã dùng 68%, đặt lại 31/12.
    - Sửa trong buổi: khóa máy dùng chung mọi worktree (`pipeline/machine.py`, file khóa ở thư mục tạm của máy); mã nhận dạng code 3D bỏ qua kiểu xuống dòng (`shots3d/approval.py`); bộ kiểm đọc chữ I đứng riêng (`verify/reading.py`); câu đọc dưới 3 s được đệm lặng khi chỉnh âm lượng (`voice/synthesize.py`); tiếng va gỗ và lặng nhạc ở 0-05 (`pipeline/mix.py`, `score.py`). Chưa có rung khung 6 hình ở 0-05.
    - Tư liệu R1/R2, R3, R5, R7 đã tải bằng `research/sources/og18/fetch_media.py`, quyền ghi ở `media/rights.json`. Tranh và clip AI: dùng các bản ghi trong `research/sources/og18/generated/README.md` (file ảnh và clip bị gitignore, chỉ có trên máy này). Ảnh và clip Muse làm qua VPN Windscribe; người dùng đã đồng ý rủi ro điều khoản. Quota Muse 01 đã dùng 48%, làm mới ngày 31/12.
    - Chỉ làm 3D cho cảnh hai con cá (2-02 đến 2-04): `sperm-perspective` (con 52 ft cách 202 ft và hình giả định 85 ft cách 330 ft) và `sperm-perspective-near` (chỉ con 52 ft). Mã ở commit f5a077c (đã gộp). Clip ở `studio/public/assets/shot-sperm-perspective*.mp4`, mỗi bản vẽ mất khoảng 54 phút. Chấm mù 6 vòng, người dùng cho vượt luật 3 vòng và tự duyệt khi vòng 6 chia đôi: `research/storyboards/OG18_3d_sperm_perspective_review.md`. Điểm yếu còn lại phải xem lại khi chấm mù cả phim. Sửa bất kỳ thứ gì trong `studio/blender/` thì lần duyệt mất hiệu lực.
    - Bảng cảnh: `research/storyboards/OG18_storyboard_v1.md`, dựng bằng `og18_storyboard_build.py` (kiểm lời đọc nằm trọn trong cảnh và không hình nào quá hai lần). Blender 5.3.1 đã cài bản portable ở `%LOCALAPPDATA%\Programs\Blender`, biến `BLENDER` đặt cho tài khoản người dùng. Kịch bản: `research/scripts/OG18_script_v1.md`, bản đọc sạch `OG18_narration_v1.md`, review `OG18_script_v1_review.md`. Dài 1.361 từ, khoảng 9 phút; người dùng chọn giữ độ dài này. Câu hẹn tập 4 còn đánh dấu [PENDING OG08 SOURCES]. Đã chốt: cặp A "The Whale That Sank a Ship: How Big Was It?" (thumbnail 85 FT?, B dự phòng); tập 4 là OG08 (đổi sang OG02 ngày 26/12/2026, xem mục 11); giữ câu "get that big"; chưa mở hai file PDF. Tàu Essex: nói "a little over 87 feet". Không dùng "8 survivors", "scientists never saw ramming", "the ship went down". Bộ kiểm đã biết hình `ship` và `sperm-whale` (commit 09f0dea, test_og18 7/7); cảnh thử `og18` scale-test đạt. Worktree `og18-verify-shapes` đã đóng, nhánh của nó đã xóa. Script của skill paper-lookup trên Windows chạy bằng `python -X utf8`.
0. **Tập 2: bản 6 đã sửa hết lỗi "phải sửa", chờ người dùng xem, nghe và chốt (25/12/2026).** Danh sách còn lại ở `research/evidence/studio/og22_blind_score.md`; muốn lên điểm rõ phải làm thêm hình hoặc clip mới. Trang tạp chí Panama Canal Review 1962: người dùng cho tải ngày 26/12/2026; ảnh quét trang 17 và 18 ở `research/sources/og22/media/` (bản archive.org, quyền ở `rights.json`; cắt bỏ tranh vui ký HALL), chưa ghép vào phim.
    - Mô tả YouTube (26/12/2026): `research/publish/OG16_youtube_description.md` (bản 4, 4.955 ký tự, chỉ còn dư 45) và `OG22_youtube_description.md` (bản 6, 4.579 ký tự). Mốc chương còn là `?:??` vì phim và `.srt` không có trên máy Windows; bảng cảnh và câu mở đầu để điền nằm ở cuối mỗi file. Cần người kiểm: giấy phép Vimeo của clip cá mập chanh (trang chặn truy cập tự động); bản quét Harmer 1923 trên archive.org ghi CC BY-NC 3.0 trong khi dự án coi là public domain ở Mỹ; `rights-og16-og22.json` thiếu dòng cho 8 tranh Codex mới của OG22; link ảnh Brussels trong `rights-og16-og22.json` và `cuts.json` bị 404 (sai chữ musée/muséum).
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
| Sửa component Remotion | `remotion-best-practices` |
| Nhịp dựng và ghép phim | `ecc:video-editing` |
| Hai người review độc lập | `ecc:santa-method` |
| Giao việc cho Codex | `delegate-coding` |
| Trước khi viết mã | `coding-standards` |

Các con số trong skill viết kịch bản và tiêu đề là giả thuyết, không trích như sự thật. Skill mới phải đọc kiểm an toàn trước khi cài.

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
- Giọng đọc, cách lấy dữ liệu YouTube.
- Cấu hình kênh đã nghiên cứu, có sẵn chữ để dán: `research/reports/10_cau_hinh_kenh.md`. Tên kênh đã chốt 26/12/2026: **True Fathoms** (chưa tra USPTO trực tiếp, chưa kiểm @handle). Ảnh đại diện, banner, watermark ở `studio/out/brand/`, mã ở `studio/brand/`.
- Trước khi xuất bản: xác nhận giấy phép clip cá mập chanh trên Vimeo; nghe kiểm nhạc và giọng. Tàu Essex 87 ft đã có nguồn (sổ đăng ký Newburyport 1804); phần inch không đọc được nên lời đọc nói "a little over 87 feet".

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
