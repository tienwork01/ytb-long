# 15. Skill dùng cho kênh hàng không

Ngày: **28/12/2026**. Soát 17 skill đang cài trong `.claude/skills/`, bảng skill ở `HANDOFF.md` mục 7, `studio/CONTRACT.md` và luật phong cách `docs/LUAT_PHONG_CACH_HANG_KHONG.md`. Có tìm thêm skill bên ngoài (3 lần tìm web). Chưa cài gì.

## 1. Kết luận

- **Dùng lại được ngay:** 9 skill viết, dựng, quyền tư liệu.
- **Phải viết lại cho hàng không:** 2 skill riêng của dự án (`verify-ocean-studio`, `ocean-shot-look`), vì chúng gắn với cá voi, cá mập.
- **Còn thiếu:**
  - công cụ tra báo cáo NASA/NACA, DTIC, OSTI (`paper-lookup` không có các nguồn này);
  - các loại cảnh studio cho bản vẽ chuyển động, trang tài liệu, thẻ thông số;
  - skill Remotion: `HANDOFF.md` có ghi `remotion-best-practices`, nhưng máy này chưa cài.
- **Không nên dùng:** skill AI phóng to, phục chế phim (Real-ESRGAN…). Nó vẽ thêm chi tiết không có trong phim gốc, trái với luật phim lưu trữ chỉ phóng tối đa 2 lần, và làm phim "thật" thành phim đã bị sửa.

## 2. Skill theo từng bước làm một tập

| Bước (`docs/QUY_TRINH.md`) | Skill | Dùng thế nào cho hàng không |
|---|---|---|
| 1. Gom bằng chứng | `evidence-lock` | Khóa nguồn từng câu vào báo cáo NASA/NACA, nhật ký bay |
| | `paper-lookup` | Chỉ cho bài báo khoa học có DOI. **Không có NTRS, DTIC, OSTI** |
| | `documentary-montage-production` | Sổ nguồn, kiểm sự thật, quyền tư liệu lưu trữ ("Archive and reference rights", "Archival texture ethics") |
| 2. Tiêu đề, thumbnail, outline | `titles-and-thumbnails` | Mẫu thắng của ngách là câu hỏi "Why…" về một chi tiết kỹ thuật (báo cáo 11) |
| 3. Kịch bản | `long-form-youtube`, sau đó `humanizer` | Mở đầu 30 giây, chuỗi câu hỏi mở, điểm võng 40–60% |
| 4. Bảng cảnh | `cinematic-shot-direction` | Cỡ cảnh, hướng di chuyển khi nối phim lưu trữ khác nguồn |
| | `editing-montage` | Việc của từng cảnh, nhịp, cắt tiếng trước hình |
| | `motion-graphics-direction` | Nhãn, số, thời gian giữ chữ, phân tầng chữ theo thời gian. Khớp mục 2–3 của luật phong cách |
| 5. Thumbnail | `titles-and-thumbnails` | Thêm luật: tránh phù hiệu và số hiệu nổi bật (DVIDS) |
| 6. Tư liệu | `ocean-shot-look` | **Phải viết bản mới**: thứ tự nguồn phim, luật độ phân giải, chọn đoạn (mục 5 luật phong cách) |
| 7–9. Dựng, kiểm, ghép | `verify-ocean-studio` | **Phải viết bản mới**: bộ kiểm hiện đo chiều dài cá và đòi chữ LIVING cho cá sống |
| | `sound-design-foley` | Tiếng động cơ, radio, gió; sổ bản quyền âm thanh. Âm thanh gốc của phim NASA dùng được nếu phim là phạm vi công cộng |
| 10. Chấm mù | `orchestration` (Codex) và agent Claude mới | Như dự án cũ, kèm bản cỡ điện thoại |
| Chỉ khi cần 3D khung dây | `blender-core`, `blender-camera-framing`, `blender-animation` | Luật phong cách chỉ cho 3D dạng khung dây; không dùng `blender-lighting-lookdev` cho vật liệu giống thật |

## 3. Studio hiện có gì cho hàng không

Theo `studio/CONTRACT.md`:

| Có sẵn | Dùng được? |
|---|---|
| `clips`, `shots`: phim, ảnh tràn khung, kèm `credit` và `note` | **Có.** Đúng loại cảnh A (phim tràn khung). Luật `note` cho cá sống phải bỏ hoặc đổi |
| `graph`, `bars`, `tally` | Một phần: vẽ được đồ thị, so sánh số |
| `lengths`, `radius`, `film` (3D cá), `pulse` | Không, gắn với sinh vật |

**Chưa có:** bản vẽ chuyển động (loại B), trang tài liệu phóng to và tô sáng (C), thẻ thông số hiện dần (D), bản đồ đường bay (E). Đây là việc viết mã lớn nhất trước tập 1. Theo bảng của dự án, việc này giao Claude Opus viết và Codex review.

## 4. Skill bên ngoài có thể cân nhắc (chưa đọc kỹ, chưa cài)

| Skill | Nguồn | Dùng cho | Đề xuất |
|---|---|---|---|
| `remotion-best-practices` | Do nhóm Remotion giữ ([tessl](https://tessl.io/registry/skills/github/remotion-dev/remotion/remotion-best-practices), [mcpservers.org](https://mcpservers.org/en/agent-skills/remotion/remotion-best-practices)) | Viết các cảnh mới bằng Remotion | **Nên cài** khi bắt đầu viết cảnh mới. HANDOFF đã ghi tên nhưng máy này chưa có. Cần xin phép và đọc kiểm an toàn trước khi cài |
| `ffmpeg-skill` | [kajisho5/ffmpeg-skill](https://raw.githubusercontent.com/kajisho5/ffmpeg-skill/main/README.md) | Cắt, đổi định dạng phim | Không cần. Đã có script `webm_ranges.py` và lệnh ffmpeg đã thử |
| `claude-video-enhance`, `video-upscaler` | [skillselion](https://skillselion.com/skills/agricidaniel/claude-video/claude-video-enhance), [openskillindex](https://openskillindex.com/skills/wells1137-media-skills-video-upscaler) | AI phóng to, phục chế | **Không dùng** (mục 1) |
| Skill "archive documentary" kiểu bảng bằng chứng | [Skool](https://www.skool.com/free-ai-animation-school-8781/free-skill-archive-documentaries-with-claude) | Ảnh cũ, nhãn đánh máy, vòng đỏ | Chỉ tham khảo ý tưởng; trang cần đăng nhập, chưa đọc |

**Công cụ tra NTRS:** NTRS có hơn 200.000 tài liệu toàn văn và có cả video kỹ thuật ([NASA STI](https://sti.nasa.gov/what-is-the-sti-repository/)). Không tìm thấy skill có sẵn. Đề xuất viết một script nhỏ của dự án gọi trang tìm kiếm NTRS, rồi thêm vào `paper-lookup` hoặc tách thành skill riêng. Chưa kiểm NTRS có API công khai hay không.

## 5. Skill phân tích ngược video đối thủ (tìm thêm ngày 28/12)

Người dùng hỏi thêm về skill phân tích ngược (reverse engineer) video. Một agent đã đọc trang của 7 skill; trang thứ 8 (`kjagsadvisors/reverse-video`) báo lỗi 500.

**Luật dự án liên quan:** chưa được dùng yt-dlp hay tự động lấy dữ liệu YouTube. Vì vậy chỉ xét skill chạy được trên **file video ở máy**, do người dùng tự đưa vào.

| Skill | Làm gì | Chạy với file ở máy | Gửi dữ liệu ra ngoài, mất phí | Cài gì | Đề xuất |
|---|---|---|---|---|---|
| [dissect](https://github.com/0xpratzyy/dissect) (MIT, cập nhật 11/11/2026) | Tách video thành "bản thiết kế" theo từng khung: cảnh, nhịp, chữ, lời; chấm bản dựng của ta so với bản gốc, thang 100 | Có | Không, README ghi "Nothing is uploaded anywhere" | uv, ffmpeg, faster-whisper, opencv, librosa…, khoảng 600 MB | **Nên thử trước.** Hợp video dài: mặc định phân tích 10 phút đầu, hỏi trước khi làm video trên khoảng 20 phút |
| [reverse-engineer-video](https://github.com/dotslashsimran/simcraft) (MIT) | Tìm điểm cắt, chuyển động máy, móc 2 giây đầu; `compare.py` ghép bản của ta cạnh bản gốc | Có | Không ghi | python3, numpy; tùy chọn OpenCV, Whisper | **Nên thử**, chủ yếu cho phần so sánh cạnh nhau. Làm cho clip ngắn |
| [watch / claude-video](https://github.com/bradautomates/claude-video) | Xem khung và lời của video rồi trả lời câu hỏi | Có | Chế độ Gemini tải video lên Google; chế độ "local" thì không | ffmpeg, yt-dlp; tùy chọn WhisperX khoảng 1,5 GB | Dự bị. Chỉ dùng chế độ local. Chính tác giả ghi chính xác nhất với video dưới 10 phút |
| [claude-watch](https://github.com/alexlarcheveque/claude-watch) (MIT) | Phân tích móc mở đầu, giữ chân người xem | Có (chép file vào thư mục làm việc) | Video không có phụ đề thì gửi âm thanh cho ElevenLabs hoặc Groq, mất phí | yt-dlp, ffmpeg, Bash | Không. Cài thêm yt-dlp, chạy bằng Bash, không chạy thẳng trên Windows |
| [viral-video-teardown-remake](https://www.skills.sh/beatra-ai/beatra-skills/viral-video-teardown-remake) | Phân tích rồi làm lại video bằng AI | Có | **Tài khoản Beatra trả phí**, file tải lên Beatra | python3 | Không. Chỉ làm video dọc dưới 6 phút |
| [claude-youtube](https://cdn.jsdelivr.net/gh/AgriciDaniel/claude-youtube@main/README.md) (MIT, Beta) | 14 lệnh tư vấn kênh: audit, SEO, kịch bản, móc mở đầu, thumbnail | Không phân tích hình | Tùy chọn YouTube API, DataForSEO (trả phí), Gemini | Python | Không. Trùng `long-form-youtube` và `titles-and-thumbnails` |
| [youtube-video-analyst](https://skills.sh/shipshitdev/library/youtube-video-analyst) | Phân tích lời thoại: móc, giữ chân | Phải có bản lời thoại | Không ghi | Không ghi | Không. Có vẻ đã bị gỡ khỏi repo |

**Cách dùng đề xuất:**
1. Người dùng tự đưa vào máy 1–2 video đối thủ, ví dụ một tập Airspeed hoặc Found And Explained. Cách lấy file do người dùng chốt, vì luật cấm agent tự lấy.
2. Chạy `dissect` trên 10 phút đầu để lấy nhịp cắt, độ dài cảnh, chữ trên hình, chỗ đổi cảnh theo lời.
3. So các số đó với luật phong cách (mỗi cảnh một ý, ảnh tĩnh không quá 7 giây) và chỉnh luật.
4. Khi có bản dựng tập 1, dùng `compare.py` để ghép cạnh bản đối thủ cho người chấm mù.

**Trước khi cài:** cần người dùng cho phép, vì `dissect` kéo về khoảng 600 MB gói Python cùng một mô hình Whisper. Tôi sẽ đọc kiểm an toàn toàn bộ mã trước, như đã làm với 4 skill lấy ngày 25/12. Chưa kiểm: các skill này chạy được trên Windows hay không.

## 6. Tìm theo nhu cầu (28/12, 3 agent)

Chia việc làm một tập thành 13 nhu cầu, bỏ những phần đã có (kịch bản, tiêu đề, nhịp cắt, Blender, giọng Kokoro chạy trong máy, phụ đề tự sinh từ mốc thời gian từng từ). Agent chỉ đọc README và trang đăng ký skill, chưa đọc kiểm mã. Chưa cài gì.

**Kết quả chung:** phần lớn nhu cầu **không có skill sẵn phù hợp**. Thứ có sẵn là công cụ mã nguồn mở hoặc API, ta bọc lại thành script và skill của dự án.

| # | Nhu cầu | Có sẵn đáng dùng | Tự viết | Ghi chú |
|---|---|---|---|---|
| 1 | Tra báo cáo, phim lưu trữ | [mcp-osti](https://github.com/jsevarts/mcp-osti) (MIT, cho DOE); skill Commons trong [Wikipedia-AI-Skills](https://github.com/fuzheado/Wikipedia-AI-Skills) (MIT) | Script gọi NTRS (`POST https://ntrs.nasa.gov/api/citations/search`, [OpenAPI](https://ntrs.nasa.gov/api/openapi/)), images-api.nasa.gov, Commons (`extmetadata` cho giấy phép) | Chưa thấy skill cho NTRS, DTIC, NARA, DVIDS. DTIC chưa thấy API công khai. **API NARA và DVIDS cần khóa: NARA đòi gửi tên và email**, trái luật dự án nếu chưa được người dùng cho phép |
| 2 | Kiểm quyền, sổ bản quyền | Không có. Skill trong `documentary-montage-production` đã nêu nguyên tắc | Sổ bản quyền một dòng mỗi file: nguồn, mã lưu trữ, chữ "Use Restrictions" của NARA, LicenseShortName của Commons, ngày lấy, **cột người duyệt bắt buộc** | NARA tự ghi không quyết định bản quyền thay người dùng |
| 3 | Scan báo cáo: nhận chữ, tách hình, đổi sang vector | [pdf-mcp](https://github.com/jztan/pdf-mcp) (MIT, chạy trong máy, hỗ trợ Windows) | Chuỗi: OCRmyPDF + Tesseract → tách hình 300 DPI → lọc nhiễu → [vtracer](https://github.com/visioncortex/vtracer) (MIT) hoặc potrace (GPL) ra SVG | Tránh `vectortrace` (tải ảnh lên máy chủ ngoài). Script `pdf_ccitt_pages.py` hiện có làm được bước tách trang |
| 4 | Remotion, nét vẽ hiện dần, bản đồ | [remotion-dev/skills](https://github.com/remotion-dev/skills): skill chính thức, cập nhật 28/12/2026, 13 skill con | Nét vẽ bằng SVG `stroke-dashoffset` / `@remotion/paths`; bản đồ bằng d3-geo trên dữ liệu Natural Earth, không dùng Mapbox | **Repo không có file giấy phép**, và Remotion có giấy phép công ty riêng: phải kiểm điều khoản trước khi kiếm tiền. Manim, Motion Canvas không cần |
| 5 | Xử lý phim cũ (không phóng to bằng AI) | Không có skill phù hợp | Skill ffmpeg của dự án: `bwdif` khử sọc quét xen kẽ, `vidstab` chống rung, `fps` đổi 16/18/24 sang 30, `crop` 4:3 → 16:9, một bảng màu (LUT) chung, cắt khoảng byte (`webm_ranges.py`) | |
| 6 | Thumbnail | rembg (tách nền chạy trong máy, tải mô hình một lần) | Dựng thumbnail bằng Remotion still, kiểm chữ ở 640×360 | Các MCP bọc rembg ít người dùng, nên gọi thẳng rembg |
| 7 | Kiểm chất lượng tự động | [qc-video](https://github.com/ddfzhh/qc-video) (MIT, có `setup.ps1`) làm mẫu | Script ffmpeg: `ebur128`/`loudnorm` (−14 LUFS, đỉnh khoảng −1 dBTP), `blackdetect`, `freezedetect`, `silencedetect`, kiểm chớp sáng theo luật 3 lần mỗi giây | Chỉ là kiểm sàng lọc, không thay bài kiểm động kinh có chứng nhận |
| 8 | Phát âm cho Kokoro | [misaki](https://github.com/hexgrad/misaki) (Apache-2.0, chính là bộ đọc chữ của Kokoro): ghi đè `[Mach](/mɑːk/)` ngay trong lời | `pronunciation.json` cho Mach, F-102, X-15, NACA, Lockheed; script nghe thử mọi giọng với cùng một đoạn | Không cần dịch vụ trả phí |
| 9 | Lọc tiếng phim cũ, nhạc | Bộ lọc ffmpeg: chặn tiếng ù 50/60 Hz, `adeclick`, `afftdn` | Sổ bản quyền nhạc | Nhạc: ban nhạc Không quân Mỹ (music.af.mil ghi phạm vi công cộng), Sousa của ban nhạc Thủy quân lục chiến, YouTube Audio Library. Bản thu của người khác cho bài phạm vi công cộng vẫn có thể bị Content ID nhận |
| 10 | Phụ đề | WhisperX (BSD-2) để kiểm lệch | Script kiểm SRT: tối đa 42 ký tự mỗi dòng, 2 dòng, 17 ký tự mỗi giây | Phụ đề vẫn sinh từ mốc thời gian của Kokoro. Không dùng mô hình mặc định của ctc-forced-aligner (giấy phép phi thương mại) |
| 11 | Gói xuất bản, Content ID | `claude-youtube` chỉ để tham khảo cấu trúc (có đường yt-dlp, phải bỏ) | Mẫu mô tả: chương, danh sách nguồn, ghi công nhạc, ghi chú giọng đọc tổng hợp, câu miễn trừ; mẫu khiếu nại Content ID kèm mã NASA và trang điều khoản NASA | Bên nhận quyền có 30 ngày để trả lời. Giọng TTS không bắt chước người thật thì không bắt buộc gắn nhãn "altered content" (theo trang hỗ trợ của Google mà agent đọc qua kết quả tìm) |
| 12 | Kiểm sự thật kịch bản | [claude-skills-journalism](https://github.com/jamditis/claude-skills-journalism), chỉ lấy skill `fact-check-workflow` (MIT, 495 sao) | Bảng từng câu: câu, mốc giờ, nguồn gốc, kết luận | Không dùng Loki (bắt buộc khóa OpenAI và Serper). Một vài skill khác trong gói dùng yt-dlp, không cài |
| 13 | Phân tích ngược video đối thủ | `dissect`, `reverse-engineer-video` (mục 5) | | Chạy trên file người dùng đưa vào |

## 7. Việc cần làm, theo thứ tự

**Cần người dùng cho phép trước (cài gói hoặc gửi thông tin ra ngoài):**
- Cài `remotion-dev/skills` (sau khi kiểm giấy phép), `dissect`, `reverse-engineer-video`, skill `fact-check-workflow`.
- Cài công cụ: Tesseract, OCRmyPDF, vtracer, rembg, WhisperX.
- Xin khóa API NARA (phải gửi tên và email) và DVIDS (phải đăng ký tài khoản).

**Tự viết được ngay, không cần cài:**
1. `aviation-shot-look`: tách từ `ocean-shot-look` và mục 5 của luật phong cách.
2. Skill xử lý phim cũ bằng ffmpeg (nhu cầu 5).
3. Script tra NTRS, NASA Images, Commons kèm sổ bản quyền (nhu cầu 1–2). Các API này không cần khóa (NTRS và NASA Images: chưa kiểm chứng).
4. `pronunciation.json` cho Kokoro và script nghe thử giọng (nhu cầu 8).
5. Script kiểm chất lượng: âm thanh, khung đen, đứng hình, chớp sáng, phụ đề (nhu cầu 7, 10).
6. Mẫu gói xuất bản và mẫu khiếu nại Content ID (nhu cầu 11).

**Sau đó:** 4 loại cảnh mới trong studio (Claude Opus viết, Codex review), rồi `verify-aviation-studio`. Cuối cùng cập nhật bảng skill ở `HANDOFF.md` mục 7.

## 8. Cập nhật sau khi thử giọng (29/12/2026)

Các quyết định ở báo cáo 16 làm thay đổi danh sách trên:

| Thay đổi | Ảnh hưởng tới skill |
|---|---|
| Giọng có thể đổi sang Qwen3-TTS (mẫu 01), chạy trên Colab | Nhu cầu 8: cách ghi đè phát âm của misaki chỉ dùng được cho Kokoro. Thay bằng bảng **viết lại chữ trước khi đọc** (ví dụ `NACA` thành `N-A-C-A`), dùng được với mọi mô hình |
| Kokoro không còn cho mốc thời gian từng từ | Nhu cầu 10: WhisperX trở thành **bắt buộc**, chạy trên Colab. Không cần cài vào máy nhà |
| Người dùng đồng ý đưa lời đọc lên Colab | Cần skill mới **`colab-voice`**. Skill ghi lại cách làm đã chạy được ngày 29/12, cùng các lỗi đã gặp |
| Blender hầu như không cần | Không viết skill 3D cho kênh này |
| Tesseract đã được phép cài (`HANDOFF.md` mục 2) | Nhu cầu 3 chỉ còn phải xin phép OCRmyPDF và vtracer |

**Skill `colab-voice` gồm:**
- Nạp notebook qua Chrome bằng ô chọn file ẩn.
- Dùng terminal của Colab.
- Mỗi mô hình một môi trường uv riêng.
- Ghim torch 2.6 và cài `en_core_web_sm` cho Kokoro.
- Chrome chặn tải nhiều file liền nhau, nên chuyển file nhỏ bằng base64 và kiểm MD5.
- Lưu từng đoạn ngay sau khi tạo.
- Theo dõi phiên 12 giờ.

## 9. Lấy tư liệu NARA và DVIDS không cần khóa API (kiểm ngày 29/12/2026)

| Nguồn | Cách không cần khóa | Đã kiểm |
|---|---|---|
| NARA | Bộ dữ liệu National Archives Catalog trên AWS Open Data: bucket S3 công khai `nara-national-archives-catalog`, giấy phép US Government work, cập nhật 2 lần một năm | Đọc được không cần khóa. Thư mục `descriptions/record-groups/rg_342` (USAF) có 400 file, khoảng 0,94 GB; `rg_255` (NASA) có 400 file, khoảng 4,3 GB, bản cập nhật 30/09/2026. Mỗi bản ghi có `generalRecordsTypes` (có loại "Moving Images"), `useRestriction` và link file số `NARAprodstorage` công khai. [Trang dataset](https://registry.opendata.aws/nara-national-archives-catalog/) |
| NARA | Trang catalog.archives.gov xem bằng trình duyệt: người dùng tự tra, hoặc Claude tra bằng Chrome của người dùng | Trang là ứng dụng JavaScript; chưa thử tra bằng Chrome |
| NARA | Bản đã chép lên Wikimedia Commons | Tìm "National Archives and Records Administration" trong video Commons: 491 kết quả. Cách tìm này đếm thiếu |
| DVIDS | Bản đã chép lên Wikimedia Commons | Video Commons có nhắc tới dvidshub.net: 7.576 kết quả |
| DVIDS | Xem trang dvidshub.net bằng Chrome của người dùng | Gọi bằng curl bị chặn chống bot (mã 202). Tải bản HD có cần đăng nhập không: **chưa kiểm chứng** |
| Phim chính phủ nói chung | Bộ sưu tập FedFlix trên Internet Archive | 13.556 video. Phải kiểm nguồn gốc từng phim, và vẫn loại bản Periscope theo luật phong cách |

**Đề xuất:**
- Không xin khóa API.
- NARA: lọc dữ liệu AWS trên Colab. Đọc theo dòng, chỉ giữ bản ghi "Moving Images" có file số, không lưu cả bộ dữ liệu về máy nhà.
- DVIDS: phim chủ yếu là thời hiện đại, ít liên quan Chiến tranh Lạnh. Dùng bản trên Commons, cần thì xem dvidshub.net bằng Chrome.
- Việc đọc dữ liệu AWS vẫn tính là tải file, nên cần người dùng cho phép.

