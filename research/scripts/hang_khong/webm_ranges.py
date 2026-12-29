"""Find the byte ranges of a WebM file needed to cut a short segment.

Standard library only. Reads a local copy of the file's first bytes (header)
and, when given, a local copy of its Cues element.

    python -I webm_ranges.py HEAD_BYTES            -> prints segment start, Cues position, first cluster
    python -I webm_ranges.py HEAD_BYTES CUES_BYTES START_S END_S
"""

import sys
from pathlib import Path

SEGMENT, SEEKHEAD, SEEK, SEEKID, SEEKPOS = 0x18538067, 0x114D9B74, 0x4DBB, 0x53AB, 0x53AC
INFO, TIMESCALE, CUES, CUEPOINT, CUETIME = 0x1549A966, 0x2AD7B1, 0x1C53BB6B, 0xBB, 0xB3
CUETRACKPOS, CUECLUSTERPOS, CLUSTER = 0xB7, 0xF1, 0x1F43B675


def read_id(b, i):
    first = b[i]
    length = 1
    mask = 0x80
    while not first & mask:
        mask >>= 1
        length += 1
    return int.from_bytes(b[i : i + length], "big"), i + length


def read_size(b, i):
    first = b[i]
    length = 1
    mask = 0x80
    while not first & mask:
        mask >>= 1
        length += 1
    value = first & (mask - 1)
    for k in range(1, length):
        value = (value << 8) | b[i + k]
    unknown = value == (1 << (7 * length)) - 1
    return (None if unknown else value), i + length


def children(b, start, end):
    i = start
    while i < end:
        eid, j = read_id(b, i)
        size, k = read_size(b, j)
        stop = end if size is None else k + size
        yield eid, k, min(stop, len(b)), i
        if size is None:
            return
        i = stop


def uint(b, s, e):
    return int.from_bytes(b[s:e], "big")


def main():
    head = Path(sys.argv[1]).read_bytes()
    eid, j = read_id(head, 0)
    size, k = read_size(head, j)
    i = k + size  # skip EBML header
    eid, j = read_id(head, i)
    assert eid == SEGMENT, hex(eid)
    _, seg_data = read_size(head, j)
    cues_pos = None
    timescale = 1_000_000
    first_cluster = None
    for cid, s, e, el in children(head, seg_data, len(head)):
        if cid == SEEKHEAD:
            for sid, ss, se, _ in children(head, s, e):
                if sid != SEEK:
                    continue
                target = pos = None
                for fid, fs, fe, _ in children(head, ss, se):
                    if fid == SEEKID:
                        target = uint(head, fs, fe)
                    elif fid == SEEKPOS:
                        pos = uint(head, fs, fe)
                if target == CUES:
                    cues_pos = seg_data + pos
        elif cid == INFO:
            for fid, fs, fe, _ in children(head, s, e):
                if fid == TIMESCALE:
                    timescale = uint(head, fs, fe)
        elif cid == CLUSTER:
            first_cluster = el
            break
    print("segment_data", seg_data, "cues_abs", cues_pos, "timescale", timescale, "first_cluster", first_cluster)
    if len(sys.argv) < 5:
        return
    cues = Path(sys.argv[2]).read_bytes()
    eid, j = read_id(cues, 0)
    assert eid == CUES, hex(eid)
    size, k = read_size(cues, j)
    points = []
    for pid, ps, pe, _ in children(cues, k, k + size):
        if pid != CUEPOINT:
            continue
        t = cpos = None
        for fid, fs, fe, _ in children(cues, ps, pe):
            if fid == CUETIME:
                t = uint(cues, fs, fe) * timescale / 1e9
            elif fid == CUETRACKPOS:
                for gid, gs, ge, _ in children(cues, fs, fe):
                    if gid == CUECLUSTERPOS:
                        cpos = seg_data + uint(cues, gs, ge)
        points.append((t, cpos))
    start_s, end_s = float(sys.argv[3]), float(sys.argv[4])
    before = [p for p in points if p[0] <= start_s]
    after = [p for p in points if p[0] > end_s]
    a = before[-1] if before else points[0]
    z = after[0] if after else None
    print("cue_from", a[0], "byte", a[1])
    print("cue_to", z[0] if z else None, "byte", z[1] if z else None)


if __name__ == "__main__":
    main()
