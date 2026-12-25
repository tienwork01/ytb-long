import argparse
import json
import subprocess

from scene_props import STUDIO, frame_count, load_episode, voice_seconds
from verdicts import verdict_problem

COUNT_FRAMES = ["-v", "error", "-select_streams", "v:0", "-show_entries", "stream=nb_frames", "-of", "csv=p=0"]
ONLY_WITH = {"Shots.tsx": "shots", "Clips.tsx": "clips", "Thumbnail.tsx": "thumbnail"}


def rendered_frames(video):
    counted = subprocess.run(["npx", "remotion", "ffprobe", *COUNT_FRAMES, str(video)], cwd=STUDIO, check=True, capture_output=True, text=True)
    return int(counted.stdout.strip().strip(","))


def used_code(scene):
    def is_used(path):
        if path.parent.name == "scenes":
            return path.name == f"{scene['kind'].capitalize()}Scene.tsx"
        return ONLY_WITH.get(path.name) is None or ONLY_WITH[path.name] in scene

    return [path for path in sorted((STUDIO / "src").rglob("*.*")) if is_used(path)]


def used_files(episode, scene):
    pictures = [entry["file"] for entry in scene.get("shots", []) + scene.get("clips", [])]
    if "photo" in scene:
        pictures.append(scene["photo"])
    bodies = sorted((STUDIO / "public" / "assets").glob("body-*.png")) if scene["kind"] == "lengths" else []
    voice = STUDIO / "build" / episode["id"] / "voice" / f"{scene['id']}.wav"
    return [STUDIO / "public" / name for name in pictures] + bodies + [voice]


def problem_with(episode, scene):
    video = STUDIO / "out" / episode["id"] / f"{scene['id']}.mp4"
    props = STUDIO / "build" / episode["id"] / "props" / f"{scene['id']}.json"
    if not video.exists() or not props.exists():
        return "not rendered"
    used = json.loads(props.read_text())
    if used["scene"] != scene or used["voiceSeconds"] != voice_seconds(episode, scene):
        return "rendered from an older episode file"
    inputs_taken = props.stat().st_mtime
    if video.stat().st_mtime < inputs_taken:
        return "last render did not finish"
    newer = [path.name for path in used_files(episode, scene) + used_code(scene) if not path.exists() or path.stat().st_mtime > inputs_taken]
    if newer:
        return f"older than {', '.join(newer)}"
    frames, wanted = rendered_frames(video), frame_count(episode, scene)
    return None if frames == wanted else f"{frames} frames instead of {wanted}"


def require_ready(episode, scenes):
    problems = {scene["id"]: problem_with(episode, scene) for scene in scenes}
    faults = [f"{name}: {problem}" for name, problem in problems.items() if problem]
    if faults:
        raise SystemExit("Not ready to join:\n" + "\n".join(faults))


def main():
    parser = argparse.ArgumentParser(description="List every scene and whether its video is up to date and verified.")
    parser.add_argument("--episode", required=True)
    episode = load_episode(parser.parse_args().episode)
    for scene in episode["scenes"]:
        print(scene["id"], scene["kind"], problem_with(episode, scene) or verdict_problem(episode["id"], scene["id"]) or "passed", sep="\t")


if __name__ == "__main__":
    main()
