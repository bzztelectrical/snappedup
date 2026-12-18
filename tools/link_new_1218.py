# 18 Dec: link today's model pages from related guides.
import json, re
L = {
 "galaxy-s26-ultra-deals-uk": ("Galaxy S26 Ultra deals", ["samsung-galaxy-tab-deals-uk", "samsung-galaxy-buds-deals-uk", "samsung-galaxy-watch-deals-uk"]),
 "galaxy-s26-deals-uk": ("Galaxy S26 deals", ["samsung-galaxy-tab-deals-uk", "samsung-galaxy-buds-deals-uk", "samsung-galaxy-watch-deals-uk"]),
 "galaxy-buds-4-pro-deals-uk": ("Galaxy Buds4 Pro deals", ["samsung-galaxy-buds-deals-uk", "wireless-earbuds-deals-uk"]),
 "sony-wh-1000xm6-deals-uk": ("Sony WH-1000XM6 deals", ["sony-wh-1000xm-deals-uk", "sony-wh-1000xm5-vs-xm6-uk", "sony-headphones-deals-uk", "noise-cancelling-headphones-deals-uk"]),
 "sony-wh-1000xm5-deals-uk": ("Sony WH-1000XM5 deals", ["sony-wh-1000xm-deals-uk", "sony-wh-1000xm5-vs-xm6-uk", "sony-headphones-deals-uk", "boxing-day-headphones-deals-uk"]),
 "sony-wf-1000xm5-deals-uk": ("Sony WF-1000XM5 deals", ["airpods-pro-3-vs-sony-wf-1000xm5-uk", "sony-headphones-deals-uk", "wireless-earbuds-deals-uk"]),
 "kindle-scribe-colorsoft-deals-uk": ("Kindle Scribe Colorsoft deals", ["kindle-scribe-deals-uk", "kindle-scribe-vs-scribe-colorsoft-uk", "kindle-colorsoft-deals-uk"]),
 "echo-spot-deals-uk": ("Echo Spot deals", ["echo-show-deals-uk", "echo-dot-deals-uk", "which-echo-show-to-buy-uk"]),
 "echo-show-5-deals-uk": ("Echo Show 5 deals", ["echo-show-deals-uk", "which-echo-show-to-buy-uk", "echo-dot-vs-echo-show-uk"]),
 "garmin-forerunner-970-deals-uk": ("Forerunner 970 deals", ["garmin-forerunner-deals-uk"]),
 "garmin-forerunner-265-deals-uk": ("Forerunner 265 deals", ["garmin-forerunner-deals-uk", "garmin-forerunner-70-vs-165-vs-265-uk"]),
 "garmin-forerunner-165-deals-uk": ("Forerunner 165 deals", ["garmin-forerunner-deals-uk", "garmin-forerunner-70-vs-165-vs-265-uk"]),
 "ring-battery-doorbell-deals-uk": ("Ring Battery Doorbell deals", ["ring-camera-deals-uk", "ring-vs-blink-uk", "ring-doorbell-black-friday-deals-2026"]),
 "fire-tv-stick-4k-max-deals-uk": ("Fire TV Stick 4K Max deals", ["fire-tv-stick-deals-uk", "fire-tv-stick-hd-vs-4k-vs-4k-max-uk", "fire-tv-stick-vs-roku-uk"]),
 "fire-tv-cube-deals-uk": ("Fire TV Cube deals", ["fire-tv-stick-deals-uk", "fire-tv-stick-vs-google-tv-streamer-uk"]),
 "shokz-openrun-pro-2-deals-uk": ("Shokz OpenRun Pro 2 deals", ["shokz-deals-uk"]),
 "beats-studio-pro-deals-uk": ("Beats Studio Pro deals", ["beats-deals-uk", "airpods-max-deals-uk"]),
 "powerbeats-pro-2-deals-uk": ("Powerbeats Pro 2 deals", ["beats-deals-uk", "wireless-earbuds-deals-uk"]),
}
n = 0
for slug, (text, hosts) in L.items():
    for h in hosts:
        f = f"content/posts/guide-{h}.json"; p = json.load(open(f)); b = p.get("body", "")
        if f"/guides/{slug}/" in b: continue
        link = f"[{text}](/guides/{slug}/)"
        m = list(re.finditer(r"See also: (.*)$", b, re.M))
        if m:
            x = m[-1]; line = x.group(1).rstrip()
            new = (line[:-1] if line.endswith(".") else line) + f", {link}."
            b = b[:x.start(1)] + new + b[x.end(1):]
        else:
            b = b.rstrip() + f"\n\nSee also: {link}."
        p["body"] = b; open(f, "w").write(json.dumps(p, indent=2, ensure_ascii=False) + ("\n" if open(f).read().endswith("\n") else "")); n += 1
print("links added:", n)
