# 22 Dec: sweep batch 1 links.
import json, re
L = {
 "kindle-scribe-colorsoft-vs-remarkable-paper-pro-uk": ("Kindle Scribe Colorsoft vs reMarkable Paper Pro", ["kindle-scribe-colorsoft-deals-uk", "remarkable-tablet-deals-uk", "kindle-scribe-deals-uk", "kindle-scribe-vs-scribe-colorsoft-uk"]),
 "amazon-kids-tablet-8-vs-11-uk": ("Amazon Kids Tablet 8 vs 11", ["amazon-kids-tablet-deals-uk", "amazon-kids-tablet-8-deals-uk", "best-tablet-for-kids-uk"]),
 "echo-show-5-vs-8-vs-11-uk": ("Echo Show 5 vs 8 vs 11", ["echo-show-deals-uk", "which-echo-show-to-buy-uk", "echo-show-8-deals-uk", "echo-show-11-deals-uk", "echo-show-5-deals-uk"]),
 "fire-tv-cube-vs-fire-tv-stick-4k-max-uk": ("Fire TV Cube vs Fire TV Stick 4K Max", ["fire-tv-stick-deals-uk", "fire-tv-cube-deals-uk", "fire-tv-stick-4k-max-deals-uk", "fire-tv-stick-hd-vs-4k-vs-4k-max-uk"]),
 "jbl-go-4-vs-clip-5-uk": ("JBL Go 4 vs Clip 5", ["jbl-go-4-deals-uk", "jbl-speaker-deals-uk", "bluetooth-speaker-deals-uk"]),
 "sennheiser-momentum-4-vs-sony-wh-1000xm5-uk": ("Sennheiser Momentum 4 vs Sony WH-1000XM5", ["sennheiser-momentum-4-deals-uk", "sony-wh-1000xm5-deals-uk", "noise-cancelling-headphones-deals-uk", "sony-headphones-deals-uk"]),
 "yankee-candle-gift-set-deals-uk": ("Yankee Candle gift sets", ["yankee-candle-deals-uk", "stocking-fillers-for-women", "christmas-gifts-under-30-uk"]),
 "molton-brown-gift-set-deals-uk": ("Molton Brown gift sets", ["molton-brown-deals-uk", "beauty-gift-sets-uk", "stocking-fillers-for-men"]),
 "brio-train-set-deals-uk": ("BRIO train sets", ["brio-deals-uk", "wooden-toys-christmas-2026-uk", "best-gifts-for-2-year-olds-2026"]),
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
