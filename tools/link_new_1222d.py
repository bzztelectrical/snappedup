# 22 Dec 16:31: sweep batch 3 links.
import json, re
L = {
 "jbl-charge-6-vs-sony-ult-field-3-vs-marshall-emberton-iii-uk": ("JBL Charge 6 vs Sony ULT Field 3 vs Marshall Emberton III", ["jbl-charge-6-deals-uk", "sony-ult-field-3-deals-uk", "marshall-emberton-iii-deals-uk", "bluetooth-speaker-deals-uk"]),
 "ultimate-ears-boom-4-vs-jbl-flip-7-uk": ("UE BOOM 4 vs JBL Flip 7", ["ultimate-ears-boom-4-deals-uk", "jbl-flip-7-deals-uk", "bluetooth-speaker-deals-uk"]),
 "elemis-gift-set-deals-uk": ("ELEMIS gift sets", ["elemis-deals-uk", "beauty-gift-sets-uk", "christmas-gifts-for-women-2026"]),
 "rituals-gift-set-for-her-uk": ("Rituals gift sets for her", ["rituals-gift-set-deals-uk", "beauty-gift-sets-uk", "last-minute-christmas-gifts-for-her-uk"]),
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
