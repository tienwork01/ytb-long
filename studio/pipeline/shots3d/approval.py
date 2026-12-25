import hashlib
import json
from dataclasses import dataclass

from scene_props import STUDIO

SAMPLES = STUDIO / "build" / "shot-samples"
BLENDER = STUDIO / "blender"
FRAMES = STUDIO / "build" / "shots3d"


@dataclass(frozen=True)
class Request:
    shot: str
    look: str
    frames: int


def code_fingerprint():
    digest = hashlib.sha256()
    for path in sorted(BLENDER.rglob("*.py")):
        # The same code checked out with Windows line endings must give the same fingerprint.
        digest.update(path.relative_to(BLENDER).as_posix().encode() + path.read_bytes().replace(b"\r\n", b"\n"))
    return digest.hexdigest()


def record_file(shot):
    return SAMPLES / shot / "sample.json"


def read_record(shot):
    return json.loads(record_file(shot).read_text(encoding="utf-8")) if record_file(shot).exists() else None


def write_record(shot, record):
    record_file(shot).write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")


def look_of_frames(shot):
    if not any((FRAMES / shot).glob("[0-9]*.png")):
        return None
    note = FRAMES / shot / "look.txt"
    return note.read_text(encoding="utf-8").strip() if note.exists() else "classic"


def defect(record):
    if record is None:
        return "no sample was made"
    if record["code"] != code_fingerprint():
        return "the 3D code changed after the sample"
    if not record["passed"]:
        return "the sample failed the look check"
    return None


def objection(request):
    present = look_of_frames(request.shot)
    if present and present != request.look:
        return f"build/shots3d/{request.shot} holds {present} frames; move them to build/backup first"
    if present == "classic":
        return None
    record = read_record(request.shot)
    if record and (record["look"], record["frames"]) != (request.look, request.frames):
        return f"the sample was made for {record['frames']} {record['look']} frames"
    return defect(record) or (None if record["approved"] else "nobody approved the sample")


def approve(shot):
    record = read_record(shot)
    reason = defect(record)
    if not reason:
        write_record(shot, {**record, "approved": True})
    return reason
