# 17 Dec morning: link each new page from 1-2 related existing guides (appends to their "See also" line).
import json, re
L = {
 "airtag-accessories-uk": ("AirTag accessories", ["airtag-deals-uk", "apple-deals-uk", "tech-gifts-under-50-uk"]),
 "pokemon-card-accessories-uk": ("Pokémon card sleeves, toploaders and binders", ["best-pokemon-packs-to-buy-uk", "pokemon-tcg-black-friday-deals-2026", "pokemon-elite-trainer-box-deals-uk"]),
 "ipad-for-kids-uk": ("best iPad for kids", ["ipad-deals-uk", "best-tablet-for-kids-uk", "best-ipad-for-students-uk"]),
 "tech-gifts-under-30-uk": ("tech gifts under £30", ["tech-gifts-under-50-uk", "smart-home-gifts-uk"]),
 "tech-gifts-under-100-uk": ("tech gifts under £100", ["tech-gifts-under-50-uk", "noise-cancelling-headphones-deals-uk"]),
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
