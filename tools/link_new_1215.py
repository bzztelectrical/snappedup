# 15 Dec morning: link each new page from 1-2 related existing guides (appends to their "See also" line).
import json, re
L = {
 "dyson-v15-vs-v12-vs-v8-uk": ("Dyson V15 vs V12 vs V8", ["dyson-v15-deals-uk", "shark-vs-dyson-cordless", "dyson-black-friday-deals-2026"]),
 "best-electric-toothbrush-for-kids-uk": ("best electric toothbrush for kids", ["electric-toothbrush-deals-uk", "oral-b-vs-philips-sonicare-uk", "oral-b-black-friday-deals-2026"]),
 "airpods-accessories-uk": ("AirPods accessories", ["airpods-pro-deals-uk", "airpods-5-vs-airpods-pro-3", "airpods-pro-3-case-uk"]),
 "ipad-vs-macbook-air-uk": ("iPad vs MacBook Air", ["ipad-deals-uk", "ipad-vs-ipad-air-uk", "laptop-deals-uk"]),
 "apple-pencil-vs-logitech-crayon-uk": ("Apple Pencil vs Logitech Crayon", ["apple-pencil-deals-uk", "ipad-accessories-uk", "ipad-deals-uk"]),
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
