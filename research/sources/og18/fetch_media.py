"""Download the approved OG18 real assets and append their rows to rights.json."""
import hashlib
import json
import os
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
    {"file": "sperm-whale-mother-calf.jpg", "title": "File:Mother_and_baby_sperm_whale.jpg", "page": None,
     "licence": "CC BY-SA 2.0", "licenceUrl": "https://creativecommons.org/licenses/by-sa/2.0/",
     "author": "Gabriel Barathieu",
     "note": "Living sperm whale and calf underwater off Mauritius, 2013-01-26."},
    {"file": "sperm-whale-aerial-noaa.jpg", "title": "File:Sperm_whale_Tim_Cole_NMFS_crop.jpg", "page": None,
     "licence": "Public domain (US Government work, NOAA)", "licenceUrl": None,
     "author": "Tim Cole, NMFS (NOAA)",
     "note": "Living sperm whale at the surface seen from the air; Commons copy is cropped from the NOAA original. Commons date: 2012-06-21."},
    {"file": "sperm-whale-station-iceland-1903.jpg", "title": "File:Sperm_whale_with_giant_squid_tentacle.jpg", "page": None,
     "licence": "Public domain (published 1912)", "licenceUrl": None,
     "author": "Photographer not stated; Murray & Hjort, The Depths of the Ocean, 1912, fig. 485",
     "note": "Dead sperm whale and whalers at Mjofjord, Iceland, 1903-08-15. Before the IWC (1946); no measuring shown."},
    {"file": "natural-history-museum-london.jpg",
     "title": "File:Museo_de_Historia_Natural,_Londres,_Inglaterra,_2022-11-25,_DD_38-40_PAN.jpg", "page": None,
     "licence": "CC BY-SA 4.0", "licenceUrl": "https://creativecommons.org/licenses/by-sa/4.0/",
     "author": "Diego Delso",
     "note": "Natural History Museum, London, front facade, 2022-11-25."},
    {"file": "littells-1851-ship-sunk-by-a-whale.jpg",
     "url": "https://archive.org/download/sim_living-age_1851-11-29_31_393/page/n30_w2400.jpg",
     "source": "https://archive.org/details/sim_living-age_1851-11-29_31_393/page/n30/mode/1up",
     "licence": "Public domain (published 1851)", "licenceUrl": None,
     "author": "Littell's Living Age, vol. 31, no. 393, 29 November 1851; microfilm scan: Internet Archive",
     "note": "Page with 'A Ship Sunk by a Whale', reprinted from the Panama Herald (Ann Alexander)."},
    {"file": "lausanne-sperm-whale-lower-jaw.jpg",
     "title": "File:Musée_cantonal_de_zoologie_(Lausanne),_grand_cachalot,_physeter_macrocephalus,_mascella_inferiore.JPG",
     "page": None, "licence": "CC BY 3.0", "licenceUrl": "https://creativecommons.org/licenses/by/3.0/",
     "author": "Sailko",
     "note": "Sperm whale lower jaw, Musée cantonal de zoologie, Lausanne; museum label in frame. 2014-05-21. Not the London jaw."},
    {"file": "sperm-whales-station-iceland-1974.jpg", "title": "File:Whales,_Iceland,_June_1974-2.jpg", "page": None,
     "licence": "Public domain (released by the photographer)", "licenceUrl": None,
     "author": "Szilas",
     "note": "Two dead whales on the slip at Hvalfjörður whaling station, June 1974. Species from the Commons category "
             "Physeter macrocephalus and the blunt heads; the lower jaws are not clearly visible."},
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


RIGHTS = f"{OUT}/rights.json"
rights = json.load(open(RIGHTS, encoding="utf-8")) if os.path.exists(RIGHTS) else []
done = {row["file"] for row in rights}
for asset in ASSETS:
    if asset["file"] in done:
        continue
    if "url" in asset:
        url, source, shown = asset["url"], asset["source"], None
    else:
        params = {"action": "query", "titles": asset["title"], "prop": "imageinfo", "iiprop": "url|extmetadata"}
        if asset["page"]:
            params.update({"iiurlwidth": 2400, "iiurlparam": f"page{asset['page']}-2400px"})
        info = next(iter(api(params)["query"]["pages"].values()))["imageinfo"][0]
        shown = info["extmetadata"].get("LicenseShortName", {}).get("value", "")
        url = info["thumburl"] if asset["page"] else info["url"]
        source = "https://commons.wikimedia.org/wiki/" + asset["title"]
    data = fetch(url, f"{OUT}/{asset['file']}")
    row = {
        "file": asset["file"],
        "sha256": hashlib.sha256(data).hexdigest(),
        "licence": asset["licence"],
        "licenceUrl": asset["licenceUrl"],
        "licenceShownOnCommons": shown,
        "author": asset["author"],
        "source": source,
        "downloaded": url,
        "changes": "none yet",
        "note": asset["note"],
    }
    rights.append(row)
    print(asset["file"], len(data), "bytes;", "Commons licence:", shown)
    time.sleep(3)

json.dump(rights, open(RIGHTS, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("rights.json written")
