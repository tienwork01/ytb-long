import fcntl
import hashlib
import json
import os

from scene_props import STUDIO

ASSETS = STUDIO / "public" / "assets"
LEDGER = ASSETS / "rights.json"
LOCK = STUDIO / "build" / "rights.lock"
OWN_WORK = {"licence": "Own work", "author": "Ocean Giants", "source": "Made in this project with Blender"}


def record_rights(name, entry):
    digest = hashlib.sha256((ASSETS / name).read_bytes()).hexdigest()
    row = {"file": name, "sha256": digest, **{key: entry[key] for key in ("licence", "author", "source", "changes")}}
    with LOCK.open("w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        ledger = [line for line in json.loads(LEDGER.read_text()) if line["file"] != name] + [row]
        draft = LOCK.with_suffix(".json")
        draft.write_text(json.dumps(sorted(ledger, key=lambda line: line["file"]), indent=2, ensure_ascii=False) + "\n")
        os.replace(draft, LEDGER)
