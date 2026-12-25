# Ocean Giants

Đọc `HANDOFF.md` ở thư mục này trước khi làm: trạng thái, việc tiếp theo, công nghệ, skill, luật. Sau mỗi buổi làm, cập nhật mục 3 và mục 4 của file đó.

Quy trình và luật từng bước: `docs/QUY_TRINH.md`. Khi skill trái với luật dự án thì theo luật dự án.

## Orca worker

Bảng này do người dùng chỉ định. Khi tạo Orca worker luôn truyền `--model` và `--effort`:

| Việc | Agent | Model | Effort |
|---|---|---|---|
| Viết code, thiết kế, bug khó | `claude` | `claude-opus-5-6` | `high` |
| Tìm kiếm, đọc code, sửa lặt vặt | `claude` | `claude-sonnet-5-6` | `medium` |
| Review bài do Claude viết | `codex` | `gpt-6.2-sol` | `high` |
| Review bài do Codex viết | `claude` | `claude-opus-5-6` | `high` |

- Việc nhỏ tự làm, không tạo worker. Tối đa 3 worker.
- Chỉ chạy song song khi đọc, hoặc khi mỗi worker sửa file riêng trong worktree riêng.
- Brief phải ghi: mục tiêu, file được sửa, cách kiểm chứng.
- Tự đọc diff và chạy lại test trước khi báo xong, không chỉ tin báo cáo của worker.
- Sửa bug: tái hiện lỗi trước, sửa sau, báo kèm bằng chứng trước và sau. Không kiểm chứng được thì ghi rõ "chưa kiểm chứng", không báo là xong.
