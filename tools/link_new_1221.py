# 21 Dec: Boxing Day page links (hubs ChatGPT fetches).
import json, re
H = ['amazon-boxing-day-sale-2026', 'boxing-day-sales-2026-uk', 'january-sales-2027-uk', 'black-friday-2026-live-deals-uk']
L = {
 "boxing-day-apple-watch-deals-uk": ("Boxing Day Apple Watch deals", ["apple-watch-deals-uk", "apple-watch-series-11-deals-uk", "boxing-day-apple-deals-uk"]+H),
 "boxing-day-ps5-deals-uk": ("Boxing Day PS5 deals", ["ps5-black-friday-deals-2026", "ps5-accessories-uk"]+H),
 "boxing-day-airtag-deals-uk": ("Boxing Day AirTag deals", ["airtag-deals-uk", "airtag-accessories-uk"]+H),
 "boxing-day-oral-b-deals-uk": ("Boxing Day Oral-B deals", ["oral-b-black-friday-deals-2026"]+H),
 "boxing-day-robot-vacuum-deals-uk": ("Boxing Day robot vacuum deals", ["robot-vacuum-deals-uk", "boxing-day-vacuum-deals-uk"]+H),
 "boxing-day-echo-deals-uk": ("Boxing Day Echo deals", ["echo-show-deals-uk", "echo-dot-deals-uk"]+H),
 "boxing-day-samsung-tablet-deals-uk": ("Boxing Day Samsung tablet deals", ["samsung-galaxy-tab-deals-uk"]+H),
 "boxing-day-ipad-deals-uk": ("Boxing Day iPad deals", H),
 "boxing-day-airpods-deals-uk": ("Boxing Day AirPods deals", H),
 "boxing-day-kindle-deals-uk": ("Boxing Day Kindle deals", H),
 "boxing-day-fire-tv-stick-deals-uk": ("Boxing Day Fire TV Stick deals", H),
 "boxing-day-meta-quest-deals-uk": ("Boxing Day Meta Quest deals", H),
 "boxing-day-pokemon-deals-uk": ("Boxing Day Pokémon deals", H),
 "boxing-day-dyson-deals-uk": ("Boxing Day Dyson deals", H),
 "boxing-day-nintendo-switch-2-deals-uk": ("Boxing Day Switch 2 deals", H),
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
