# 11 Dec evening: link each new page from 1-2 related existing guides (appends to their "See also" line).
import json, re
L = {
 "gifts-for-3-year-old-boys-uk": ("gifts for 3 year old boys", ["best-toys-for-3-year-olds-2026", "paw-patrol-toys-deals-uk"]),
 "gifts-for-3-year-old-girls-uk": ("gifts for 3 year old girls", ["best-toys-for-3-year-olds-2026", "christmas-gifts-by-age-uk"]),
 "gifts-for-4-year-old-boys-uk": ("gifts for 4 year old boys", ["best-gifts-for-4-year-olds-2026", "gifts-for-5-year-old-boys-uk"]),
 "gifts-for-4-year-old-girls-uk": ("gifts for 4 year old girls", ["best-gifts-for-4-year-olds-2026", "gifts-for-5-year-old-girls-uk"]),
 "gifts-for-11-year-old-boys-uk": ("gifts for 11 year old boys", ["gifts-for-10-year-old-boys-uk", "gifts-for-12-year-old-boys-uk"]),
 "gifts-for-11-year-old-girls-uk": ("gifts for 11 year old girls", ["gifts-for-10-year-old-girls-uk", "gifts-for-12-year-old-girls-uk"]),
 "ninja-creami-vs-slushi-uk": ("Ninja Creami vs Slushi", ["ninja-creami-deals-uk", "ninja-slushi-deals-uk"]),
 "super-mario-gifts-uk": ("Super Mario gifts", ["nintendo-switch-2-games-deals-uk", "gifts-for-gamers-uk"]),
 "best-soft-toys-christmas-2026-uk": ("best soft toys for Christmas", ["squishmallows-deals-uk", "trending-toys-christmas-2026-uk"]),
 "kids-scooter-deals-uk": ("kids' scooter deals", ["christmas-gifts-for-kids-under-20", "gifts-for-5-year-old-boys-uk"]),
 "christmas-gifts-for-teachers-uk": ("Christmas gifts for teachers", ["christmas-gifts-under-10-uk", "secret-santa-gifts-under-10"]),
 "bluey-toys-uk": ("Bluey toys", ["toniebox-2-deals-uk", "best-toys-for-3-year-olds-2026"]),
 "peppa-pig-toys-uk": ("Peppa Pig toys", ["best-gifts-for-2-year-olds-2026", "trending-toys-christmas-2026-uk"]),
 "vtech-kidizoom-deals-uk": ("VTech KidiZoom deals", ["stem-gifts-for-kids", "best-gifts-for-7-year-olds-2026"]),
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
