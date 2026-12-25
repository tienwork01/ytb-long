import os
import shutil
import subprocess
from pathlib import Path

STUDIO = Path(__file__).resolve().parent.parent
REMOTION = STUDIO / "node_modules" / "@remotion" / "cli" / "remotion-cli.js"
BLENDER_OPTIONS = ["--background", "--factory-startup", "--python-exit-code", "1", "--python"]


def run_remotion(*arguments, **options):
    return subprocess.run(["node", str(REMOTION), *arguments], cwd=STUDIO, check=True, **options)


def run_ffmpeg(*arguments):
    run_remotion("ffmpeg", "-y", "-loglevel", "error", *arguments)


def version_of(program):
    return [int(part) for part in program.parent.name.split()[-1].split(".") if part.isdigit()]


def find_blender():
    named = os.environ.get("BLENDER") or shutil.which("blender")
    if named:
        return named
    installed = Path(os.environ.get("ProgramFiles", "")) / "Blender Foundation"
    programs = sorted(installed.glob("Blender */blender.exe"), key=version_of)
    if not programs:
        raise SystemExit("Blender not found: install it, or set BLENDER to the full path of the program")
    return str(programs[-1])


def run_blender(script, *arguments, **options):
    command = [find_blender(), *BLENDER_OPTIONS, str(STUDIO / "blender" / script), "--", *arguments]
    return subprocess.run(command, cwd=STUDIO, **options)


def link_folder(link, target):
    if os.name == "nt":
        subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(target)], check=True, stdout=subprocess.DEVNULL)
    else:
        link.symlink_to(target)
