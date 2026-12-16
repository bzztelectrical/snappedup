# 16 Dec morning: link each new page from 1-2 related existing guides (appends to their "See also" line).
import json, re
L = {
 "best-pokemon-packs-to-buy-uk": ("best Pokémon packs to buy right now", ["pokemon-tcg-black-friday-deals-2026", "pokemon-elite-trainer-box-deals-uk", "pokemon-gifts-uk"]),
 "pokemon-etb-vs-booster-bundle-uk": ("Pokémon ETB vs booster bundle", ["pokemon-elite-trainer-box-deals-uk", "pokemon-tcg-black-friday-deals-2026"]),
 "fire-tv-stick-vs-google-tv-streamer-uk": ("Fire TV Stick vs Google TV Streamer vs Roku", ["fire-tv-stick-deals-uk", "fire-tv-stick-hd-vs-4k-vs-4k-max-uk", "fire-tv-stick-vs-roku-uk"]),
 "airpods-4-vs-airpods-5-uk": ("AirPods 4 vs AirPods 5", ["airpods-black-friday-deals-2026", "airpods-5-vs-airpods-pro-3", "airpods-pro-deals-uk"]),
 "best-ipad-for-students-uk": ("best iPad for students", ["ipad-deals-uk", "ipad-vs-macbook-air-uk", "best-tablet-for-kids-uk"]),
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
