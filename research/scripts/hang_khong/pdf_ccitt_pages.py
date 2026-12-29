"""Pull the CCITT-fax page scans out of an old NASA report PDF as TIFF files.

Standard library only. ffmpeg can then turn each TIFF into PNG.

    python -I pdf_ccitt_pages.py REPORT.pdf OUT_DIR
"""

import re
import struct
import sys
from pathlib import Path


def tiff_for(data: bytes, width: int, height: int, k: int, black_is_1: bool) -> bytes:
    compression = 4 if k < 0 else 3
    entries = [
        (256, 4, 1, width),  # ImageWidth
        (257, 4, 1, height),  # ImageLength
        (258, 3, 1, 1),  # BitsPerSample
        (259, 3, 1, compression),
        (262, 3, 1, 1 if black_is_1 else 0),  # Photometric
        (273, 4, 1, 0),  # StripOffsets, patched below
        (277, 3, 1, 1),  # SamplesPerPixel
        (278, 4, 1, height),  # RowsPerStrip
        (279, 4, 1, len(data)),  # StripByteCounts
    ]
    if compression == 3:
        entries.append((292, 4, 1, 0))  # T4Options
    ifd_size = 2 + 12 * len(entries) + 4
    data_offset = 8 + ifd_size
    out = bytearray(b"II*\x00" + struct.pack("<I", 8))
    out += struct.pack("<H", len(entries))
    for tag, typ, count, value in entries:
        if tag == 273:
            value = data_offset
        if typ == 3:
            out += struct.pack("<HHIHH", tag, typ, count, value, 0)
        else:
            out += struct.pack("<HHII", tag, typ, count, value)
    out += struct.pack("<I", 0)
    return bytes(out) + data


def main() -> None:
    pdf = Path(sys.argv[1]).read_bytes()
    out_dir = Path(sys.argv[2])
    out_dir.mkdir(parents=True, exist_ok=True)
    lengths = {
        m.group(1): int(m.group(2))
        for m in re.finditer(rb"(\d+) 0 obj\s*(\d+)\s*endobj", pdf)
    }
    count = 0
    for m in re.finditer(rb"(\d+) 0 obj\s*<<(.*?)>>\s*stream\r?\n", pdf, re.S):
        head = m.group(2)
        if b"/Image" not in head or b"CCITTFax" not in head:
            continue
        width = int(re.search(rb"/Width\s+(\d+)", head).group(1))
        height = int(re.search(rb"/Height\s+(\d+)", head).group(1))
        k_match = re.search(rb"/K\s+(-?\d+)", head)
        k = int(k_match.group(1)) if k_match else 0
        black_is_1 = bool(re.search(rb"/BlackIs1\s+true", head))
        length_match = re.search(rb"/Length\s+(\d+)(\s+0\s+R)?", head)
        length = int(length_match.group(1))
        if length_match.group(2):
            length = lengths[length_match.group(1)]
        start = m.end()
        data = pdf[start : start + length]
        count += 1
        name = out_dir / f"page_{count:02d}.tif"
        name.write_bytes(tiff_for(data, width, height, k, black_is_1))
        print(name.name, width, height, "K", k, "BlackIs1", black_is_1, len(data))
    print("pages", count)


if __name__ == "__main__":
    main()
