# 21 Dec: darts links.
import json, re
L = {
 "luke-littler-darts-deals-uk": ("Luke Littler darts deals", ["christmas-gifts-for-dad-2026", "christmas-gifts-for-men-2026", "last-minute-christmas-gifts-for-dad-uk", "christmas-eve-gifts-for-men-uk", "gifts-for-men-who-have-everything-uk", "secret-santa-gifts-for-men"]),
 "dartboard-deals-uk": ("Dartboard deals", ["christmas-gifts-for-dad-2026", "christmas-gifts-for-men-2026", "gifts-for-dad-who-wants-nothing-uk", "boxing-day-sales-2026-uk"]),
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
