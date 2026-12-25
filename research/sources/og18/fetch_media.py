"""Download the approved OG18 real assets from Wikimedia Commons and write rights.json."""
import hashlib
import json
import sys
import time
import urllib.parse
import urllib.request

OUT = sys.argv[1]
API = "https://commons.wikimedia.org/w/api.php"
AGENT = {"User-Agent": "OceanGiantsResearch/1.0 (research script)"}

ASSETS = [
    {"file": "chase-1821-title.jpg", "title": "File:Narrative_of_the_Most_Extraordinary_and_Distressing_Shipwreck_of_the_Whale-Ship_Essex.djvu", "page": 28,
     "licence": "Public domain (US, published 1821)", "licenceUrl": "https://creativecommons.org/publicdomain/mark/1.0/",
     "author": "Owen Chase, 1821; scan: Harvard University, Houghton Library, *AC85.M4977.R821c (B)",
     "note": "Title page, djvu leaf 28. Herman Melville's own annotated copy."},
    {"file": "chase-1821-page26.jpg", "title": "File:Narrative_of_the_Most_Extraordinary_and_Distressing_Shipwreck_of_the_Whale-Ship_Essex.djvu", "page": 53,
     "licence": "Public domain (US, published 1821)", "licenceUrl": "https://creativecommons.org/publicdomain/mark/1.0/",
     "author": "Owen Chase, 1821; scan: Harvard University, Houghton Library, *AC85.M4977.R821c (B)",
     "note": "Printed page 26 (djvu leaf 53): 'about eighty-five feet in length' and 'about twenty rods'. Gutenberg's [Pg 27] marker is wrong for this copy."},
    {"file": "moby-dick-1851-title.jpg", "title": "File:Moby-Dick_(1851)_US_edition.djvu", "page": 9,
     "licence": "Public domain (published 1851)", "licenceUrl": None,
     "author": "Herman Melville, Harper & Brothers, New York, 1851; scan via Internet Archive mobydickorwhale01melv",
     "note": "Title page, djvu leaf 9."},
    {"file": "currier-sperm-whale-flurry.jpg", "title": "File:Brooklyn_Museum_-_The_Sperm_Whale_in_a_Flurry_-_Nathaniel_Currier.jpg", "page": None,
     "licence": "Public domain (no known copyright restrictions)", "licenceUrl": None,
     "author": "Nathaniel Currier, c. 1852; Brooklyn Museum",
     "note": "Hand-coloured lithograph."},
    {"file": "nagoya-sperm-whale-head.jpg", "title": "File:Skeletal_specimen_of_sperm_whale_head.jpg", "page": None,
     "licence": "CC BY-SA 4.0", "licenceUrl": "https://creativecommons.org/licenses/by-sa/4.0/",
     "author": "KKPCW (Kyu3)",
     "note": "Nagoya University Museum. Not the London jaw."},
]


def api(params):
    url = API + "?" + urllib.parse.urlencode({**params, "format": "json"})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=60) as reply:
                return json.load(reply)
        except Exception:
            time.sleep(4 * (attempt + 1))
    raise RuntimeError(f"Commons API failed: {params}")


def fetch(url, path):
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=120) as reply:
                data = reply.read()
            open(path, "wb").write(data)
            return data
        except Exception:
            time.sleep(4 * (attempt + 1))
    raise RuntimeError(f"download failed: {url}")


rights = []
for asset in ASSETS:
    params = {"action": "query", "titles": asset["title"], "prop": "imageinfo", "iiprop": "url|extmetadata"}
    if asset["page"]:
        params.update({"iiurlwidth": 2400, "iiurlparam": f"page{asset['page']}-2400px"})
    info = next(iter(api(params)["query"]["pages"].values()))["imageinfo"][0]
    meta = info["extmetadata"]
    shown = meta.get("LicenseShortName", {}).get("value", "")
    url = info["thumburl"] if asset["page"] else info["url"]
    data = fetch(url, f"{OUT}/{asset['file']}")
    rights.append({
        "file": asset["file"],
        "sha256": hashlib.sha256(data).hexdigest(),
        "licence": asset["licence"],
        "licenceUrl": asset["licenceUrl"],
        "licenceShownOnCommons": shown,
        "author": asset["author"],
        "source": "https://commons.wikimedia.org/wiki/" + asset["title"],
        "downloaded": url,
        "changes": "none yet",
        "note": asset["note"],
    })
    print(asset["file"], len(data), "bytes;", "Commons licence:", shown)
    time.sleep(3)

json.dump(rights, open(f"{OUT}/rights.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("rights.json written")
