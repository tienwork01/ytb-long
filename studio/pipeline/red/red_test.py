"""Render each known defect into a real video and check that the verifier rejects it for the right reason."""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from defects import DEFECTS
from machine import whole_machine
from remotion_site import bundled_site, render_video
from scene_props import STUDIO, load_episode
from tools import link_folder

EPISODE = "og16"
LAB = STUDIO / "build" / "red"


def prepare_lab():
    (LAB / "episodes").mkdir(parents=True, exist_ok=True)
    (LAB / "out" / EPISODE).mkdir(parents=True, exist_ok=True)
    (LAB / "episodes" / f"{EPISODE}.json").write_text(json.dumps(load_episode(EPISODE)), encoding="utf-8")
    for name in ("build", "public"):
        if not (LAB / name).exists():
            link_folder(LAB / name, STUDIO / name)


def render_defect(site, defect):
    props = json.loads((STUDIO / "build" / EPISODE / "props" / f"{defect.scene}.json").read_text(encoding="utf-8"))
    defect.spoil(props)
    path = LAB / "props.json"
    path.write_text(json.dumps(props), encoding="utf-8")
    target = LAB / "out" / EPISODE / f"{defect.scene}.mp4"
    render_video(site, path, target)


def failed_checks(scene):
    command = [sys.executable, "-m", "verify.verify", "--episode", str(LAB / "episodes" / f"{EPISODE}.json"), "--scene", scene]
    result = subprocess.run(command, cwd=STUDIO, capture_output=True, encoding="utf-8", env={**os.environ, "PYTHONUTF8": "1"})
    failed = [line.split()[1].rstrip(":") for line in result.stdout.splitlines() if line.startswith("FAIL")]
    return result.returncode, failed


def judge(defect, code, failed):
    if defect.caught_by is None:
        return "KNOWN GAP"
    return "CAUGHT" if code == 1 and any(name.startswith(defect.caught_by) for name in failed) else "ESCAPED"


def count_escapes(site):
    escaped = 0
    for defect in DEFECTS:
        started = time.monotonic()
        render_defect(site, defect)
        code, failed = failed_checks(defect.scene)
        verdict = judge(defect, code, failed)
        escaped += verdict == "ESCAPED"
        sys.stdout.write(f"{verdict}\t{defect.name}\texit={code}\t{', '.join(failed) or '-'}\t{time.monotonic() - started:.0f}s\n")
        sys.stdout.flush()
    return escaped


def main():
    prepare_lab()
    with whole_machine(), bundled_site() as site:
        return 1 if count_escapes(site) else 0


if __name__ == "__main__":
    raise SystemExit(main())
