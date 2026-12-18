# 18 Dec pm: link Boxing Day model pages.
import json, re
L = {
 "boxing-day-ipad-deals-uk": ("Boxing Day iPad deals", ["ipad-deals-uk", "ipad-air-deals-uk", "boxing-day-apple-deals-uk", "boxing-day-sales-2026-uk", "amazon-boxing-day-sale-2026"]),
 "boxing-day-airpods-deals-uk": ("Boxing Day AirPods deals", ["airpods-pro-deals-uk", "airpods-4-deals-uk", "airpods-black-friday-deals-2026", "boxing-day-headphones-deals-uk", "boxing-day-apple-deals-uk"]),
 "boxing-day-kindle-deals-uk": ("Boxing Day Kindle deals", ["kindle-black-friday-deals-2026", "kindle-paperwhite-deals-uk", "amazon-boxing-day-sale-2026"]),
 "boxing-day-fire-tv-stick-deals-uk": ("Boxing Day Fire TV Stick deals", ["fire-tv-stick-deals-uk", "fire-tv-stick-4k-max-deals-uk", "amazon-boxing-day-sale-2026", "boxing-day-tv-deals-uk"]),
 "boxing-day-meta-quest-deals-uk": ("Boxing Day Meta Quest deals", ["meta-quest-3s-deals-uk", "boxing-day-sales-2026-uk"]),
 "boxing-day-pokemon-deals-uk": ("Boxing Day Pokémon deals", ["pokemon-tcg-black-friday-deals-2026", "boxing-day-lego-deals-uk", "boxing-day-sales-2026-uk"]),
 "boxing-day-dyson-deals-uk": ("Boxing Day Dyson deals", ["dyson-black-friday-deals-2026", "dyson-airwrap-deals-uk", "dyson-v15-deals-uk", "dyson-v8-deals-uk", "boxing-day-vacuum-deals-uk"]),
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
