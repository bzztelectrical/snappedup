# 15 Dec evening: link each new page from 1-2 related existing guides (appends to their "See also" line).
import json, re
L = {
 "ps5-stock-uk": ("PS5 stock UK", ["ps5-vs-nintendo-switch-2", "ps5-accessories-uk", "ps5-games-deals-uk", "playstation-portal-deals-uk"]),
 "echo-dot-vs-echo-dot-max-uk": ("Echo Dot vs Echo Dot Max", ["echo-dot-deals-uk", "echo-dot-vs-echo-show-uk"]),
 "macbook-neo-vs-macbook-air-uk": ("MacBook Neo vs MacBook Air", ["laptop-deals-uk", "ipad-vs-macbook-air-uk", "apple-deals-uk"]),
 "oura-ring-vs-whoop-uk": ("Oura Ring vs WHOOP vs Fitbit Air", ["fitness-tracker-deals-uk", "fitbit-deals-uk"]),
 "garmin-forerunner-70-vs-165-vs-265-uk": ("Garmin Forerunner 70 vs 165 vs 265", ["garmin-deals-uk", "gifts-for-runners-uk", "garmin-vs-apple-watch-uk"]),
 "55-inch-tv-deals-uk": ("55-inch TV deals", ["tv-black-friday-deals-2026", "oled-tv-deals-uk"]),
 "65-inch-tv-deals-uk": ("65-inch TV deals", ["tv-black-friday-deals-2026", "soundbar-deals-uk"]),
 "hair-dryer-deals-uk": ("hair dryer deals", ["hair-straightener-deals-uk", "dyson-airwrap-vs-shark-flexstyle-uk"]),
 "power-bank-deals-uk": ("power bank deals", ["iphone-17-accessories-uk", "stocking-fillers-for-men"]),
 "wet-dry-vacuum-deals-uk": ("wet and dry floor cleaners", ["robot-vacuum-deals-uk", "dyson-v15-vs-v12-vs-v8-uk"]),
 "instant-camera-deals-uk": ("instant camera deals", ["gifts-for-teenage-girls-2026", "vtech-kidizoom-deals-uk"]),
 "electric-shaver-deals-uk": ("electric shaver deals", ["christmas-gifts-for-dad-2026", "gifts-for-men-who-have-everything-uk"]),
 "sunrise-alarm-clock-deals-uk": ("sunrise alarm clocks", ["gifts-for-women-who-have-everything-uk", "smart-home-gifts-uk"]),
 "google-pixel-9a-vs-pixel-10-uk": ("Pixel 9a vs Pixel 10", ["sim-only-black-friday-deals-2026", "smartwatch-deals-uk"]),
 "jbl-flip-7-vs-charge-6-uk": ("JBL Flip 7 vs Charge 6", ["jbl-speaker-deals-uk", "bluetooth-speaker-deals-uk"]),
 "kindle-scribe-vs-scribe-colorsoft-uk": ("Kindle Scribe vs Scribe Colorsoft", ["kindle-scribe-deals-uk", "kindle-black-friday-deals-2026"]),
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
