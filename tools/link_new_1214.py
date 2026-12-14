# 14 Dec morning: link each new page from 1-2 related existing guides (appends to their "See also" line).
import json, re
L = {
 "dyson-airwrap-vs-shark-flexstyle-uk": ("Dyson Airwrap vs Shark FlexStyle", ["dyson-airwrap-deals-uk", "shark-flexstyle-deals-uk"]),
 "dyson-airwrap-alternatives-uk": ("Dyson Airwrap alternatives", ["dyson-airwrap-deals-uk", "hair-straightener-deals-uk"]),
 "meta-quest-3s-accessories-uk": ("Meta Quest 3S accessories", ["meta-quest-3s-deals-uk", "gifts-for-gamers-uk"]),
 "apple-watch-straps-uk": ("Apple Watch straps and accessories", ["apple-watch-deals-uk", "apple-watch-se-3-vs-series-11"]),
 "last-minute-christmas-gifts-for-teens-uk": ("last-minute gifts for teens", ["gifts-for-teenage-boys-2026", "gifts-for-teenage-girls-2026", "last-minute-christmas-gifts-uk"]),
 "last-minute-christmas-gifts-for-her-uk": ("last-minute gifts for her", ["last-minute-christmas-gifts-uk", "christmas-gifts-for-her-under-50", "last-minute-christmas-gifts-for-mum-uk"]),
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
