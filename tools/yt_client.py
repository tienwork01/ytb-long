"""yt-dlp access for public metadata only."""
import logging
from concurrent.futures import ThreadPoolExecutor

import yt_dlp

WORKERS = 4
logger = logging.getLogger("yt_collect")


def extract(url, **options):
    settings = {
        "quiet": True, "no_warnings": True, "skip_download": True,
        "ignore_no_formats_error": True, "js_runtimes": {"node": {}}, **options,
    }
    with yt_dlp.YoutubeDL(settings) as downloader:
        return downloader.extract_info(url, download=False)


def attempt(task, argument):
    try:
        return argument, task(argument), None
    except Exception as error:
        return argument, None, str(error)[:300]


def successful_results(task, arguments):
    with ThreadPoolExecutor(WORKERS) as pool:
        for argument, result, error in pool.map(lambda a: attempt(task, a), arguments):
            if error:
                logger.warning("FAILED %s: %s", argument, error)
            else:
                yield argument, result
