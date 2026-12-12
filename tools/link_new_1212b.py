# 12 Dec evening: link each new page from 1-2 related existing guides (appends to their "See also" line).
import json, re
L = {
 "wooden-toys-christmas-2026-uk": ("best wooden toys", ["best-gifts-for-1-year-olds-2026", "trending-toys-christmas-2026-uk"]),
 "gifts-for-7-year-old-boys-uk": ("gifts for 7 year old boys", ["best-gifts-for-7-year-olds-2026", "christmas-gifts-by-age-uk"]),
 "stocking-fillers-for-teenage-boys-uk": ("stocking fillers for teenage boys", ["gifts-for-teenage-boys-2026", "stocking-fillers-for-kids"]),
 "stocking-fillers-for-teenage-girls-uk": ("stocking fillers for teenage girls", ["gifts-for-teenage-girls-2026", "beauty-stocking-fillers-uk"]),
 "spider-man-toys-uk": ("Spider-Man toys", ["trending-toys-christmas-2026-uk", "gifts-for-5-year-old-boys-uk"]),
 "kids-craft-kits-uk": ("craft kits for kids", ["stem-gifts-for-kids", "gifts-for-8-year-old-girls-uk"]),
 "sony-wh-1000xm5-vs-xm6-uk": ("Sony XM5 vs XM6", ["sony-headphones-deals-uk", "noise-cancelling-headphones-deals-uk"]),
 "airpods-pro-3-vs-sony-wf-1000xm5-uk": ("AirPods Pro 3 vs Sony WF-1000XM5", ["airpods-pro-deals-uk", "wireless-earbuds-deals-uk"]),
 "roborock-vs-dreame-uk": ("Roborock vs Dreame", ["robot-vacuum-deals-uk", "smart-home-gifts-uk"]),
 "last-minute-christmas-gifts-for-wife-uk": ("last-minute gifts for your wife", ["last-minute-christmas-gifts-uk", "best-christmas-gifts-for-wife-2026"]),
 "last-minute-christmas-gifts-for-him-uk": ("last-minute gifts for him", ["last-minute-christmas-gifts-uk", "what-to-get-my-husband-for-christmas"]),
 "kids-headphones-deals-uk": ("kids' headphones", ["best-tablet-for-kids-uk", "yoto-vs-toniebox-uk"]),
 "gaming-gifts-under-25-uk": ("gaming gifts under £25", ["gifts-for-gamers-uk", "ps5-games-deals-uk"]),
 "gift-cards-christmas-uk": ("Christmas gift cards", ["christmas-last-posting-dates-2026-uk", "christmas-eve-box-ideas-uk"]),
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
