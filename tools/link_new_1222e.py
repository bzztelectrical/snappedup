# 22 Dec evening: parent links for the 7 hand-built model pages.
import json, re
L = {
 "delonghi-magnifica-deals-uk": ("De'Longhi Magnifica deals", ["delonghi-coffee-machine-deals-uk", "bean-to-cup-coffee-machine-deals-uk", "boxing-day-coffee-machine-deals-uk"]),
 "sage-barista-express-deals-uk": ("Sage Barista Express deals", ["sage-coffee-machine-deals-uk", "bean-to-cup-coffee-machine-deals-uk", "boxing-day-coffee-machine-deals-uk", "sage-bambino-vs-delonghi-dedica-uk"]),
 "samsung-galaxy-watch-8-deals-uk": ("Samsung Galaxy Watch8 deals", ["samsung-galaxy-watch-deals-uk", "smartwatch-deals-uk"]),
 "ghd-chronos-deals-uk": ("ghd Chronos deals", ["ghd-deals-uk", "hair-straightener-deals-uk"]),
 "dji-neo-2-deals-uk": ("DJI Neo 2 deals", ["dji-deals-uk", "dji-neo-deals-uk", "drone-deals-uk"]),
 "dji-mini-5-pro-deals-uk": ("DJI Mini 5 Pro deals", ["dji-deals-uk", "drone-deals-uk"]),
 "shark-stratos-deals-uk": ("Shark Stratos deals", ["shark-cordless-vacuum-deals-uk", "shark-powerdetect-deals-uk", "boxing-day-vacuum-deals-uk", "shark-vs-dyson-cordless"]),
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
