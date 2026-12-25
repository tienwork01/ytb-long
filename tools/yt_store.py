import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "research" / "data"
SEARCH_FILE = DATA_DIR / "yt_search.json"
CHANNELS_FILE = DATA_DIR / "yt_channels.json"
DETAILS_FILE = DATA_DIR / "yt_details.json"


def load(path):
    return json.loads(path.read_text()) if path.exists() else {}


def save(path, payload):
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=1))


def read_lines(path):
    return [line.strip() for line in Path(path).read_text().splitlines() if line.strip()]
