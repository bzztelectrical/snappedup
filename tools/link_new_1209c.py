# 9 Dec evening: link each new page from 1-2 related existing guides (appends to their "See also" line).
import json, re
L = {
 "kpop-demon-hunters-toys-uk": ("K-Pop Demon Hunters toys", ["trending-toys-christmas-2026-uk", "gifts-for-teenage-girls-2026"]),
 "yoto-vs-toniebox-uk": ("Yoto vs Toniebox", ["toniebox-2-deals-uk", "best-toys-for-3-year-olds-2026"]),
 "toy-story-5-toys-uk": ("Toy Story 5 toys", ["trending-toys-christmas-2026-uk", "best-toys-for-5-year-olds-2026"]),
 "lego-smart-play-deals-uk": ("LEGO Smart Play deals", ["lego-star-wars-deals-uk", "lego-black-friday-deals-2026"]),
 "liqueur-gifts-uk": ("liqueur gifts", ["christmas-drinks-deals-uk", "gin-gifts-uk"]),
 "beauty-gift-sets-uk": ("beauty gift sets", ["beauty-stocking-fillers-uk", "christmas-gifts-for-women-2026"]),
 "sol-de-janeiro-deals-uk": ("Sol de Janeiro deals", ["perfume-deals-uk", "gifts-for-teenage-girls-2026"]),
 "charlotte-tilbury-deals-uk": ("Charlotte Tilbury deals", ["best-christmas-gifts-for-wife-2026", "beauty-stocking-fillers-uk"]),
 "chocolate-tubs-prices-uk": ("chocolate tub prices", ["christmas-chocolate-deals-uk", "luxury-chocolate-gifts-uk"]),
 "lindt-lindor-deals-uk": ("Lindt Lindor deals", ["christmas-chocolate-deals-uk", "secret-santa-gifts-under-10"]),
 "hotel-chocolat-velvetiser-deals-uk": ("Hotel Chocolat Velvetiser", ["luxury-chocolate-gifts-uk", "gifts-for-coffee-lovers-uk"]),
 "minecraft-gifts-uk": ("Minecraft gifts", ["lego-minecraft-deals-uk", "gifts-for-gamers-uk"]),
 "christmas-gifts-under-10-uk": ("Christmas gifts under £10", ["secret-santa-gifts-under-10", "christmas-gifts-under-20-uk"]),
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
