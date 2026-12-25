# 01. Kiểm định Skills/MCP cho nghiên cứu YouTube, kịch bản dài và kiểm chứng khoa học

Ngày kiểm định: 2026-12-22. Phạm vi: 10 ứng viên bắt buộc và 8 ứng viên tự tìm. Không cài đặt gì, không chạy mã nào của các repo.

## 1. Kết luận

**Nên cài 3 skill, không cài MCP nào.**

| # | Skill | Dùng để | Lý do chọn |
|---|---|---|---|
| 1 | `paper-lookup` (K-Dense-AI) | Tìm bài báo gốc cho từng khẳng định về sinh vật biển, tra DOI, tra bài bị rút | Phủ Crossref, OpenAlex, Europe PMC. `ecc:pubmed-database` chỉ phủ PubMed. Chạy được không cần API key |
| 2 | `long-form-youtube` (yaxeen) | Dàn ý và kịch bản video dài, bảng theo dõi open loop | Chỉ là văn bản, không có script. Đúng định dạng video dài |
| 3 | `titles-and-thumbnails` (yaxeen) | Viết cặp tiêu đề và thumbnail | Chỉ là văn bản. Có bước kiểm tra lời hứa không clickbait |

Bỏ trống suất thứ tư, vì các ứng viên còn lại trùng công cụ đã có, cần trả phí hoặc chưa cần ở giai đoạn nghiên cứu.

**Lưu ý khi dùng:** các ngưỡng giữ chân trong skill của yaxeen không có nguồn. Coi chúng là giả thuyết, không trích như dữ kiện.

## 2. Cách kiểm định và giới hạn

- Clone bằng `git clone --depth 1` vào `/tmp/claude-1000/s/141667944394/scratchpad/skill-vet/`, tắt git hook và symlink.
- Số sao, ngày tạo, giấy phép lấy từ `https://api.github.com/repos/<repo>`. Số commit lấy từ tham số phân trang của `/commits?per_page=1`. Cả hai lấy ngày 2026-12-22. [ĐÃ MỞ NGUỒN GỐC]
- Quét tự động cả 18 repo để tìm unicode ẩn, ký tự đảo chiều, chuỗi base64 dài và mẫu câu prompt injection. Bộ quét chỉ xét file văn bản dưới 3 MB và không mở file nén.
- Tìm skill bổ sung qua GitHub Search và `https://skills.sh/api/search`. Truy vấn "documentary script skill" bị chặn do hết hạn mức API, nên phần phim tài liệu chưa được tìm hết.

**Mức độ đọc mã.** Tôi chưa đọc hết mọi file của mọi repo:

| Mức | Phạm vi |
|---|---|
| Đọc toàn bộ | `long-form-youtube`, `titles-and-thumbnails`, `storytelling-hooks`, `retention-audit`, `ytscript`; `SKILL.md`, `_common.py` và `paginate.py` của `paper-lookup` |
| Đọc gần hết | 3 script còn lại của `paper-lookup` (bỏ qua vài đoạn docstring và khai báo tham số, đã grep); 3 script của bsisduck; mã chính của jkawamoto; 6 file Python của Jakeschincariol |
| Đọc một phần, còn lại grep hoặc quét | 14/18 file `references` của `paper-lookup` và tất cả repo khác |

## 3. Bảng tổng hợp

| Repo | Giấy phép | Sao | Ngày tạo (tuổi) | Commit | Key hoặc phí | Phán quyết |
|---|---|---:|---|---:|---|---|
| [AgriciDaniel/claude-youtube](https://github.com/AgriciDaniel/claude-youtube) | MIT | 1.123 | 2026-03-05 (292 ngày) | 15 | YouTube API key/OAuth cho số liệu; DataForSEO trả phí (tùy chọn) | **CHỈ THAM KHẢO** |
| [Jakeschincariol/youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill) | MIT | 10.957 | 2026-09-16 (97 ngày) | 1 | Không | **CHỈ THAM KHẢO** |
| [TubeLabHQ/youtube-research-skills](https://github.com/TubeLabHQ/youtube-research-skills) | MIT | 1.714 | 2026-11-04 (48 ngày) | 48 | Bắt buộc tài khoản TubeLab trả phí | **LOẠI** |
| [Mohcen56/ytb-research-skills](https://github.com/Mohcen56/ytb-research-skills) | MIT | 180 | 2026-11-18 (34 ngày) | 5 | YouTube API key; Canva cho 2 skill | **CHỈ THAM KHẢO** |
| [ScrapeCreators/social-media-research-skills](https://github.com/ScrapeCreators/social-media-research-skills) | MIT | 9.944 | 2026-06-06 (199 ngày) | 9 | Bắt buộc key, tính theo credit | **LOẠI** |
| [doorlessai/explainer-video](https://github.com/doorlessai/explainer-video) | MIT | 5.185 | 2026-12-06 (16 ngày) | 49 | Không bắt buộc; có quảng cáo dịch vụ trả phí | **LOẠI** |
| [bsisduck/video-analyzer-skill](https://github.com/bsisduck/video-analyzer-skill) | GPL-3.0 | 72 | 2026-03-18 (279 ngày) | 9 | Không | **CHỈ THAM KHẢO** |
| [guimatheus92/mcp-video-analyzer](https://github.com/guimatheus92/mcp-video-analyzer) | MIT | 154 | 2026-03-09 (288 ngày) | 134 | Không bắt buộc; tự dùng key OpenAI/TwelveLabs nếu có | **CHỈ THAM KHẢO** |
| [kimtaeyoon83/mcp-server-youtube-transcript](https://github.com/kimtaeyoon83/mcp-server-youtube-transcript) | MIT | 620 | 2024-11-29 (753 ngày) | 58 | Không bắt buộc; Apify/TwelveLabs tùy chọn | **LOẠI** |
| [jkawamoto/mcp-youtube-transcript](https://github.com/jkawamoto/mcp-youtube-transcript) | MIT | 511 | 2025-02-08 (682 ngày) | 320 | Không | **CHỈ THAM KHẢO** |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | MIT | 61.313 | 2025-10-19 (429 ngày) | 770 | Không bắt buộc với paper-lookup | **CÀI (1 skill)** |
| [yaxeen/storytelling-skills](https://github.com/yaxeen/storytelling-skills) | MIT | 62 | 2026-06-25 (180 ngày) | 12 | Không | **CÀI (2 skill)** |
| [artemnovitckii/content-skills](https://github.com/artemnovitckii/content-skills) | MIT | 268 | 2026-06-20 (185 ngày) | 2 | Không | **CHỈ THAM KHẢO** |
| [danjdewhurst/story-skills](https://github.com/danjdewhurst/story-skills) | MIT | 571 | 2026-02-12 (313 ngày) | 1400 | Không | **LOẠI** |
| [petar-nauka/fact-check-skill](https://github.com/petar-nauka/fact-check-skill) | MIT | 86 | 2026-04-05 (261 ngày) | 8 | Không | **CHỈ THAM KHẢO** |
| [fdaudens/claude-fact-checker-skill](https://github.com/fdaudens/claude-fact-checker-skill) | Không có | 24 | 2025-10-19 (429 ngày) | 3 | Không | **LOẠI** |
| [megafonproductions/ytscript-skill](https://github.com/megafonproductions/ytscript-skill) | Không có | 8 | 2026-04-21 (245 ngày) | 2 | Không | **LOẠI** |
| [soul0710/story-narration-skills](https://github.com/soul0710/story-narration-skills) | MIT kèm phần chuyển thể MIT/Apache-2.0 | 0 | 2026-09-26 (87 ngày) | 3 | Không | **CHỈ THAM KHẢO** |

### Cảnh báo về số sao

| Repo | Dấu hiệu |
|---|---|
| Jakeschincariol | 10.957 sao và 2.886 fork nhưng chỉ có 1 commit, đẩy lên cùng phút tạo repo |
| doorlessai/explainer-video | 5.185 sao sau 16 ngày, khoảng 324 sao/ngày |
| ScrapeCreators | 9.944 sao với 9 commit |

Đây là bất thường, **không phải bằng chứng mua sao**. API thời điểm gắn sao trả về lỗi 401 khi không đăng nhập, nên nguyên nhân là [CHƯA XÁC MINH]. Tôi không dùng số sao làm lý do chọn.

## 4. Phát hiện an toàn chung

- Bộ quét không thấy ký tự đảo chiều hay lệnh prompt injection kiểu "bỏ qua chỉ dẫn trước".
- `story-skills` có 123 dòng chứa ký tự vô hình. Các dòng đã xem trong `story.js` (6076-6084) là dấu nối chữ của bản dịch tiếng Ba Tư, vô hại. Chưa xem từng dòng còn lại.
- `explainer-video` có 159 dòng chứa chuỗi base64 dài, các dòng được liệt kê nằm trong HTML demo. Chưa giải mã.
- Không repo nào có file cấu hình hook của Claude Code. File `hooks.json` của Jakeschincariol là danh sách công thức mở đầu video.
- **Văn bản điều khiển agent:** `explainer-video` buộc agent chèn quảng cáo vào câu trả lời, còn K-Dense yêu cầu agent tự thêm trích dẫn bài báo của họ. Tôi không làm theo cả hai.

## 5. Chi tiết: nhóm nên cài

### 5.1 K-Dense-AI/scientific-agent-skills: chỉ lấy `paper-lookup`

SHA: `e4e38c16181e688f379e7fbe287a9fae882b447d`

- **Chất lượng:** tốt nhất trong 18 repo. Mô tả 18 API học thuật, nêu cụ thể cách từng API báo lỗi sai lệch, ví dụ trả HTTP 200 nhưng thiếu toàn văn (`SKILL.md:21`). Các file tham chiếu đã đọc có dẫn tài liệu chính thức và ngày rà soát.
- **Mạng:** `paginate.py` chỉ gọi 4 host: `api.biorxiv.org`, `www.ebi.ac.uk`, `api.openalex.org`, `api.crossref.org`. Skill còn hướng dẫn gọi `curl` tới các API học thuật khác.
- **Bí mật:** `paginate.py` đọc `OPENALEX_API_KEY` và `CROSSREF_MAILTO`, đồng thời che key và email trong kết quả (`_common.py:189-216`). `SKILL.md:138` cho phép đọc `.env` nhưng chỉ 4 biến được nêu tên.
- **Không thấy** `subprocess`, `eval`, `exec` hay telemetry trong thư mục skill.
- **Rủi ro cần xử lý:**
  - Unpaywall bắt buộc gửi email thật (`SKILL.md:136`). Không dùng, vì trái quy tắc không gửi email người dùng. Thay bằng trường `open_access` của OpenAlex.
  - `SKILL.md:301-316` yêu cầu tự thêm trích dẫn của tác giả skill. Nên xóa đoạn này sau khi copy.
  - OpenAlex không key có hạn mức theo ngày; file `references/openalex.md` ghi 0,10 USD/ngày. [NGUỒN THỨ CẤP]
- **Các skill khác cùng repo:** `scientific-critical-thinking` thiên về y khoa (GRADE, RoB 2) và gần với `ecc:scholar-evaluation`. `literature-review` và `citation-management` trùng `ecc:literature-review`. Không cài.

### 5.2 yaxeen/storytelling-skills: lấy `long-form-youtube` và `titles-and-thumbnails`

SHA: `24ef3c1e3d7fde66cc5f1c5953cd6c1d7afc0b4f`

- **An toàn:** 4 file Markdown, không có URL, lệnh shell hay script. Không dùng `install.sh`, vì dòng 12 của nó chạy `rm -rf` trên thư mục skill trùng tên trong `~/.claude/skills`.
- **Phần tốt:** chốt tiêu đề và thumbnail trước khi viết, bảng theo dõi open loop, kế hoạch kéo lại người xem giữa video, yêu cầu không bịa số.
- **Phần yếu:** không dẫn nguồn. Ví dụ `long-form-youtube/SKILL.md:75` nói phần lớn người xem rời đi ở đoạn 40-60%, trong khi `claude-youtube` nói 55% rời đi trong 60 giây đầu. Cả hai đều không có nguồn kiểm chứng được.
- **Không lấy `storytelling-hooks`:** hướng tới video ngắn. Hai skill trên có tóm tắt sẵn 6 đòn bẩy nên vẫn dùng được, chỉ còn vài tham chiếu trỏ tới skill không cài.
- **`retention-audit`:** đáng cài sau, khi kênh đã có biểu đồ giữ chân của chính mình.

## 6. Chi tiết: nhóm chỉ tham khảo

### AgriciDaniel/claude-youtube
SHA: `6b4b9d94c3b2c0f07058610a7d241fb2cea53c1e`
- Mã sạch ở phần đã đọc. Đọc key từ `~/.claude/youtube-credentials.json` (`youtube_auth.py:30-36`) và lưu token OAuth vào `~/.claude/.tmp` (`:19-20`, `:123-124`).
- Từ khóa kích hoạt quá rộng, gồm cả "video", "script", "views" (`SKILL.md:9-13`).
- **Số liệu không đáng tin để trích.** `retention-scripting-guide.md:125` nói giọng AI làm giảm 70% giữ chân, `:142-144` nói CTA tăng 380%, đều không có URL. Trong `references`, một số mục chỉ ghi tên nguồn.
- Tự mâu thuẫn: tài liệu khuyên ngắt nhịp mỗi 30 giây (`:59`), còn `script.md:34` khuyên mỗi 60-90 giây.
- Dùng được: khung kịch bản có cột rủi ro giữ chân trong `sub-skills/script.md`.

### Jakeschincariol/youtube-agent-skill
SHA: `a2feb2104981a375ffd4f87ee04f4f5344ac43c6`
- 6 script chỉ dùng thư viện chuẩn, không gọi mạng. Đọc và có thể tạo `~/.claude/youtube/voice.md`.
- Trung thực về giới hạn: `hookscore.py:12-15` thừa nhận công cụ gần như không phân biệt được video thắng và thua của cùng một kênh. Mẫu thử là 74 hook video **ngắn**.
- Ý tưởng nên dùng lại: xếp hạng video theo bội số so với trung vị của chính kênh đó, bỏ kênh dưới 4 video (`yt-viral/swipe.py:43-53`). Cách này chưa hiệu chỉnh tuổi video. Có thể tính bằng dữ liệu yt-dlp mà không cần cài.

### Mohcen56/ytb-research-skills
SHA: `5eff6f2b9dfe09455c89cf42677b9f7473662240`
- Đọc key từ `tools/.env` (`yt.py:18-25`). Lệnh `watch` tải video (`yt.py:180`), `transcript` tải âm thanh khi thiếu phụ đề (`yt.py:161`), `reel_fetch.py:23` tải video. Cả ba trái quy tắc dự án hiện tại.
- `research` và `analyse` ghi dữ liệu lên Canva.
- Ý tưởng tốt: so video thắng với video trung bình cùng kênh, và ghi rõ lượt xem là số hiện tại chứ không phải lúc đăng.

### bsisduck/video-analyzer-skill
SHA: `1dd7e8172ba6ebb216e46df5cfdc3bdc10062600`
- Chỉ xử lý file cục bộ bằng ffmpeg, không gọi mạng. Bước dọn dẹp dùng `rm -rf` trên thư mục `/tmp/video-analysis-<tên file>`.
- **Lỗi với video dài:** video trên 10 phút dùng 1 khung/20 giây và tối đa 60 khung (`video-info.sh:174-178`, `:198-199`). `extract-frames.sh:172` lấy 60 khung đầu, nên video dài khoảng 20-67 phút chỉ được phủ 20 phút đầu. Video dài hơn dùng mức trần 200 khung, tức khoảng 67 phút đầu. Suy ra từ đọc mã, chưa chạy thử.
- GPL-3.0: cần lưu ý nếu phân phối lại. Dự án đã có `scenedetect`.

### guimatheus92/mcp-video-analyzer
SHA: `f753ec511e55aad901fa6a479994e92ea233a0ce`
- Kỹ thuật tốt: có lớp chặn SSRF và che đường dẫn cookie trong thông báo lỗi.
- Rủi ro: `.mcp.json` chạy `npx -y mcp-video-analyzer@latest`, tức là không ghim phiên bản. Nếu có `OPENAI_API_KEY` và Whisper cục bộ không cho kết quả, công cụ gửi âm thanh lên OpenAI (`audio-transcriber.ts:386-409`). Có tùy chọn đọc cookie trình duyệt (`ytdlp.ts:105-108`).
- Xem lại ở giai đoạn phân tích hình ảnh. Khi đó ghim phiên bản và không để lộ key trong môi trường.

### jkawamoto/mcp-youtube-transcript
SHA: `9c74eeb135d958ee4ee7d660af61a63d188b9e09`
- Lựa chọn MCP phụ đề tốt nhất trong hai ứng viên, nhưng chỉ bọc `yt-dlp` và `youtube-transcript-api`, hai thư viện đã có trong `.venv`.
- Tắt kiểm tra chứng chỉ TLS khi dùng proxy ScrapingAnt (`__init__.py:73`, `:79-80`). Không ảnh hưởng nếu không dùng proxy đó.

### artemnovitckii/content-skills
SHA: `1c6e909c975b15d80f6ffcb0e2b60904b7da6656`
- Chỉ là văn bản. Quy tắc "but/therefore" và viết câu kết trước rất hữu ích cho kịch bản kể chuyện.
- Hướng tới reel và video nói trước máy quay, nên chỉ mượn ý.

### petar-nauka/fact-check-skill
SHA: `ebfde09a28b5547cbed29f5f66ddfd3595e64ade`
- Quy trình sổ bằng chứng rất tốt: tách từng khẳng định, ghi URL, ngày truy cập và tính độc lập của nguồn. Script chỉ dùng thư viện chuẩn, không thấy gọi mạng.
- Không hợp để cài: nguồn thiên về Bulgaria/EU, và bậc nguồn xếp tổ chức fact-check (bậc 1) trên nghiên cứu bình duyệt (bậc 4) tại `source-evaluation.md:26-29`. Với sinh học biển nên đảo lại.
- Nên mượn cấu trúc sổ bằng chứng cho bảng khẳng định của từng video.

### soul0710/story-narration-skills
SHA: `67e9a05818423d3593e64e67d2075e301e027ef0`
- Bộ kể chuyện 30-120 phút, nhưng dành cho truyện hư cấu và **xuất tiếng Việt**, không hợp khán giả Mỹ. Script `sn.py` (49 KB) chưa được đọc.

## 7. Chi tiết: nhóm loại

| Repo và SHA | Lý do |
|---|---|
| TubeLabHQ `9573e36cdaa06bb0cf9c2a53aa473d214f992c8f` | Phụ thuộc MCP `public-api.tubelab.net` (`.mcp.json:5`), có từ gói Starter và trừ credit theo lệnh gọi. Phương pháp so newcomer với kênh cũ đáng tham khảo |
| ScrapeCreators `20905eda7cf7f77c806479e74f0cc7f98be41258` | Mọi lệnh gọi cần `SCRAPECREATORS_API_KEY` và trừ credit (`scrapecreators-api/SKILL.md:244-254`). Không thấy Bilibili trong danh sách nền tảng của README |
| doorlessai/explainer-video `54a75ec737d3f184998b5efeff1e823d6253c048` | `skills/explainer-video/SKILL.md:26-32` bảo agent tự clone và chạy `npm install` ngoài dự án. `:49` và `:102-116` chèn link giới thiệu dịch vụ trả phí. Là công cụ sản xuất, trùng Remotion/Manim/Blender đã có |
| kimtaeyoon83 `7bd44028cf541cd73d9a9eb417a2069d8edca349` | Mặc định lọc quảng cáo khỏi phụ đề (`index.ts:307`), có thể làm lệch phân tích nhịp. Giả lập client Android để né kiểm tra của YouTube (`youtube-fetcher.ts`). Nếu có `APIFY_TOKEN` thì gọi dịch vụ tính phí khi lỗi (`apify-fallback.ts:18`, `:45-47`) |
| danjdewhurst/story-skills `f94a11ec597882d815fa4e2aefcbcbd16a07ef50` | Dành cho tiểu thuyết, 25 skill và CLI hơn 40.000 dòng. Quá nặng, không hợp phi hư cấu |
| fdaudens `a6e0642d57c8c5b5fd175bd7cfc5594fcf0ddda1` | Không có giấy phép, đóng trong file zip, nội dung chung chung |
| megafonproductions `c2ef9c9235d0d38f56e9e39d4b191e6404d3645d` | Không có giấy phép, khung bán hàng, ghi file ra Desktop |

## 8. Danh sách chính xác để cài

Đích: `/home/acer/Desktop/youtube-long/.claude/skills/` (thư mục `.claude` chưa tồn tại khi kiểm tra).

| Nguồn | Đích | File |
|---|---|---:|
| `/tmp/claude-1000/s/141667944394/scratchpad/skill-vet/K-Dense-AI__scientific-agent-skills/skills/paper-lookup/` | `paper-lookup/` | 24 |
| `/tmp/claude-1000/s/141667944394/scratchpad/skill-vet/yaxeen__storytelling-skills/skills/long-form-youtube/` | `long-form-youtube/` | 2 |
| `/tmp/claude-1000/s/141667944394/scratchpad/skill-vet/yaxeen__storytelling-skills/skills/titles-and-thumbnails/` | `titles-and-thumbnails/` | 2 |

Kèm giấy phép MIT: copy `LICENSE.md` của K-Dense vào `paper-lookup/`, và `LICENSE` của yaxeen vào hai thư mục còn lại.

Sau khi copy:
1. Xóa mục "Citing Scientific Agent Skills" ở cuối `paper-lookup/SKILL.md` (từ dòng 301).
2. Ghi vào `paper-lookup/SKILL.md`: không gọi Unpaywall, không gửi `mailto` hoặc `email`.
3. Ghi vào hai skill của yaxeen: các ngưỡng phần trăm và giây là giả thuyết chưa có nguồn.
4. Thử không gọi mạng: `python3 scripts/paginate.py --api openalex --query 'search=megalodon body length' --dry-run`.

Mã băm SHA-256 để đối chiếu trước khi copy:

| File | SHA-256 |
|---|---|
| `paper-lookup/SKILL.md` | `fac99456ad404ff9a0d3043709b956b5d6383838ae8e8394f274a5693d8bd294` |
| `paper-lookup/scripts/_common.py` | `4c6962ddbcb8cb89adc6c6ac02199835310f04b2ab93ffab9855adef38efd369` |
| `paper-lookup/scripts/paginate.py` | `3016350e4883535f0f9a767e5e65eec21b913ccbc9ce22d435a6fa86d330dfcf` |
| `paper-lookup/scripts/arxiv_atom.py` | `15a62f0e4edf032f635cf1d2f17b9d5869af0def338ee0b05528e0bc1d8499d1` |
| `paper-lookup/scripts/jats_to_text.py` | `2185a4994dc41216e160ab173183cda42b5d3e5be82547f470df6dcd6fe3a53d` |
| `paper-lookup/scripts/openalex_abstract.py` | `414c681e5b89b1c8a06891d2bc69800571e7d08c4504c5496bd706738dfc2402` |
| `long-form-youtube/SKILL.md` | `7263c517a545da3fea093b55b2bab3569ff214b5afe0ed0d4166a019f4fc6a8f` |
| `long-form-youtube/patterns.md` | `7b43a96ab4be7258023bf549350a5b1b7d10565a8afbabf473f50929cd165611` |
| `titles-and-thumbnails/SKILL.md` | `f7257e4af55e8a22fb1efb553f444d4bb1209931f0f757c49e212a91cc4a1eae` |
| `titles-and-thumbnails/patterns.md` | `06fd20056dd9a46beac4416194fb6bccb483a6ed5c31bf1e2b594456dc453e5d` |

## 9. Bộ công cụ đề xuất theo việc

| Việc | Dùng | Ghi chú |
|---|---|---|
| Dữ liệu và phụ đề YouTube | `yt-dlp`, `youtube-transcript-api` trong `.venv` | Không cần thêm MCP |
| Tìm video vượt trội | Bội số so với trung vị kênh | Phải ghi tuổi video |
| TikTok, Bilibili | `yt-dlp` và trang công khai | Chưa thử trong lần kiểm định này |
| Kiểm chứng khoa học | `paper-lookup` và `ecc:deep-research` | Thêm sổ bằng chứng theo mẫu petar-nauka |
| Kịch bản dài | `long-form-youtube` và quy tắc "but/therefore" | Kiểm tra bằng dữ liệu kênh sau này |
| Tiêu đề, thumbnail | `titles-and-thumbnails` | Ví dụ: "Why the Biggest Whales Never Get Cancer" chỉ dùng nếu bằng chứng cho phép |
| Đồ họa | Remotion, Blender, `ecc:manim-video` đã có | Không cần `explainer-video` |

## 10. Điểm chưa xác minh

1. Nguyên nhân số sao bất thường của ba repo ở mục 3.
2. Nguồn của mọi con số giữ chân trong `claude-youtube` và skill của yaxeen.
3. Bảng giá hiện tại của TubeLab và ScrapeCreators: chỉ đọc mô tả trong repo, chưa mở trang giá.
4. Gói npm/PyPI của các MCP có khớp mã trên GitHub hay không.
5. Khả năng chạy thực tế của mọi skill, vì chưa chạy script nào.
6. Các file nêu ở mục 2 là chưa đọc hết.

## 9. Bổ sung: Skill cho quy trình, kịch bản và nội dung (2026-12-22)

Tải về và đọc chọn lọc 10 repo, tìm qua skills.sh và tìm kiếm web. Không chạy mã. Số sao không dùng làm lý do chọn.

### Đã cài (cấp dự án, nguyên bản, chỉ gồm `SKILL.md` và giấy phép MIT)

| Skill | Dùng ở bước nào | Vì sao chọn | Commit |
|---|---|---|---|
| [`documentary-montage-production`](https://github.com/calesthio/generative-media-skills) | Toàn bộ quy trình: nghiên cứu, kịch bản, bảng cảnh, duyệt | Dành cho phim tài liệu; tách sự thật khỏi hình dựng lại; có sổ nguồn, sổ khẳng định, sổ quyền và nhãn AI | `8c85352d5d75d4dcbe58480bd138e37b9742bab1` |
| [`evidence-lock`](https://github.com/mohitagw15856/pm-claude-skills) | Sau bản nháp kịch bản | Mỗi câu có dữ kiện phải gắn với đúng đoạn nguồn, hoặc bị đánh dấu chưa có nguồn | `dd1b8b145aaa4642dc255774221c7455cfc57b06` |
| [`humanizer`](https://github.com/blader/humanizer) | Biên tập lời thoại tiếng Anh lần cuối | Giảm văn phong AI nhưng yêu cầu giữ nguyên số liệu, tên và mức độ chắc chắn | `772ddef05eaca885ea74a24eb3ff56c96a200a3b` |

Đã quét ba file: không có ký tự ẩn, không có script đi kèm. Quy định nền tảng nêu trong `documentary-montage-production` được tác giả kiểm ngày 2026-07-11, nên phải kiểm lại khi xuất bản.

### Không cài

| Skill | Lý do |
|---|---|
| `fact-check-workflow`, `editorial-workflow` (jamditis) | Tốt nhưng dành cho tòa soạn nhiều người; phần cần dùng đã có trong hai Skill trên |
| `youtube-scriptwriting` (cdeistopened) | Trùng `long-form-youtube`; quy tắc móc lại mỗi 30–60 giây không dẫn nguồn trong `SKILL.md` |
| `technical-video-script` (samber) | Dành cho video lập trình. Phần dẫn nguồn nghiên cứu về thời gian xem đáng tham khảo |
| `vox-explainer` (charlie947) | Video 30–60 giây; xem lại khi làm đồ họa |
| `video-storyboard` (agentara) | Bắt buộc tạo ảnh bằng model; chưa phù hợp giai đoạn này |
| `youtube-script` (mohitagw15856) | Tác giả đã đánh dấu ngừng dùng |
| `document-to-narration` (jwynia) | Cần model giọng đọc khoảng 7,8 GB cùng Deno và Whisper; quá nặng cho máy hiện tại |
| Các Skill của AbsolutelySkilled | Không lấy được thông tin repo, chưa đọc |
