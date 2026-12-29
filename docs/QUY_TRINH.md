# Quy trình làm một tập

Luật đầy đủ ở `HANDOFF.md` mục 2, định dạng ở `studio/CONTRACT.md`. File này là thứ tự việc và chỗ phải dừng.

## Luật không được bỏ

1. Báo cáo cho người dùng bằng tiếng Việt có dấu. Lời đọc và chữ trong video là tiếng Anh Mỹ.
2. Không bịa số. Số nào lên hình cũng phải có trong `facts` kèm nguồn.
3. Hỏi người dùng trước khi: đăng video, dùng dịch vụ mất phí, tải file mới, cài gói mới.
4. Không soạn thư xin phép: chỉ dùng tư liệu đã có giấy phép sẵn.
5. Được tải video YouTube để nghiên cứu đối thủ (người dùng cho phép ngày 29/12/2026). Chỉ học nhịp và cấu trúc, không dùng lại hình hay lời của video gốc, không dùng cookie của trình duyệt.
6. Tranh, clip tạo bằng AI ghi ILLUSTRATION hoặc RECONSTRUCTION, không ghi "AI" trên hình. Giữ nguyên dấu Gemini, không xóa hay che. Khi đăng phải khai báo nội dung AI trong YouTube.
7. Bên dựng không sửa `studio/verify/`. Không nới sai số để qua kiểm.
8. Không báo "xong" khi chưa chấm mù **đúng bản cuối**. Đây là lỗi đã mắc ở tập 2.
9. Người dùng bảo chỉ làm một phần (ví dụ chỉ làm ảnh) thì dừng ở phần đó.

## Các bước

| Bước | Việc | Kết quả | Ai duyệt |
|---|---|---|---|
| 1 | Gom bằng chứng, mở nguồn gốc của từng số | `research/evidence/` | Codex kiểm chéo |
| 2 | Cặp tiêu đề và thumbnail, outline | `research/outlines/` | **Người dùng** |
| 3 | Kịch bản | `research/scripts/` | Codex, rồi **người dùng** |
| 4 | Bảng cảnh, danh sách hình cần có | `research/storyboards/` | Codex, rồi **người dùng** |
| 5 | Thumbnail, so trực tiếp với trang tìm kiếm YouTube | `studio/out/thumbnails/` | **Người dùng** |
| 6 | Tư liệu thật trước, tranh sau, Blender chỉ bù chỗ thiếu | `studio/public/assets/`, ghi vào `rights.json` | Người chấm độc lập |
| 7 | Dữ liệu cảnh và giọng đọc | `studio/episodes/<id>.json` | Bộ kiểm |
| 8 | Xem ảnh tĩnh mọi cảnh, sửa bố cục | `pipeline/preview_stills.py` | Tự xem |
| 9 | Dựng, kiểm, ghép | `studio/out/<id>/full.mp4` | Bộ kiểm |
| 10 | Hai người chấm mù mới (một Claude, một Codex) xem bản vừa ghép | `research/evidence/studio/` | Sửa rồi chấm lại |
| 11 | Báo cáo: điểm, lỗi còn lại, phần chưa kiểm | | **Người dùng chốt** |

## Lệnh, chạy trong `studio/`

```bash
uv run python voice/synthesize.py --episode episodes/ID.json --scene CANH
uv run python pipeline/episode_assets.py --episode ID --only FILE
uv run python pipeline/preview_stills.py --episode ID --scene CANH
uv run python pipeline/render.py --episode ID --scene CANH
uv run python pipeline/verify_scenes.py --episode ID
uv run python pipeline/ready_scenes.py --episode ID
uv run python pipeline/assemble.py --episode ID
```

`assemble.py` thành công thì không in gì. Bỏ `--scene` để làm cả tập. Cảnh 3D: theo skill `ocean-shot-look`, phải làm mẫu và duyệt trước.

## Giao việc cho agent

- Việc nhỏ tự làm. Tối đa 3 worker. Chỉ chạy song song khi đọc, hoặc khi mỗi bên sửa file riêng.
- Viết mã, thiết kế, bug khó: Claude Opus. Tìm kiếm, sửa vặt: Claude Sonnet. Review phải khác hãng với bên viết: Claude viết thì Codex review, và ngược lại.
- Brief ghi rõ: mục tiêu, file được sửa, cách kiểm chứng.
- Tự đọc diff và chạy lại kiểm tra, không tin báo cáo của worker.
- Lệnh review bằng Codex (chỉ đọc):

  ```bash
  codex exec --skip-git-repo-check -s read-only -C THU_MUC -m gpt-6.2-sol -c model_reasoning_effort=high -i s0.jpg -o KET_QUA.md 'đề bài' < /dev/null
  ```

## Kinh nghiệm từ hai tập đầu

- Mở đầu bằng hình chuyển động, đừng giữ ảnh tĩnh 7 giây.
- Không dùng một hình quá hai lần. Hình lặp là mục bị trừ điểm nhiều nhất ở cả hai tập.
- Biểu đồ phải có hình ngay khung đầu; số đặt sát thanh của nó; số chỉ hiện khi hình đã đạt đúng cỡ.
- Tranh vẽ: đếm chiều dài cá theo chiều cao người trước khi nhận. Hay sai nhất là cá voi quá nhỏ, tấm sừng thành răng, máy móc không thể hoạt động.
- Sửa JSON của cảnh trước. Sửa `studio/src/` làm mọi cảnh thành cũ, phải dựng lại hết.
- Ghép xong thì đo đỉnh âm thanh cả phim, giữ dưới khoảng −1,5 dBFS.
- Cảnh kết và lời hẹn tập sau cần ít nhất hai hình.

## Tập 3

Theo lời hẹn cuối tập 2, tập 3 là **OG18**: con cá nhà táng đâm chìm tàu Essex. Outline ở `research/outlines/OG18_moby_dick.md`, **người dùng chưa duyệt**. Việc đầu tiên:

1. Mở nguồn gốc cho chiều dài tàu Essex 87 ft; hiện số này chưa có nguồn chính.
2. Đối chiếu outline với lời hẹn cuối tập 2: "A survivor said it was about eighty-five feet long. Could a sperm whale really get that big?"
3. Xin người dùng duyệt outline, rồi mới viết kịch bản.

4. Nhờ Codex bổ sung hình tàu (`ship`) và cá nhà táng (`sperm-whale`) vào `studio/verify/`, kèm `CONTRACT.md`. Phía dựng hình đã có, nhưng bộ kiểm chưa biết hình tàu nên đang đánh trượt cảnh thử `og18`.

`studio/episodes/og18.json` hiện chỉ là một cảnh thử kỹ thuật, không phải nội dung tập 3.
