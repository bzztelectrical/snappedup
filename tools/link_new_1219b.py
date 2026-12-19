# 19 Dec: link model pages.
import json, re
L = {
 "kindle-deals-uk": ("Kindle deals", ["kindle-black-friday-deals-2026", "kindle-paperwhite-deals-uk", "kindle-vs-kindle-paperwhite", "kindle-accessories-uk", "boxing-day-kindle-deals-uk"]),
 "echo-show-8-deals-uk": ("Echo Show 8 deals", ["echo-show-deals-uk", "which-echo-show-to-buy-uk", "echo-show-5-deals-uk"]),
 "sony-ult-wear-deals-uk": ("Sony ULT Wear deals", ["sony-headphones-deals-uk", "noise-cancelling-headphones-deals-uk"]),
 "sony-wh-1000xm4-deals-uk": ("Sony WH-1000XM4 deals", ["sony-wh-1000xm-deals-uk", "sony-headphones-deals-uk", "sony-wh-1000xm5-deals-uk"]),
 "ultimate-ears-boom-4-deals-uk": ("UE BOOM 4 deals", ["jbl-speaker-deals-uk"]),
 "sony-ult-field-3-deals-uk": ("Sony ULT Field 3 deals", ["jbl-speaker-deals-uk", "sony-headphones-deals-uk"]),
 "jbl-go-4-deals-uk": ("JBL GO 4 deals", ["jbl-speaker-deals-uk", "jbl-flip-7-vs-charge-6-uk"]),
 "ninja-combi-deals-uk": ("Ninja Combi deals", ["ninja-air-fryer-deals-uk", "ninja-black-friday-deals-2026", "boxing-day-air-fryer-deals-uk"]),
 "ninja-speedi-deals-uk": ("Ninja Speedi deals", ["ninja-air-fryer-deals-uk", "ninja-black-friday-deals-2026"]),
 "ninja-foodi-smartlid-deals-uk": ("Ninja Foodi SmartLid deals", ["ninja-air-fryer-deals-uk", "ninja-black-friday-deals-2026"]),
 "dyson-supersonic-deals-uk": ("Dyson Supersonic deals", ["dyson-hair-care-deals-uk", "dyson-black-friday-deals-2026", "dyson-airwrap-deals-uk", "ghd-deals-uk"]),
 "ghd-helios-deals-uk": ("ghd Helios deals", ["ghd-deals-uk", "ghd-black-friday-deals-2026"]),
 "logitech-mx-master-3s-deals-uk": ("Logitech MX Master 3S deals", ["logitech-mouse-deals-uk", "logitech-keyboard-deals-uk"]),
 "instax-mini-12-deals-uk": ("instax mini 12 deals", ["instax-mini-camera-deals-uk"]),
 "garmin-forerunner-55-deals-uk": ("Forerunner 55 deals", ["garmin-forerunner-deals-uk", "garmin-forerunner-70-vs-165-vs-265-uk"]),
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
