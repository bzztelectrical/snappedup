# 20 Dec: links.
import json, re
L = {
 "christmas-eve-gifts-for-kids-uk": ("Christmas Eve gifts for kids", ["christmas-eve-box-ideas-uk", "last-minute-christmas-gifts-for-kids-uk"]),
 "christmas-eve-gifts-for-adults-uk": ("Christmas Eve gifts for adults", ["christmas-eve-box-ideas-uk", "last-minute-christmas-gifts-uk"]),
 "christmas-eve-gifts-for-teens-uk": ("Christmas Eve gifts for teens", ["christmas-eve-box-ideas-uk", "last-minute-christmas-gifts-for-teens-uk"]),
 "christmas-eve-gifts-for-men-uk": ("Christmas Eve gifts for men", ["christmas-eve-box-ideas-uk", "last-minute-christmas-gifts-for-him-uk"]),
 "christmas-eve-gifts-for-her-uk": ("Christmas Eve gifts for her", ["christmas-eve-box-ideas-uk", "last-minute-christmas-gifts-for-her-uk"]),
 "boxing-day-nintendo-switch-2-deals-uk": ("Boxing Day Switch 2 deals", ["nintendo-switch-2-console-deals-uk", "nintendo-switch-2-black-friday-deals-2026", "boxing-day-sales-2026-uk", "nintendo-switch-2-accessories-uk"]),
 "ninja-woodfire-deals-uk": ("Ninja Woodfire deals", ["ninja-black-friday-deals-2026", "ninja-air-fryer-deals-uk"]),
 "dyson-v12-detect-slim-deals-uk": ("Dyson V12 deals", ["dyson-v15-vs-v12-vs-v8-uk", "dyson-v15-deals-uk", "dyson-black-friday-deals-2026"]),
 "jbl-charge-6-deals-uk": ("JBL Charge 6 deals", ["jbl-speaker-deals-uk", "jbl-flip-7-vs-charge-6-uk", "jbl-flip-7-deals-uk"]),
 "marshall-emberton-iii-deals-uk": ("Marshall Emberton III deals", ["jbl-speaker-deals-uk", "marshall-deals-uk"]),
 "bose-soundlink-flex-deals-uk": ("Bose SoundLink Flex deals", ["bose-headphones-deals-uk", "jbl-speaker-deals-uk"]),
 "echo-show-15-deals-uk": ("Echo Show 15 deals", ["echo-show-deals-uk", "which-echo-show-to-buy-uk", "echo-show-8-deals-uk"]),
 "kindle-paperwhite-signature-edition-deals-uk": ("Paperwhite Signature Edition deals", ["kindle-paperwhite-deals-uk", "kindle-paperwhite-vs-signature-edition-uk", "kindle-deals-uk"]),
 "apple-pencil-pro-deals-uk": ("Apple Pencil Pro deals", ["ipad-accessories-uk", "ipad-air-deals-uk", "ipad-pro-deals-uk"]),
 "dualsense-edge-deals-uk": ("DualSense Edge deals", ["ps5-accessories-uk", "ps5-black-friday-deals-2026"]),
 "nintendo-switch-2-mario-kart-bundle-deals-uk": ("Switch 2 Mario Kart bundle deals", ["nintendo-switch-2-console-deals-uk", "nintendo-switch-2-black-friday-deals-2026"]),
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
