import hashlib
import json

from scene_props import STUDIO


def digest_of(paths):
    digest = hashlib.sha256()
    for path in paths:
        digest.update(path.read_bytes())
    return digest.hexdigest()


def evidence(episode_id, scene_id):
    verifier = sorted(path for path in (STUDIO / "verify").glob("*.py") if not path.name.startswith("test_"))
    return {"video": digest_of([STUDIO / "out" / episode_id / f"{scene_id}.mp4"]), "verifier": digest_of(verifier)}


def verdict_path(episode_id, scene_id):
    return STUDIO / "build" / episode_id / "verified" / f"{scene_id}.json"


def record_verdict(episode_id, scene_id, verdict):
    path = verdict_path(episode_id, scene_id)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(verdict), encoding="utf-8")


def verdict_problem(episode_id, scene_id):
    path = verdict_path(episode_id, scene_id)
    if not path.exists():
        return "not verified"
    verdict = json.loads(path.read_text(encoding="utf-8"))
    if verdict["exit"] != 0:
        return "failed verification" if verdict["exit"] == 1 else "verification inconclusive"
    current = evidence(episode_id, scene_id)
    return None if all(verdict[name] == value for name, value in current.items()) else "changed since it was verified"


def require_verified(episode):
    problems = {scene["id"]: verdict_problem(episode["id"], scene["id"]) for scene in episode["scenes"]}
    faults = [f"{name}: {problem}" for name, problem in problems.items() if problem]
    if faults:
        raise SystemExit("Not verified, will not join:\n" + "\n".join(faults))
