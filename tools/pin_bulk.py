# 17 Dec 2026 (owner: "yes do all the pinterest in bulk"): build a Pinterest bulk-upload batch.
# Usage: python3 tools/pin_bulk.py START_YYYY-MM-DD [PER_DAY=15]
# Picks guides that don't have a pin yet (static/pins/<slug>.jpg), newest model/deals pages first, renders pin images into
# static/pins/ (served at /pins/), and writes pinterest/bulk-<MMDD>.csv for Settings > Bulk create Pins (upload after the
# images have deployed; Media URLs carry ?v=1 so a cached 404 can't stick). Boards must already exist.
import json, glob, re, datetime, csv, os, sys, subprocess
start = datetime.datetime.fromisoformat(sys.argv[1] + "T" + os.environ.get("PIN_TIME", "08:07") + ":00"); per = int(sys.argv[2]) if len(sys.argv) > 2 else 15
posts = {}
for f in glob.glob("content/posts/guide-*.json"):
    p = json.load(open(f)); posts[p["slug"]] = p
done = {os.path.basename(f)[:-4] for f in glob.glob("static/pins/*.jpg")}
cands = [s for s, p in posts.items() if s not in done and s != "product-deals-uk" and p.get("deals")]
cands.sort(key=lambda s: (not s.endswith("-deals-uk"), posts[s].get("updated", ""), s), reverse=False)
cands.sort(key=lambda s: posts[s].get("updated", ""), reverse=True)
sel = os.environ["PIN_ONLY"].split(",") if os.environ.get("PIN_ONLY") else cands[: per * 7]
TECH = re.compile(r"ipad|mac|airpods|kindle|apple|watch|tv|pixel|sony|samsung|google|ring|blink|eufy|anker|soundcore|edifier|sonos|logitech|dji|sandisk|garmin|amazfit|dualsense|fire-tv|ps5|quest|tech|laptop|monitor|headphone|speaker|earbud|camera", re.I)
def big(name):
    w = [x for x in re.sub(r"[^A-Za-z0-9' ]", " ", name).upper().split() if x not in ("DEALS", "UK", "AND", "THE", "TODAY'S", "CHEAPEST", "PRICES", "BEST", "2026", "2027")][:3]
    return w or ["DEALS"]
pins, rows = [], []
for i, s in enumerate(sel):
    p = posts[s]; t = p["title"].split(":")[0].strip(); name = re.sub(r"\s*deals UK.*$", "", t, flags=re.I)
    vs = "-vs-" in s
    pins.append({"out": f"static/pins/{s}.jpg", "kicker": "COMPARED" if vs else "TODAY'S AMAZON PRICES", "title": t if len(t) < 46 else name,
                 "sub": "Which one to buy?" if vs else "Prices checked every morning", "foot": "Amazon prices checked daily", "imgs": [], "big": big(name), "size": 96})
    day, slot = divmod(i, per)
    when = start + datetime.timedelta(days=day, minutes=slot * (840 // per))
    rows.append({"Title": (t if len(t) < 46 else name)[:100], "Media URL": f"https://snappedupdeals.co.uk/pins/{s}.jpg?v=1",
                 "Pinterest board": "Best Tech Deals UK" if TECH.search(s) else "Christmas Gift Ideas UK 2026",
                 "Thumbnail": "", "Description": (p["description"] + " (Snapped Up uses affiliate links; we may earn commission.)")[:480],
                 "Link": f"https://snappedupdeals.co.uk/guides/{s}/", "Publish date": when.strftime("%Y-%m-%dT%H:%M:%S"),
                 "Keywords": ", ".join(x.lower() for x in big(name)) + ", uk deals"})
tag = start.strftime("%m%d")
json.dump(pins, open(f"pinterest/bulk-{tag}.json", "w"), indent=1)
with open(f"pinterest/bulk-{tag}.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
subprocess.run(["python3", "pinterest/pin.py", f"pinterest/bulk-{tag}.json"], check=True)
from PIL import Image
for pn in pins: Image.open(pn["out"]).convert("RGB").save(pn["out"], quality=78, optimize=True)
print(len(rows), "pins", rows[0]["Publish date"], "→", rows[-1]["Publish date"], f"pinterest/bulk-{tag}.csv")
