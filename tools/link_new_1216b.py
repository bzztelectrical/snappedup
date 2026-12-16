# 16 Dec evening: link tonight's pages from related guides, and track 130+ more products for the next price run.
import json, re, os
L = {"gta-6-ps5-price-uk": ("GTA 6 PS5 price", ["ps5-black-friday-deals-2026", "ps5-stock-uk", "ps5-games-deals-uk", "gifts-for-gamers-uk", "ps5-accessories-uk"]),
 "led-face-mask-deals-uk": ("LED face masks compared", ["beauty-gift-sets-uk", "gifts-for-women-who-have-everything-uk", "hair-dryer-deals-uk", "january-sales-2027-uk"]),
 "braun-vs-philips-lumea-ipl-uk": ("Braun vs Philips Lumea IPL", ["electric-shaver-deals-uk", "hair-straightener-deals-uk", "january-sales-2027-uk"]),
 "sad-lamp-deals-uk": ("SAD lamps", ["sunrise-alarm-clock-deals-uk", "cheapest-way-to-keep-warm-uk"]),
 "air-purifier-deals-uk": ("air purifier deals", ["dehumidifier-deals-uk", "smart-home-gifts-uk", "robot-vacuum-deals-uk"]),
 "mini-projector-deals-uk": ("mini projector deals", ["tv-black-friday-deals-2026", "fire-tv-stick-deals-uk", "gifts-for-men-who-have-everything-uk"]),
 "43-inch-tv-deals-uk": ("43 and 50-inch TV deals", ["tv-black-friday-deals-2026", "55-inch-tv-deals-uk", "65-inch-tv-deals-uk", "boxing-day-tv-deals-uk"]),
 "garmin-venu-3-vs-venu-4-uk": ("Garmin Venu 3 vs Venu 4", ["garmin-deals-uk", "garmin-vs-apple-watch-uk", "garmin-forerunner-70-vs-165-vs-265-uk", "smartwatch-deals-uk"]),
 "coros-pace-3-vs-pace-4-uk": ("COROS Pace 3 vs Pace 4", ["garmin-forerunner-70-vs-165-vs-265-uk", "gifts-for-runners-uk", "smartwatch-deals-uk"]),
 "mac-mini-m4-vs-m6-uk": ("Mac mini M4 vs M6", ["apple-deals-uk", "macbook-neo-vs-macbook-air-uk", "laptop-deals-uk"]),
 "dji-mini-4k-vs-mini-4-pro-uk": ("DJI Mini 4K vs Mini 4 Pro", ["instant-camera-deals-uk", "gifts-for-men-who-have-everything-uk"]),
 "nutribullet-vs-ninja-blender-uk": ("nutribullet vs Ninja blender", ["ninja-black-friday-deals-2026", "ninja-creami-deals-uk", "home-gym-equipment-deals-uk", "gifts-for-people-who-love-cooking-uk"]),
 "boxing-day-air-fryer-deals-uk": ("Boxing Day air fryer prices to beat", ["boxing-day-sales-2026-uk", "air-fryer-deals-uk", "ninja-crispi-deals-uk", "january-sales-2027-uk", "amazon-boxing-day-sale-2026"]),
 "boxing-day-coffee-machine-deals-uk": ("Boxing Day coffee machine prices to beat", ["boxing-day-sales-2026-uk", "bean-to-cup-coffee-machine-deals-uk", "nespresso-deals-uk", "january-sales-2027-uk"]),
 "boxing-day-headphones-deals-uk": ("Boxing Day headphones prices to beat", ["boxing-day-sales-2026-uk", "noise-cancelling-headphones-deals-uk", "sony-headphones-deals-uk", "bose-deals-uk", "amazon-boxing-day-sale-2026"])}
by, n = {}, 0
for s, (t, src) in L.items():
    assert os.path.exists(f"content/posts/guide-{s}.json")
    for x in src: by.setdefault(x, []).append((t, s))
for x, ls in by.items():
    f = f"content/posts/guide-{x}.json"; p = json.load(open(f)); ls = [l for l in ls if f"/guides/{l[1]}/" not in p["body"]]
    if not ls: continue
    add = ", ".join(f"[{t}](/guides/{s}/)" for t, s in ls); b = p["body"].rstrip()
    m = re.search(r"(?:^|\n)(?:New|See also): [^\n]*$", b)
    p["body"] = (b.rstrip(".") + ", " + add + ".") if m else b + "\n\nSee also: " + add + "."
    n += len(ls); json.dump(p, open(f, "w"), indent=2, ensure_ascii=False)
print(n, "links")
NEW = """NeeDoh Nice Cube|NeeDoh Gummy Bear|NeeDoh Dream Drop|NeeDoh Groovy Glob|NeeDoh Schylling stress ball|NeeDoh Mac n Squeeze|NeeDoh advent calendar|Jellycat Bashful Bunny medium|Jellycat Amuseables Toast|Jellycat Amuseables Croissant|Jellycat Highland Cow|Lush Snow Fairy shower gel|Yankee Candle large jar|Yankee Candle gift set|WoodWick candle
Grand Theft Auto VI Xbox Series X|GTA 6 DualSense controller|PlayStation Plus 12 month membership|PS5 external SSD 2TB|WD Black SN850X 2TB heatsink|Samsung 990 Pro 2TB heatsink|Xbox Game Pass Ultimate 3 month|Xbox Storage Expansion Card 1TB|PlayStation Pulse Elite headset|PlayStation Pulse Explore earbuds
Shark CryoGlow Plus|Omnilux Contour Face|Therabody TheraFace Mask|Silk'n LED face mask|NuFACE Trinity|Foreo UFO 3|Ulike Air 10 IPL|Ulike X IPL|Braun Skin i-expert IPL|Philips Lumea Advanced IPL|Braun Silk-epil 9|Philips Lady Shaver Series 8000
Lumie Vitamin L SAD light|Lumie Brazil SAD lamp|Beurer TL 41 daylight lamp|Beurer TL 50 SAD lamp|Beurer TL 100 SAD lamp|Lumie Task lamp|Lumie Dash SAD light
Levoit Core 300S|Levoit Vital 100S|Levoit Core 600S|Blueair Blue Pure 411i Max|Blueair Blue Max 3250i|Philips Air Purifier 800 Series|Winix Zero air purifier|Shark NeverChange air purifier|Dyson Purifier Hot+Cool HP1|Levoit Core 300 replacement filter|Philips 600 series replacement filter FY0611
Nebula Capsule Air projector|Nebula Mars 3 Air|XGIMI MoGo 3 Pro|XGIMI Elfin Flip|XGIMI Halo+|Samsung The Freestyle projector|BenQ GV31|LG CineBeam Q|Epson EF-22 projector|projector screen 100 inch with stand
TCL 43 inch QLED TV|TCL 50 inch QLED TV|Samsung 50 inch Crystal UHD TV|Samsung 50 inch QLED TV|Sony Bravia 3 43 inch|Sony Bravia 3 50 inch|Philips 43 inch Ambilight TV|Philips 50 inch Ambilight TV|Toshiba 43 inch Fire TV|Samsung The Frame 43 inch|Samsung The Frame 50 inch|LG OLED evo C6 48 inch TV|LG OLED evo C6 42 inch TV|LG OLED B6 65 inch TV|Samsung S90H OLED 55|Samsung S95H OLED 55|Philips OLED820 55|Panasonic Z80 OLED 55|Hisense 50 inch 4K TV
Garmin Venu 4 45mm|Garmin Venu 3S|Garmin Forerunner 570|Garmin Instinct E|Garmin Vivosmart 5|Garmin Index Sleep Monitor|COROS Pace Pro|COROS Apex 4|COROS heart rate monitor|Suunto Run|Suunto Race S|Polar Pacer|Polar H10 heart rate sensor|Huawei Band 10|Xiaomi Smart Band 10|Samsung Galaxy Fit3|Amazfit Active 2|Amazfit Cheetah Pro
Mac mini M5 Pro|Apple Magic Keyboard USB-C|Apple Magic Trackpad USB-C|Apple Studio Display|Satechi Mac mini hub|Samsung T7 Shield 2TB|Crucial X9 Pro 2TB|SanDisk Extreme Portable SSD 1TB|Beelink mini PC
DJI Neo drone|DJI Neo 2|DJI Flip|DJI Mini 3|DJI Mini 5 Pro|DJI Osmo Action 5 Pro|DJI Osmo Mobile 7P|Insta360 X5|Insta360 Go Ultra|GoPro Hero13 Black|DJI Mic Mini
nutribullet Ultra 1200|nutribullet Flip portable blender|nutribullet Smart Touch combo|Ninja Detect Power Blender Pro|Ninja Foodi Power Blender Ultimate System|Vitamix Ascent X2|Smeg blender|Russell Hobbs Desire jug blender|Kenwood hand blender|Bosch ErgoMixx hand blender|Ninja slow juicer|Philips juicer
Ninja Double Stack XL SL400UK|Philips 5000 series dual basket airfryer|Russell Hobbs SatisFry air fryer|Tower Vortx 11L air fryer oven|Sage Barista Express Impress|Sage Barista Touch Impress|Gaggia Classic Evo Pro|Nespresso Vertuo Lattissima|De'Longhi Eletta Ultra|Bose QuietComfort Headphones 2nd Gen|Sony WH-CH720N|Sony ULT Wear|Soundcore Space One|Soundcore Q30|Nothing Headphone (a)""".replace("\n", "|").split("|")
f = "data/track.json"; raw = open(f).read(); d = json.loads(raw); q = d["queries"]; have = {y.lower() for y in q}
add = [x for x in dict.fromkeys(NEW) if x.lower() not in have]; q += add
if "16 Dec evening" not in d["_note"]: d["_note"] += f" | 16 Dec evening: +{len(add)} (NeeDoh/Jellycat, GTA 6, LED masks and IPL, SAD lamps, air purifiers, projectors, 43/50-inch and OLED TVs, running watches, Mac mini, drones, blenders)."
json.dump(d, open(f, "w"), ensure_ascii=False, indent=1); print("+", len(add), "tracked,", len(q), "total")
