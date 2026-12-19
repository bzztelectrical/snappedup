# 19 Dec: link last-minute intent pages.
import json, re
L = {
 "last-minute-christmas-gifts-for-friends-uk": ("Last minute gifts for friends", ["last-minute-christmas-gifts-uk", "secret-santa-gifts-under-10"]),
 "last-minute-christmas-gifts-for-coworkers-uk": ("Last minute gifts for coworkers", ["last-minute-christmas-gifts-uk", "secret-santa-gifts-for-work", "secret-santa-gifts-under-10"]),
 "last-minute-christmas-gifts-for-family-uk": ("Last minute gifts for the family", ["last-minute-christmas-gifts-uk", "last-minute-christmas-gifts-for-kids-uk"]),
 "last-minute-christmas-gifts-for-mother-in-law-uk": ("Last minute gifts for your mother-in-law", ["last-minute-christmas-gifts-uk", "last-minute-christmas-gifts-for-mum-uk", "christmas-gifts-for-her-under-50"]),
 "last-minute-christmas-gifts-for-boyfriend-uk": ("Last minute gifts for your boyfriend", ["last-minute-christmas-gifts-uk", "last-minute-christmas-gifts-for-him-uk", "gifts-for-boyfriend-christmas-2026"]),
 "gifts-for-dad-who-wants-nothing-uk": ("Gifts for a dad who wants nothing", ["last-minute-christmas-gifts-for-dad-uk", "last-minute-christmas-gifts-for-him-uk"]),
 "gifts-that-arrive-before-christmas-uk": ("Gifts that arrive before Christmas", ["last-minute-christmas-gifts-uk", "digital-christmas-gifts-uk", "gift-cards-christmas-uk", "last-minute-christmas-gifts-for-her-uk", "last-minute-christmas-gifts-for-him-uk", "last-minute-christmas-gifts-for-wife-uk"]),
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
