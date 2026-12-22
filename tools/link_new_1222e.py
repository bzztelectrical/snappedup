# 22 Dec 21:31: sweep batch 4 links.
import json, re
L = {
 "fire-tv-stick-4k-plus-vs-4k-max-uk": ("Fire TV Stick 4K Plus vs 4K Max", ["fire-tv-stick-deals-uk", "fire-tv-stick-4k-max-deals-uk", "fire-tv-stick-hd-vs-4k-vs-4k-max-uk"]),
 "powerbeats-pro-2-vs-airpods-pro-3-uk": ("Powerbeats Pro 2 vs AirPods Pro 3", ["powerbeats-pro-2-deals-uk", "airpods-pro-deals-uk", "gifts-for-runners-uk", "beats-deals-uk"]),
 "mario-kart-world-vs-mario-kart-8-deluxe-uk": ("Mario Kart World vs Mario Kart 8 Deluxe", ["mario-kart-world-deals-uk", "nintendo-switch-2-mario-kart-bundle-deals-uk", "nintendo-switch-2-games-deals-uk", "super-mario-switch-games-deals-uk"]),
 "toniebox-2-starter-set-deals-uk": ("Toniebox 2 starter sets", ["toniebox-2-deals-uk", "tonies-deals-uk", "yoto-vs-toniebox-uk"]),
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
