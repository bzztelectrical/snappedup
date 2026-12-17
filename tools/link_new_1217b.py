# 17 Dec afternoon: link each new page from 1-2 related existing guides (appends to their "See also" line).
import json, re
L = {
 "ipad-air-deals-uk": ("iPad Air deals", ["ipad-deals-uk", "ipad-vs-ipad-air-uk", "apple-deals-uk", "best-ipad-for-students-uk"]),
 "ipad-pro-deals-uk": ("iPad Pro deals", ["ipad-deals-uk", "apple-deals-uk"]),
 "macbook-air-deals-uk": ("MacBook Air deals", ["laptop-deals-uk", "apple-deals-uk", "ipad-vs-macbook-air-uk", "macbook-neo-vs-macbook-air-uk"]),
 "macbook-neo-deals-uk": ("MacBook Neo deals", ["laptop-deals-uk", "macbook-neo-vs-macbook-air-uk", "apple-deals-uk"]),
 "macbook-pro-deals-uk": ("MacBook Pro deals", ["laptop-deals-uk", "apple-deals-uk"]),
 "mac-mini-deals-uk": ("Mac mini deals", ["mac-mini-m4-vs-m6-uk", "apple-deals-uk"]),
 "airpods-4-deals-uk": ("AirPods 4 deals", ["airpods-black-friday-deals-2026", "airpods-4-vs-airpods-5-uk", "airpods-pro-deals-uk"]),
 "airpods-max-deals-uk": ("AirPods Max deals", ["airpods-black-friday-deals-2026", "noise-cancelling-headphones-deals-uk", "apple-deals-uk"]),
 "kindle-paperwhite-deals-uk": ("Kindle Paperwhite deals", ["kindle-black-friday-deals-2026", "kindle-paperwhite-vs-signature-edition-uk", "kindle-vs-kindle-paperwhite"]),
 "apple-watch-se-3-deals-uk": ("Apple Watch SE 3 deals", ["apple-watch-deals-uk", "apple-watch-se-3-vs-series-11", "apple-deals-uk"]),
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
