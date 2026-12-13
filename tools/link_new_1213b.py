# 13 Dec evening: link each new page from 1-2 related existing guides (appends to their "See also" line).
import json, re
L = {
 "ps5-accessories-uk": ("PS5 accessories", ["ps5-black-friday-deals-2026", "ps5-games-deals-uk"]),
 "nintendo-switch-2-accessories-uk": ("Switch 2 accessories", ["nintendo-switch-2-black-friday-deals-2026", "nintendo-switch-2-games-deals-uk"]),
 "iphone-17-accessories-uk": ("iPhone 17 accessories", ["apple-deals-uk", "tech-gifts-under-50-uk"]),
 "which-echo-show-to-buy-uk": ("which Echo Show to buy", ["echo-show-deals-uk", "echo-dot-vs-echo-show-uk"]),
 "apple-watch-series-11-vs-series-12-uk": ("Apple Watch Series 11 vs Series 12", ["apple-watch-deals-uk", "apple-watch-se-3-vs-series-11"]),
 "garmin-vs-apple-watch-uk": ("Garmin vs Apple Watch", ["garmin-deals-uk", "smartwatch-deals-uk"]),
 "kids-smartwatch-uk": ("kids' smartwatches", ["vtech-kidizoom-deals-uk", "best-tablet-for-kids-uk"]),
 "gaming-headset-deals-uk": ("gaming headset deals", ["gifts-for-gamers-uk", "gaming-gifts-under-25-uk"]),
 "crocs-deals-uk": ("Crocs deals", ["ugg-slippers-deals-uk", "stocking-fillers-for-kids"]),
 "north-face-deals-uk": ("The North Face deals", ["gifts-for-teenage-boys-2026", "christmas-gifts-for-men-2026"]),
 "jo-malone-deals-uk": ("Jo Malone deals", ["perfume-deals-uk", "beauty-gift-sets-uk"]),
 "digital-christmas-gifts-uk": ("digital gifts you can send by email", ["gift-cards-christmas-uk", "last-minute-christmas-gifts-uk"]),
 "gifts-for-teaching-assistants-uk": ("gifts for teaching assistants", ["christmas-gifts-for-teachers-uk", "secret-santa-gifts-under-10"]),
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
