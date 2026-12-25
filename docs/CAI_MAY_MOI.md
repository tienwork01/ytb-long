# Cài trên máy mới

Mã viết cho cả Linux và Windows 11, không cần WSL. **Chưa chạy thử trên Windows thật**; mới chạy trên Ubuntu, 8 luồng CPU, RAM 16 GB, GTX 1650 Ti 4 GB. Cần khoảng 5 GB cho thư viện và mô hình giọng, thêm chỗ cho phim: một tập khoảng 3 GB, khung hình 3D có thể lên hàng chục GB.

## 1. Phần mềm hệ thống

| Phần mềm | Phiên bản đã dùng | Bắt buộc |
|---|---|---|
| Node.js | 22.23 | Có |
| Python | 3.12 | Có, `uv` tự tải nếu máy chưa có |
| uv | 0.14 | Có |
| Blender | 5.3.1 | Chỉ khi vẽ cảnh 3D |
| Codex CLI | có đăng nhập | Để review chéo và vẽ tranh |

Không cần cài ffmpeg: dùng `npx remotion ffmpeg`.

Trên Windows, Blender cài ở `C:\Program Files\Blender Foundation\` được tự tìm thấy. Cài chỗ khác thì đặt biến môi trường `BLENDER` bằng đường dẫn đầy đủ tới `blender.exe`. Cài bằng winget cần bấm xác nhận quyền quản trị (UAC); khi không có người ngồi máy, dùng bản zip portable: tải `blender-5.3.1-windows-x64.zip` từ download.blender.org, đối chiếu SHA256 với file `blender-5.3.1.sha256` cùng thư mục, giải nén vào `%LOCALAPPDATA%\Programs\Blender`, rồi đặt `BLENDER` cho tài khoản người dùng. Máy Windows hiện tại cài theo cách này ngày 25/12/2026. Để thư mục dự án ở đường dẫn ngắn, như `C:\work\ytb-long`, và ngoài OneDrive.

## 2. Thư viện

```bash
cd studio
npm ci
uv sync
npx tsc --noEmit
cp -n sources/rights-base.json public/assets/rights.json
```

Trên Windows (PowerShell), thay dòng cuối bằng lệnh sau, chỉ chạy khi chưa có `rights.json`:

```powershell
Copy-Item sources/rights-base.json public/assets/rights.json
```

Lệnh này tạo sổ bản quyền của máy này. Bộ kiểm đánh trượt nếu sổ khai file không có trên máy, nên máy mới dùng bản gọn; bản đầy đủ của tập 1 và 2 là `sources/rights-og16-og22.json`.

Lần tạo giọng đầu tiên sẽ tải mô hình Kokoro-82M từ Hugging Face; lần dựng đầu tiên Remotion có thể tải trình duyệt riêng.

## 3. Thử cả dây chuyền

```bash
uv run python voice/synthesize.py --episode episodes/og22.json --scene 0-02
uv run python pipeline/render.py --episode og22 --scene 0-02
uv run python pipeline/verify_scenes.py --episode og22
```

Các lệnh `uv run python ...` giống nhau trên cả hai hệ. Muốn thử thêm khóa file: `uv run python pipeline/test_file_lock.py`.

Phải thấy `PASS 0-02`. Đã thử trên một bản clone sạch ngày 25/12/2026, cùng máy cũ; chưa thử trên máy khác. Phần vẽ 3D đã thử 4 khung `lone-tooth` trên bản sao mã, cũng ở máy cũ.

## 4. Skill

Có sẵn trong `.claude/skills/`, clone về là dùng: `verify-ocean-studio`, `ocean-shot-look`, `paper-lookup`, `evidence-lock`, `long-form-youtube`, `titles-and-thumbnails`, `humanizer`, `documentary-montage-production`, `sound-design-foley`, `motion-graphics-direction`, `editing-montage`, `cinematic-shot-direction`, `blender-core`, `blender-lighting-lookdev`, `blender-asset-qa`, `blender-animation`, `blender-camera-framing`.

Phải cài riêng, đọc nội dung trước khi cài:

| Skill | Nguồn |
|---|---|
| `remotion-best-practices` và các skill `remotion-*` | `remotion-dev/skills` |
| `coding-standards` | `willey-labs/agent-skills` |
| `ecc:video-editing`, `ecc:santa-method` | plugin `ecc` của Claude Code |
| `delegate-coding` | skill riêng của người dùng, chép từ máy cũ nếu cần |

## 5. Những thứ không có trong repo

| Thứ | Ở máy cũ | Khi nào cần |
|---|---|---|
| Phim đã xong | `studio/out/og16/ban-4.mp4`, `studio/out/og22/ban-4.mp4` | Để xem hoặc đăng |
| Tranh, clip, ảnh đã cắt | `studio/public/assets/` (1,2 GB) | Dựng lại tập 1, tập 2 |
| Tranh và clip gốc | `research/sources/og22/generated/`, `studio/sources/ai*/` | Làm bản 5 của tập 2 |
| Tư liệu quay gốc | `studio/sources/footage/`, `research/sources/*/media/` | Cắt lại tư liệu |
| Bài báo PDF, dữ liệu YouTube thô | `research/sources/`, `research/data/yt_*.json` | Tra lại nguồn; không đưa lên git vì bản quyền và điều khoản |

Tập 3 không cần các thứ này. Muốn dựng lại tập 1 hoặc tập 2 thì chép `studio/public/assets/` sang trước, bằng ổ cứng hoặc `rsync`. Thư mục đó mang theo `rights.json` đầy đủ, dùng thay bản gọn.
