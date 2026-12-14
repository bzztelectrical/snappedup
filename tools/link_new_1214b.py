# 14 Dec evening: link each new page from 1-2 related existing guides (appends to their "See also" line).
import json, re
L = {
 "ipad-accessories-uk": ("iPad accessories", ["ipad-deals-uk", "apple-pencil-deals-uk"]),
 "kindle-accessories-uk": ("Kindle accessories", ["kindle-vs-kindle-paperwhite", "gifts-for-book-lovers-uk"]),
 "kindle-vs-kindle-colorsoft-uk": ("Kindle vs Kindle Colorsoft", ["kindle-vs-kindle-paperwhite", "kindle-paperwhite-vs-signature-edition-uk"]),
 "oral-b-vs-philips-sonicare-uk": ("Oral-B vs Philips Sonicare", ["electric-toothbrush-deals-uk"]),
 "ninja-vs-cosori-air-fryer-uk": ("Ninja vs Cosori air fryer", ["air-fryer-deals-uk", "ninja-double-stack-deals-uk"]),
 "ninja-crispi-deals-uk": ("Ninja CRISPi deals", ["air-fryer-deals-uk", "ninja-double-stack-deals-uk"]),
 "stanley-vs-owala-uk": ("Stanley vs Owala", ["stanley-cup-deals-uk", "stocking-fillers-for-teenage-girls-uk"]),
 "home-gym-equipment-deals-uk": ("home gym equipment deals", ["treadmill-deals-uk", "january-sales-2027-uk"]),
 "massage-gun-deals-uk": ("massage gun deals", ["gifts-for-runners-uk", "gifts-for-men-who-have-everything-uk"]),
 "sage-bambino-vs-delonghi-dedica-uk": ("Sage Bambino vs De'Longhi Dedica", ["bean-to-cup-coffee-machine-deals-uk", "gifts-for-coffee-lovers-uk"]),
 "nespresso-vertuo-pop-vs-next-uk": ("Nespresso Vertuo Pop vs Next", ["nespresso-deals-uk", "gifts-for-coffee-lovers-uk"]),
 "nintendo-switch-2-vs-switch-oled-uk": ("Switch 2 vs Switch OLED", ["nintendo-switch-2-accessories-uk", "ps5-vs-nintendo-switch-2"]),
 "last-minute-christmas-gifts-for-kids-uk": ("last-minute gifts for kids", ["last-minute-christmas-gifts-uk", "christmas-gifts-for-kids-under-20"]),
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
