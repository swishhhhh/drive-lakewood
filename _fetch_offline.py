import json
import os
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

ROOT = r"c:\Users\zsalz\Downloads\DriveLakewood"
BASE = "https://lakewood-rush.games-788.workers.dev/"
UA = {"User-Agent": "Mozilla/5.0"}

files = [
    "map.json", "chunks0.json", "chunks1.json", "chunks2.json", "chunks3.json",
    "trees.json", "plants.json", "drivers.json", "accidents.json", "flow.json",
    "air/index.json", "air/town.jpg",
    "tex/sky.jpg", "tex/sky.hdr",
    "tex/p_shrub_02.webp", "tex/p_grass_medium_01.webp", "tex/p_weed_plant_02.webp",
    "tex/tree_leaves.png", "tex/tree_atlas.png", "tex/tree_bark.jpg",
]
photo = [0, 1, 2, 3, 4, 5, 8, 9, 10, 11, 12, 20, 24, 25, 26]
for i in photo:
    files.append(f"tex/m{i}.jpg")
    files.append(f"tex/n{i}.jpg")

req = urllib.request.Request(BASE + "air/index.json", headers=UA)
with urllib.request.urlopen(req, timeout=60) as resp:
    index = json.loads(resp.read().decode("utf-8"))
for tile in index["tiles"]:
    name = "t" + tile.replace("-", "m") + ".jpg"
    files.append("air/" + name)

def grab(rel):
    dest = os.path.join(ROOT, rel.replace("/", os.sep))
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        return rel, os.path.getsize(dest), "skip"
    tmp = dest + ".part"
    req = urllib.request.Request(BASE + rel, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = resp.read()
    with open(tmp, "wb") as f:
        f.write(data)
    os.replace(tmp, dest)
    return rel, len(data), "ok"

ok = skip = 0
total = 0
errors = []
with ThreadPoolExecutor(max_workers=8) as ex:
    futs = [ex.submit(grab, f) for f in files]
    for n, fut in enumerate(as_completed(futs), 1):
        try:
            rel, size, status = fut.result()
            total += size
            if status == "ok":
                ok += 1
            else:
                skip += 1
            if n % 20 == 0 or n == len(files):
                print(f"{n}/{len(files)} {total/1e6:.1f} MB last={rel}", flush=True)
        except Exception as e:
            errors.append(str(e))
            print("ERR", e, flush=True)

print(f"done ok={ok} skip={skip} errors={len(errors)} bytes={total}")
for e in errors:
    print(" ", e)
