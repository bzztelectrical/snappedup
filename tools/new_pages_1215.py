# 15 Dec 2026 morning (generator copied from 1214b): 5 evergreen pages, winner cloning around top ChatGPT landers
# (ipad-deals-uk 56 visits/day, oral-b 16, dyson) + Google autocomplete ("ipad vs macbook", "dyson v15 vs v12/v8", "best electric toothbrush for kids", "airpods accessories").
# Card prices: data/amz-prices.json (13-15 Dec) plus today's /api/amz results (15 Dec) in API below. Text uses live {{p:ASIN}} tokens.
import json, re
D = json.load(open("data/amz-prices.json"))
BY = {}
for v in D.values():
    a = v.get("asin")
    if a and (a not in BY or v["at"] > BY[a]["at"]): BY[a] = v
def price(a):
    v = BY[a]; assert v["at"][:10] >= "2026-12-13", (a, v["at"]); assert not re.search(r"renewed|refurb|\(Re", v["title"], re.I), a
    return v["p"]
NOTE = "Amazon price refreshed every morning."
A = lambda a: f"https://www.amazon.co.uk/dp/{a}"
P = lambda a: "{{p:" + a + "}}"
NEW = []
def page(slug, title, seo, desc, short, picks, faqs, see, tags, extra=""):
    ds = [{"name": n, "retailer": "Amazon", "price": price(a), "url": A(a), "verdict": v, "verdictLevel": l, "note": f"{note} {NOTE}"} for (n, a, v, l, note) in picks]
    buy = [f"**{v}:** {n} ({P(a)})." for (n, a, v, l, note) in picks]
    body = "## Which to buy\n\n" + "\n".join(f"- {b}" for b in buy) + "\n\n" + "\n\n".join(f"### {q}\n\n{a}" for q, a in faqs) + (f"\n\n{extra}" if extra else "") + "\n\nSee also: " + ", ".join(f"[{t}](/guides/{s}/)" for t, s in see) + "."
    p = {"type": "guide", "date": "2026-12-15", "updated": "2026-12-15", "slug": slug, "tags": list(tags), "title": title, "seoTitle": seo, "description": desc,
         "intro": f"**Short answer (checked {{{{checked}}}}): {short}**\n\nAmazon prices on each card refresh every morning.", "body": body, "deals": ds}
    json.dump(p, open(f"content/posts/guide-{slug}.json", "w"), indent=2, ensure_ascii=False); NEW.append(slug)


API = {  # /api/amz results 15 Dec 2026 (one item per q; wrong/accessory matches rejected)
 "B0CJRWZPP5": (599.99, "Dyson V15 Detect Absolute Stick Vacuum"),
 "B0B1PCD8SN": (659, "Dyson V12 Detect Slim Absolute Vacuum"),
 "B0GR6CYS31": (264.98, "Dyson V10 Konical Cordless Vacuum"),
 "B0GNSQTYHY": (270.27, "Shark PowerDetect Speed Clean and Empty Cordless Pet Pro"),
 "B0H7J77DHD": (29.99, "Philips Sonicare for Kids Electric Toothbrush"),
 "B0C1416L2C": (22, "Oral-B Pro Kids Electric Toothbrush Frozen"),
 "B0FND987SC": (30.56, "Oral-B iO Kids Disney Stitch Electric Toothbrush"),
 "B07575QTJ7": (5, "Colgate Minions Kids Battery-Powered Toothbrush"),
 "B0HHHD1NYX": (26.95, "Gcioii Foam Ear Tips for AirPods Pro 3"),
 "B0BR5LWWKY": (3.99, "La Brodee AirPod Cleaning Kit"),
 "B0FVY1Z7Q4": (13.95, "Gcioii Ear Hooks for AirPods Pro 3"),
 "B0F8NSVFSN": (49.99, "Belkin BoostCharge 3 in 1 Qi2 Magnetic Wireless Charger"),
 "B0FKH17NW8": (12.21, "20W USB-C Charger 2 Pack MFi"),
 "B07H3HGVDW": (30.54, "Logitech Crayon Digital Pencil"),
 "B0D3J7CKFR": (99, "Apple Pencil Pro"),
 "B0F5Z552CM": (1049.99, "Apple MacBook Air M4 13 24GB"),
}
for a, (p, t) in API.items():
    if a not in BY or BY[a]["at"] < "2026-12-15": BY[a] = {"p": p, "at": "2026-12-15T08:40", "title": t, "asin": a}

TECH = ("tech",); HOME = ("home",); BEAUTY = ("beauty",)

# 1 Dyson V15 vs V12 vs V8
s = [("Dyson V15 Detect Absolute", "B0CJRWZPP5", "Best Dyson for most homes", "great", "Laser dust detection, particle counter, 60 min."),
     ("Dyson V12 Detect Slim Absolute", "B0B1PCD8SN", "Lightest Detect", "good", "Laser, lighter; smaller bin."),
     ("Dyson V10 Konical", "B0GR6CYS31", "Mid-price Dyson", "good", "Anti-tangle cone head."),
     ("Dyson V8 Origin", "B0C144B7XQ", "Cheapest Dyson", "great", "Up to 40 min, no laser."),
     ("Shark PowerDetect Pet Pro (auto-empty)", "B0GNSQTYHY", "Non-Dyson alternative", "great", "Auto-empty base, anti-hair-wrap.")]
page("dyson-v15-vs-v12-vs-v8-uk", "Dyson V15 vs V12 vs V8: which Dyson cordless to buy (UK 2026)",
 "Dyson V15 vs V12 vs V8 UK 2026: Which Cordless Is Worth It? ({{p:B0CJRWZPP5}} vs {{p:B0C144B7XQ}}, Checked {{checked}})",
 "Dyson V15 Detect vs V12 Detect Slim vs V8 compared: suction, laser, bin size, battery and today's Amazon UK prices, plus the Shark alternative.",
 f"today the Dyson V15 Detect Absolute is {P('B0CJRWZPP5')}, the V12 Detect Slim {P('B0B1PCD8SN')} and the V8 Origin {P('B0C144B7XQ')}. Buy the V15 for a family home with carpets and pets; the V8 for a flat or as a second vacuum; the V12 only if weight matters most (today it isn't cheaper than the V15). Shark's PowerDetect ({P('B0GNSQTYHY')}) is the best non-Dyson alternative.",
 s, [("What's the difference between the Dyson V15 and V12?", "Both have the green laser and dust sensor. The V15 is more powerful with a bigger bin and a longer run time; the V12 is lighter and smaller, better for flats and stairs."),
     ("Is the Dyson V8 still worth buying?", "Yes as a budget Dyson: strong suction and up to 40 minutes, but no laser, no screen and a small bin."),
     ("Dyson V15 vs Shark PowerDetect: which is better?", "The Dyson has the better suction and dust sensing; the Shark is cheaper, has an auto-empty dock and handles pet hair well."),
     ("When are Dyson vacuums cheapest?", "Black Friday and Boxing Day. Our price pages track each model daily, so check the lowest-seen price before you buy.")],
 [("Dyson V15 deals", "dyson-v15-deals-uk"), ("Shark vs Dyson cordless", "shark-vs-dyson-cordless"), ("Dyson deals", "dyson-black-friday-deals-2026")], HOME)

# 2 Best electric toothbrush for kids
s = [("Oral-B Pro Kids (Frozen)", "B0C1416L2C", "Best for ages 3+", "great", "Extra-soft head, 2-min timer, stickers."),
     ("Oral-B Pro Kids (Spider-Man)", "B0C142MV9W", "Best for ages 3+", "great", "Same brush, Spider-Man stickers."),
     ("Philips Sonicare for Kids", "B0H7J77DHD", "Best sonic brush", "great", "Bluetooth app, KidPacer timer."),
     ("Oral-B iO Kids (Stitch)", "B0FND987SC", "Ages 6+", "good", "iO magnetic drive, gentle mode."),
     ("Colgate Minions battery toothbrush", "B07575QTJ7", "Cheapest", "good", "Battery-powered, extra soft.")]
page("best-electric-toothbrush-for-kids-uk", "Best electric toothbrush for kids UK 2026",
 "Best Electric Toothbrush for Kids UK 2026: From {{p:B07575QTJ7}} (Prices Checked {{checked}})",
 "The best kids' electric toothbrushes on Amazon UK: Oral-B Pro Kids, Philips Sonicare for Kids, Oral-B iO Kids and a cheap Colgate battery brush, with today's prices.",
 f"for most children aged 3+, the Oral-B Pro Kids is the pick at {P('B0C1416L2C')}: an extra-soft head and a 2-minute timer. The Philips Sonicare for Kids ({P('B0H7J77DHD')}) adds an app that makes brushing a game. For ages 6+, the Oral-B iO Kids is {P('B0FND987SC')}.",
 s, [("What age can children use an electric toothbrush?", "From age 3, with an extra-soft children's head; supervise brushing until about age 7."),
     ("Oral-B or Sonicare for kids?", "Oral-B's round oscillating head is easier for small mouths; Sonicare's app is better at keeping reluctant brushers going for 2 minutes."),
     ("Is a battery toothbrush good enough?", "It's better than a manual brush for many kids and costs very little, but rechargeables clean better and have proper timers.")],
 [("electric toothbrush deals", "electric-toothbrush-deals-uk"), ("Oral-B vs Philips Sonicare", "oral-b-vs-philips-sonicare-uk"), ("Oral-B deals", "oral-b-black-friday-deals-2026")], BEAUTY)

# 3 AirPods accessories
s = [("ESR MagSafe case for AirPods Pro 3", "B0FGXSSB1Y", "Best case", "great", "MagSafe compatible."),
     ("Spigen Rugged Armor case for AirPods Pro 3", "B0FCV8KYYK", "Tough case", "good", "Matte TPU."),
     ("AirPods cleaning kit pen", "B0BR5LWWKY", "Cleaning", "great", "Brush, flocking sponge and pen tip."),
     ("Ear hooks for AirPods Pro 3 (3 pairs)", "B0FVY1Z7Q4", "Running and gym", "good", "Stops them falling out."),
     ("Foam ear tips for AirPods Pro 3", "B0HHHD1NYX", "Better fit", "good", "Memory foam for a tighter seal."),
     ("Belkin BoostCharge 3-in-1 Qi2 charger", "B0F8NSVFSN", "Charge everything", "good", "iPhone, Watch and AirPods.")]
page("airpods-accessories-uk", "Best AirPods accessories UK 2026: cases, ear tips, hooks and chargers",
 "Best AirPods Accessories UK 2026: Cases, Ear Tips & Cleaning Kits From {{p:B0BR5LWWKY}} (Checked {{checked}})",
 "AirPods Pro 3 and AirPods 5 accessories on Amazon UK: MagSafe cases, cleaning kits, ear hooks for running, foam ear tips and a 3-in-1 charger. Prices checked every morning.",
 f"the two accessories worth buying for AirPods are a case ({P('B0FGXSSB1Y')} for a MagSafe one) and a cleaning kit ({P('B0BR5LWWKY')}). Runners should add ear hooks ({P('B0FVY1Z7Q4')}). AirPods Pro 3 themselves are {P('B0FQF32239')} today.",
 s, [("Do AirPods Pro 3 cases fit AirPods Pro 2?", "No: the Pro 3 case is a different shape. Buy the case for your exact model."),
     ("How do I clean AirPods safely?", "A dry soft brush for the mesh and a dry cotton bud for the case; never water or sharp objects in the speaker mesh."),
     ("Are foam ear tips better?", "They seal better and stay in more firmly, which can improve noise cancellation; they wear out faster than silicone.")],
 [("AirPods Pro deals", "airpods-pro-deals-uk"), ("AirPods 5 vs AirPods Pro 3", "airpods-5-vs-airpods-pro-3"), ("AirPods Pro 3 cases", "airpods-pro-3-case-uk"), ("Apple deals today", "apple-deals-uk")], TECH)

# 4 iPad vs MacBook Air
s = [("Apple iPad 11-inch (A16) 128GB", "B0DZ77X9FQ", "Cheapest", "good", "Notes, video, browsing."),
     ("Apple iPad Air 11-inch (M4) 128GB", "B0GQVR53CK", "iPad that can replace a laptop", "good", "M4 chip, Pencil Pro support."),
     ("Logitech Combo Touch for iPad Air 11-inch", "B0D429ZMGM", "Keyboard for the Air", "good", "Trackpad keyboard case."),
     ("Apple MacBook Air 13-inch (M4) 16GB", "B0F5ZMPCV4", "Best for essays and work", "great", "macOS, full keyboard, all-day battery.")]
page("ipad-vs-macbook-air-uk", "iPad vs MacBook Air: which should you buy? (UK 2026)",
 "iPad vs MacBook Air UK 2026: Which Is Better for Students? ({{p:B0DZ77X9FQ}} vs {{p:B0F5ZMPCV4}}, Checked {{checked}})",
 "iPad vs iPad Air vs MacBook Air for students and home: typing, apps, battery and the real cost with a keyboard, with today's Amazon UK prices.",
 f"for essays, coursework and anything with lots of typing or files, buy the MacBook Air M4 ({P('B0F5ZMPCV4')}). For handwritten notes, reading and video, the iPad A16 ({P('B0DZ77X9FQ')}) is far cheaper. An iPad Air M4 ({P('B0GQVR53CK')}) plus a keyboard case ({P('B0D429ZMGM')}) costs close to a MacBook Air, so most people should pick one or the other, not try to turn an iPad into a laptop.",
 s, [("Can an iPad replace a laptop for university?", "For note-taking and reading, yes. For long essays, spreadsheets, coding or specific software, a MacBook is easier: macOS runs full desktop apps."),
     ("Is the iPad or MacBook better value?", "The basic iPad is cheapest. Once you add a keyboard case and Pencil to an iPad Air, the MacBook Air is usually better value."),
     ("Which has better battery life?", "Both last a full day; the MacBook Air is rated a little longer for video playback.")],
 [("iPad deals", "ipad-deals-uk"), ("iPad vs iPad Air", "ipad-vs-ipad-air-uk"), ("laptop deals", "laptop-deals-uk"), ("iPad accessories", "ipad-accessories-uk")], TECH)

# 5 Apple Pencil vs Logitech Crayon vs cheap stylus
s = [("Apple Pencil Pro", "B0D3J7CKFR", "Best for drawing", "great", "Pressure, tilt, squeeze, haptics. iPad Air M2+/Pro M4+/mini A17 Pro."),
     ("Apple Pencil (USB-C)", "B0CL7DZXB2", "Apple's cheapest", "great", "Tilt, no pressure. Works with iPad A16."),
     ("Logitech Crayon", "B07H3HGVDW", "For kids and school", "good", "Chunky, tough; tilt, no pressure."),
     ("Generic USB-C stylus for iPad", "B0DRF83KYR", "Budget notes", "good", "Palm rejection and tilt.")]
page("apple-pencil-vs-logitech-crayon-uk", "Apple Pencil vs Logitech Crayon vs cheap stylus (UK 2026)",
 "Apple Pencil vs Logitech Crayon vs Cheap Stylus UK 2026: {{p:B0D3J7CKFR}} vs {{p:B07H3HGVDW}} vs {{p:B0DRF83KYR}}",
 "Apple Pencil Pro, Apple Pencil USB-C, Logitech Crayon and a cheap stylus compared: pressure, compatibility and today's Amazon UK prices.",
 f"for drawing, only the Apple Pencil Pro ({P('B0D3J7CKFR')}) has pressure sensitivity, and it only works with newer iPads. For notes on an iPad A16, the Apple Pencil USB-C ({P('B0CL7DZXB2')}) or the Logitech Crayon ({P('B07H3HGVDW')}) both work; a generic stylus is {P('B0DRF83KYR')} and fine for handwriting.",
 s, [("Does the Logitech Crayon have pressure sensitivity?", "No: it supports tilt, but not pressure. For notes and school work that doesn't matter."),
     ("Which Apple Pencil works with my iPad?", "iPad A16 and 10th gen: Apple Pencil USB-C (or 1st gen with an adapter). iPad Air M2 or newer, iPad Pro M4 or newer and iPad mini A17 Pro: Apple Pencil Pro."),
     ("Is a cheap stylus worth it?", "For handwriting and tapping, yes. Artists will miss pressure sensitivity.")],
 [("Apple Pencil deals", "apple-pencil-deals-uk"), ("iPad accessories", "ipad-accessories-uk"), ("iPad deals", "ipad-deals-uk")], TECH)

print(len(NEW), "pages:", " ".join(NEW))
json.dump(NEW, open("/tmp/claude-0/new_1215.json", "w"))
