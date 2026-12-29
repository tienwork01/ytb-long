"""Chạy các công cụ phụ trong tools/media mà không cần cài vào hệ thống.

    uv run python media_tools.py ocr IN.pdf OUT.pdf        # thêm lớp chữ cho bản scan
    uv run python media_tools.py trace IN.png OUT.svg      # đổi bản vẽ scan thành nét vector
    uv run python media_tools.py cutout IN.jpg OUT.png     # tách nền cho thumbnail

Tesseract nằm ở bin/tesseract (giải nén từ bộ cài UB Mannheim 5.4.0.20240606).
Không dùng Ghostscript: trang PDF được đọc bằng pypdfium2. Mô hình rembg (isnet-general-use) lưu ở models/.
"""
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
os.environ["PATH"] = str(HERE / "bin" / "tesseract") + os.pathsep + os.environ["PATH"]
os.environ.setdefault("U2NET_HOME", str(HERE / "models"))


def ocr(source, target):
    import ocrmypdf

    ocrmypdf.ocr(source, target, language="eng", rasterizer="pypdfium",
                 output_type="pdf", skip_text=True, deskew=True, progress_bar=False)


def trace(source, target):
    import vtracer

    vtracer.convert_file(source, target, vtracer.Config.bw())  # preset cho bản vẽ nét đen trắng


def cutout(source, target):
    from PIL import Image
    from rembg import new_session, remove

    # Không dùng mô hình mặc định bria-rmbg (giấy phép cấm thương mại). isnet-general-use: Apache 2.0.
    remove(Image.open(source), session=new_session("isnet-general-use")).save(target)


if __name__ == "__main__":
    {"ocr": ocr, "trace": trace, "cutout": cutout}[sys.argv[1]](sys.argv[2], sys.argv[3])
