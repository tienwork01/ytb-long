"""Collect public YouTube metadata for Ocean Giants research; never downloads video or audio.

Usage: yt_collect.py search QUERIES_FILE | channels | details VIDEO_IDS_FILE
"""
import logging
import statistics
import sys
import time
from datetime import date

from yt_client import extract, successful_results
from yt_store import CHANNELS_FILE, DETAILS_FILE, SEARCH_FILE, load, read_lines, save

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger("yt_collect")

LONG_FORM_MIN_SECONDS = 480
MIN_VIEWS_FOR_CHANNEL_SAMPLE = 100_000
RESULTS_PER_QUERY = 40
CHANNEL_SAMPLE_SIZE = 40

DETAIL_FIELDS = (
    "id", "title", "channel", "channel_id", "channel_follower_count", "upload_date",
    "duration", "view_count", "like_count", "comment_count", "tags", "categories",
    "chapters", "heatmap", "description", "thumbnail", "language", "license",
)


def is_long_form(video):
    return (video["duration"] or 0) >= LONG_FORM_MIN_SECONDS


def search_query(query):
    result = extract(f"ytsearch{RESULTS_PER_QUERY}:{query}", extract_flat=True)
    return [entry for entry in result["entries"] if entry]


def collect_search(queries):
    videos = load(SEARCH_FILE)
    for query, entries in successful_results(search_query, queries):
        for rank, entry in enumerate(entries, 1):
            video = videos.setdefault(entry["id"], {
                "id": entry["id"], "title": entry["title"], "duration": entry.get("duration"),
                "views": entry.get("view_count"), "channel": entry.get("channel"),
                "channel_id": entry.get("channel_id"), "collected": str(date.today()), "queries": {},
            })
            video["queries"][query] = rank
    save(SEARCH_FILE, videos)
    logger.info("videos: %d", len(videos))


def sample_channel(channel_id):
    result = extract(
        f"https://www.youtube.com/channel/{channel_id}/videos",
        extract_flat=True, playlistend=CHANNEL_SAMPLE_SIZE,
    )
    uploads = [
        {"id": e["id"], "title": e["title"], "duration": e.get("duration"), "views": e.get("view_count")}
        for e in result["entries"] if e
    ]
    long_views = [u["views"] for u in uploads if u["views"] is not None and is_long_form(u)]
    return {
        "channel": result.get("channel"), "subscribers": result.get("channel_follower_count"),
        "long_uploads_sampled": len(long_views),
        "median_long_views": statistics.median(long_views) if long_views else None,
        "uploads": uploads,
    }


def collect_channels():
    channels = load(CHANNELS_FILE)
    wanted = {
        video["channel_id"] for video in load(SEARCH_FILE).values()
        if is_long_form(video) and (video["views"] or 0) >= MIN_VIEWS_FOR_CHANNEL_SAMPLE and video["channel_id"]
    }
    channels.update(successful_results(sample_channel, sorted(wanted - channels.keys())))
    save(CHANNELS_FILE, channels)
    logger.info("channels: %d of %d wanted", len(channels), len(wanted))


def fetch_details(video_id):
    time.sleep(1)
    info = extract(f"https://www.youtube.com/watch?v={video_id}")
    return {field: info.get(field) for field in DETAIL_FIELDS} | {"collected": str(date.today())}


def collect_details(video_ids):
    details = load(DETAILS_FILE)
    details.update(successful_results(fetch_details, [v for v in video_ids if v not in details]))
    save(DETAILS_FILE, details)
    logger.info("details: %d", len(details))


if __name__ == "__main__":
    command = sys.argv[1] if len(sys.argv) > 1 else ""
    if command == "search":
        collect_search(read_lines(sys.argv[2]))
    elif command == "channels":
        collect_channels()
    elif command == "details":
        collect_details(read_lines(sys.argv[2]))
    else:
        sys.exit(__doc__)
