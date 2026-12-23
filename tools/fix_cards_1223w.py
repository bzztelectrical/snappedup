# Weekly growth run 23 Dec: leak audit fixes. Cards whose live listing is the right product but sat outside the 0.4x
# price guard (so the page kept showing an old, much higher price), cards that sent people to Renewed/refurbished or a
# different product, all re-pointed to the exact Amazon listing at today's price (data/amz-prices.json, 22-23 Dec).
import json, glob, re
D = json.load(open("data/amz-prices.json"))
def L(a): return D["asin=" + a] if "asin=" + a in D else next(v for v in D.values() if v.get("asin") == a)
FIX = [  # (name contains, slug or None for all, new asin, new name or None)
    ("Fire TV Stick HD", None, "B0DJGCX6Q2", None),
    ("Fire TV Stick 4K Select", None, "B0CN41YQKQ", None),
    ("Ring Battery Video Doorbell 2K + Ring Indoor", None, "B0GTZJCSK5", "Ring Battery Video Doorbell 2K + Indoor Camera Plus bundle"),
    ("Ring Battery Video Doorbell + Ring Indoor Cam", None, "B0GTZJCSK5", "Ring Battery Video Doorbell 2K + Indoor Camera Plus bundle"),
    ("Philips Baristina Espresso Machine + Milk", "amazon-black-friday-2026-uk", "B0GX6SV4Z7", "Philips Baristina Espresso Machine"),
    ("Amazon Echo Show 8", "amazon-music-unlimited-free-trial-uk", "B0DTQFN969", "Amazon Echo Show 8 (newest gen)"),
    ("Amazon Echo Show 8", "boxing-day-sales-2026-uk", "B0DTQFN969", "Amazon Echo Show 8 (newest gen)"),
    ("LG C6 65-inch OLED", None, "B0GT9SP9M3", None),
    ("Lego Disney Advent Calendar 2026", None, "B0GGSM57DD", "LEGO Disney Princess Advent Calendar 2026 (43298)"),
    ("Yihelian women's oversized", None, "B0HB49ZGW9", None),
]
SEARCH = [("Lavazza Tabli tab coffee machine", "Lavazza+Tabli+coffee+machine"), ("Me To You Tatty Teddy fluffy socks", "Me+to+You+Tatty+Teddy+socks")]
DROP = [("Garmin fēnix 8 (47mm)", "amazon-black-friday-2026-uk"), ("Garmin fēnix 8 (47mm)", "gifts-for-runners-uk")]  # only Renewed listings on Amazon UK
n = 0
for f in glob.glob("content/posts/*.json"):
    raw = open(f).read(); p = json.loads(raw); ch = False; ds = p.get("deals") or []
    for d in list(ds):
        if "amazon.co.uk" not in d.get("url", ""): continue
        for nm, sl, a, new in FIX:
            if nm in d["name"] and (sl is None or p.get("slug") == sl):
                l = L(a); d["url"] = f"https://www.amazon.co.uk/dp/{a}"; d["price"] = l["p"]; d["pricedOn"] = l["at"][:10]
                if new: d["name"] = new
                d.pop("liveNote", None); ch = True; n += 1
        for nm, q in SEARCH:
            if nm in d["name"]: d["url"] = f"https://www.amazon.co.uk/s?k={q}"; ch = True; n += 1
        for nm, sl in DROP:
            if nm in d["name"] and p.get("slug") == sl: ds.remove(d); ch = True; n += 1
    if ch:
        ind = 2 if raw.startswith("{\n  ") else None
        open(f, "w").write(json.dumps(p, ensure_ascii=False, indent=ind) + ("\n" if raw.endswith("\n") else ""))
print("cards fixed:", n)
# gifts-for-runners-uk: the fēnix 8 (deal 10) was the splurge pick in the short answer; claims about "33% off" and
# "Garmin is the brand to buy this week" came from 23 Nov prices and are no longer true.
f = "content/posts/guide-gifts-for-runners-uk.json"; raw = open(f).read(); p = json.loads(raw)
p["intro"] = p["intro"].replace(" Best splurge: the Garmin fēnix 8 at {{d:10}}.**", ".**").replace(" on Amazon, 33% off and cheaper than it was last week.", " on Amazon.").replace("racing socks at £11.19.", "racing socks at {{d:0}}.").replace("{{d:0}}..**", "{{d:0}}.**")
p["body"] = p["body"].replace(" The fēnix 8 is for trail, ultra and outdoor types who want maps and long battery life.", "").replace("Garmin is the brand to buy this week: the Forerunner 265 and the Forerunner 70 are both well below their usual prices. ", "")
open(f, "w").write(json.dumps(p, ensure_ascii=False, indent=2 if raw.startswith("{\n  ") else None) + ("\n" if raw.endswith("\n") else ""))
# Single-card pages had no "Our top picks" box (needs 2+ Amazon cards): add the obvious cheaper alternative.
ADD = {"apple-pencil-pro-deals-uk": ("Apple Pencil (USB-C)", "B0CL7DZXB2", "Cheaper alternative", "No pressure sensitivity and no wireless charging; check it supports your iPad model."),
       "dualsense-edge-deals-uk": ("PlayStation DualSense Wireless Controller (Cosmic Red)", "B094WRT8PD", "Standard controller", "The normal PS5 pad: no back paddles or swappable sticks, at a fraction of the price.")}
for s, (nm, a, v, note) in ADD.items():
    f = f"content/posts/guide-{s}.json"; raw = open(f).read(); p = json.loads(raw)
    if any(a in d["url"] for d in p["deals"]): continue
    l = L(a); p["deals"].append({"name": nm, "retailer": "Amazon", "price": l["p"], "url": f"https://www.amazon.co.uk/dp/{a}", "verdict": v, "verdictLevel": "good", "note": note, "pricedOn": l["at"][:10]})
    open(f, "w").write(json.dumps(p, ensure_ascii=False, indent=2 if raw.startswith("{\n  ") else None) + ("\n" if raw.endswith("\n") else ""))
