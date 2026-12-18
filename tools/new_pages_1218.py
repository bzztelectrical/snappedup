# 18 Dec 2026 morning review, Track 1 (ChatGPT volume): scale the winning single-product "<model> deals UK" format.
# airpods-4-deals-uk (built 17 Dec) was already the #4 landing path within 24h. 18 more model pages here.
# Prices: data/amz-prices.json dated 17 Dec + today's /api/amz (API below). Only Amazon, only fresh prices.
# Rejected today: Galaxy Tab S11 (Renewed), Tab S10 FE (import), iPhone 17/17 Pro ("SIM Global"/Renewed), Pixel 10/10 Pro (implausible vs RRP),
# Meta Quest 3 512GB £940 (reseller), Fire TV Stick 4K Max listing at £99.99 (old listing; newest gen used), Xbox query returned a stand.
import json, re
D = json.load(open("data/amz-prices.json"))
BY = {}
for v in D.values():
    a = v.get("asin")
    if a and (a not in BY or v["at"] > BY[a]["at"]): BY[a] = v
API = {  # /api/amz 18 Dec 2026 ~09:00
 "B0GPFR53XH": (879.99, "Samsung Galaxy S26 Ultra 256GB"), "B0GPDVSDB5": (799.99, "Samsung Galaxy S26+ 256GB"),
 "B0HB9ZY2CR": (545, "Samsung Galaxy S26 FE 128GB"), "B0G58R6868": (219, "Samsung Galaxy Buds4 Pro"),
 "B0F2TT8Q7M": (298, "Sony WH-1000XM6"), "B09Y2MYL5C": (199, "Sony WH-1000XM5"), "B0C4TLFZSZ": (151.99, "Sony WF-1000XM5"),
 "B0FC1ZVDRM": (439.99, "Kindle Scribe Colorsoft 64GB"), "B09B2R18PG": (64.99, "Echo Show 5"), "B0C2GGRBZR": (44.99, "Echo Spot"),
 "B0F8QWPVNK": (592.58, "Garmin Forerunner 970"), "B0BS1T9J4Y": (249.99, "Garmin Forerunner 265"),
 "B0GP7FG82H": (249.98, "Ring Battery Video Doorbell Pro + Chime"), "B09BZVGR73": (119.99, "Fire TV Cube"),
 "B0D2HKCMBP": (126, "Shokz OpenRun Pro 2"), "B0C95J98LV": (125, "Beats Studio Pro"), "B0DT4W6GGL": (135, "Beats Powerbeats Pro 2"),
}
for a, (p, t) in API.items():
    BY[a] = {"p": p, "at": "2026-12-18T09:00", "title": t, "asin": a}
def price(a):
    v = BY[a]; assert v["at"][:10] >= "2026-12-17", (a, v["at"]); assert not re.search(r"renewed|refurb|\(Re", v["title"], re.I), a
    return v["p"]
NOTE = "Amazon price refreshed every morning."
A = lambda a: f"https://www.amazon.co.uk/dp/{a}"
P = lambda a: "{{p:" + a + "}}"
NEW = []
def page(slug, title, seo, desc, short, picks, faqs, see, tags):
    ds = [{"name": n, "retailer": "Amazon", "price": price(a), "url": A(a), "verdict": v, "verdictLevel": l, "note": f"{note} {NOTE}"} for (n, a, v, l, note) in picks]
    buy = [f"**{v}:** {n} ({P(a)})." for (n, a, v, l, note) in picks]
    body = "## Which to buy\n\n" + "\n".join(f"- {b}" for b in buy) + "\n\n" + "\n\n".join(f"### {q}\n\n{a}" for q, a in faqs) + "\n\nSee also: " + ", ".join(f"[{t}](/guides/{s}/)" for t, s in see) + "."
    p = {"type": "guide", "date": "2026-12-18", "updated": "2026-12-18", "slug": slug, "tags": list(tags), "title": title, "seoTitle": seo, "description": desc,
         "intro": f"**Short answer (checked {{{{checked}}}}): {short}**\n\nAmazon prices on each card refresh every morning.", "body": body, "deals": ds}
    json.dump(p, open(f"content/posts/guide-{slug}.json", "w"), indent=2, ensure_ascii=False); NEW.append(slug)
def deals(slug, model, lead, picks, short, faqs, rel):
    page(slug, f"{model} deals UK: today's cheapest prices",
         f"{model} Deals UK: Cheapest Price Today {{{{p:{lead}}}}} (Checked {{{{checked}}}})",
         f"{model} deals in the UK: today's Amazon price, the cheaper alternatives, and whether to buy now or wait. Checked every morning.",
         short, picks, faqs, rel, ("tech",))
SALES = "Amazon usually cuts it in the Boxing Day, Prime Day and Black Friday sales; the price at the top of this page is re-checked every morning so you can see if today is a good day."

deals("galaxy-s26-ultra-deals-uk", "Samsung Galaxy S26 Ultra", "B0GPFR53XH",
 [("Galaxy S26 Ultra 256GB (UK version)", "B0GPFR53XH", "Cheapest S26 Ultra", "good", "S Pen, 200MP camera, UK model."),
  ("Galaxy S26+ 256GB (UK version)", "B0GPDVSDB5", "Big screen for less", "good", "No S Pen, smaller zoom."),
  ("Galaxy S26", "B0G53V7XKF", "Best value", "great", "Same chip, compact size.")],
 f"the Galaxy S26 Ultra 256GB (UK version) is {P('B0GPFR53XH')} on Amazon UK today. If you don't need the S Pen or the long zoom, the S26+ is {P('B0GPDVSDB5')} and the standard S26 {P('B0G53V7XKF')}. Check the listing says UK version: imports can miss UK warranty and some network features.",
 [("What's the cheapest Galaxy S26 Ultra in the UK?", "The 256GB UK model; today's Amazon price is at the top of this page."),
  ("Is the S26 Ultra worth it over the S26+?", "Only if you'll use the S Pen or the 5x zoom camera; otherwise the S26+ gives you the big screen and the same chip for less."),
  ("Will the Galaxy S26 Ultra get cheaper?", SALES)],
 [("Galaxy S26 deals", "galaxy-s26-deals-uk"), ("Galaxy Buds deals", "samsung-galaxy-buds-deals-uk"), ("Galaxy Watch deals", "samsung-galaxy-watch-deals-uk")])

deals("galaxy-s26-deals-uk", "Samsung Galaxy S26", "B0G53V7XKF",
 [("Galaxy S26", "B0G53V7XKF", "Best all-rounder", "great", "Compact flagship."),
  ("Galaxy S26 FE 128GB", "B0HB9ZY2CR", "Cheaper S26", "good", "Fan Edition, Exynos 2500."),
  ("Galaxy S26+ 256GB (UK version)", "B0GPDVSDB5", "Bigger screen", "good", "6.7-inch, bigger battery."),
  ("Galaxy S25 FE 256GB", "B0G1425KST", "Budget pick", "good", "Last year's FE, lots of storage.")],
 f"the Samsung Galaxy S26 is {P('B0G53V7XKF')} on Amazon UK today. The S26 FE is {P('B0HB9ZY2CR')}, the bigger S26+ {P('B0GPDVSDB5')}, and last year's S25 FE 256GB {P('B0G1425KST')} is the budget pick.",
 [("What's the cheapest Galaxy S26 in the UK?", "Today the S26 FE is the cheapest S26-series phone; prices are at the top of this page and re-checked every morning."),
  ("Galaxy S26 or S26 FE?", "The S26 is smaller, lighter and faster; the FE has a bigger screen and costs less. Both get years of Android updates."),
  ("When is the Galaxy S26 cheapest?", SALES)],
 [("Galaxy S26 Ultra deals", "galaxy-s26-ultra-deals-uk"), ("Galaxy Buds deals", "samsung-galaxy-buds-deals-uk"), ("Galaxy Tab deals", "samsung-galaxy-tab-deals-uk")])

deals("galaxy-buds-4-pro-deals-uk", "Samsung Galaxy Buds4 Pro", "B0G58R6868",
 [("Galaxy Buds4 Pro", "B0G58R6868", "Newest Buds", "good", "Best noise cancelling Samsung makes."),
  ("Galaxy Buds3 Pro", "B0D4F6PW2P", "Save money", "great", "Last year's Pro, much cheaper.")],
 f"the Galaxy Buds4 Pro are {P('B0G58R6868')} on Amazon UK today. Last year's Buds3 Pro are {P('B0D4F6PW2P')} and still excellent with a Samsung phone.",
 [("Are the Buds4 Pro worth it over the Buds3 Pro?", "If you want the best call quality and noise cancelling, yes; otherwise the Buds3 Pro are the value buy."),
  ("Do Galaxy Buds work with iPhone?", "Yes over Bluetooth, but you lose Samsung-only features; on iPhone, AirPods are the easier choice."),
  ("Will the Buds4 Pro be cheaper soon?", SALES)],
 [("Galaxy Buds deals", "samsung-galaxy-buds-deals-uk"), ("Galaxy S26 deals", "galaxy-s26-deals-uk"), ("wireless earbuds deals", "wireless-earbuds-deals-uk")])

deals("sony-wh-1000xm6-deals-uk", "Sony WH-1000XM6", "B0F2TT8Q7M",
 [("Sony WH-1000XM6", "B0F2TT8Q7M", "Newest Sony", "good", "Folds again, best ANC Sony makes."),
  ("Sony WH-1000XM5", "B09Y2MYL5C", "Best value", "great", "Nearly as good for much less."),
  ("Sony WH-1000XM4", "B08C7KG5LP", "Cheapest", "good", "Older but still very good.")],
 f"the Sony WH-1000XM6 are {P('B0F2TT8Q7M')} on Amazon UK today. The XM5 are {P('B09Y2MYL5C')} and the older XM4 {P('B08C7KG5LP')}; for most people the XM5 are the value pick.",
 [("XM6 or XM5?", "The XM6 fold up, have stronger noise cancelling and better calls; the XM5 sound almost as good and cost much less. See our XM5 vs XM6 guide."),
  ("What's the lowest price for the WH-1000XM6?", SALES),
  ("Are the XM6 good for flights?", "Yes: they're among the best noise-cancelling headphones you can buy, with around 30 hours of battery.")],
 [("Sony WH-1000XM5 vs XM6", "sony-wh-1000xm5-vs-xm6-uk"), ("Sony WH-1000XM deals", "sony-wh-1000xm-deals-uk"), ("noise cancelling headphones", "noise-cancelling-headphones-deals-uk")])

deals("sony-wh-1000xm5-deals-uk", "Sony WH-1000XM5", "B09Y2MYL5C",
 [("Sony WH-1000XM5", "B09Y2MYL5C", "Best value", "great", "Top-tier ANC at a lower price."),
  ("Sony WH-1000XM6", "B0F2TT8Q7M", "Newest", "good", "Folds, better calls."),
  ("Sony WH-1000XM4", "B08C7KG5LP", "Cheapest", "good", "Folds, older.")],
 f"the Sony WH-1000XM5 are {P('B09Y2MYL5C')} on Amazon UK today. The newer XM6 are {P('B0F2TT8Q7M')}; the XM4 {P('B08C7KG5LP')}.",
 [("Are the XM5 still worth buying?", "Yes: at today's price they're one of the best-value noise-cancelling headphones in the UK."),
  ("Do the XM5 fold?", "No, they twist flat; the XM4 and XM6 fold."),
  ("When are the XM5 cheapest?", SALES)],
 [("Sony WH-1000XM5 vs XM6", "sony-wh-1000xm5-vs-xm6-uk"), ("Sony headphones deals", "sony-headphones-deals-uk"), ("noise cancelling headphones", "noise-cancelling-headphones-deals-uk")])

deals("sony-wf-1000xm5-deals-uk", "Sony WF-1000XM5", "B0C4TLFZSZ",
 [("Sony WF-1000XM5", "B0C4TLFZSZ", "Best Sony earbuds", "great", "Excellent sound and ANC."),
  ("Bose QuietComfort Ultra Earbuds (2nd Gen)", "B0FDKQYGS3", "Strongest ANC", "good", "Best noise cancelling in earbuds."),
  ("Sony WF-C510", "B0DBLN4C47", "Budget Sony", "good", "No ANC, tiny price.")],
 f"the Sony WF-1000XM5 are {P('B0C4TLFZSZ')} on Amazon UK today. Bose's QuietComfort Ultra Earbuds (2nd Gen) are {P('B0FDKQYGS3')}; on a budget, Sony's WF-C510 are {P('B0DBLN4C47')}.",
 [("WF-1000XM5 or AirPods Pro 3?", "With Android, the Sony; with an iPhone, AirPods Pro 3 are easier. See our comparison."),
  ("Is there a WF-1000XM6?", "Check the Sony headphones page; we'll add any newer model here when it's on Amazon UK."),
  ("When are they cheapest?", SALES)],
 [("AirPods Pro 3 vs Sony WF-1000XM5", "airpods-pro-3-vs-sony-wf-1000xm5-uk"), ("Sony headphones deals", "sony-headphones-deals-uk"), ("wireless earbuds deals", "wireless-earbuds-deals-uk")])

deals("kindle-scribe-colorsoft-deals-uk", "Kindle Scribe Colorsoft", "B0FC1ZVDRM",
 [("Kindle Scribe Colorsoft 64GB", "B0FC1ZVDRM", "Colour Scribe", "good", "11-inch colour E-ink, pen included."),
  ("Kindle Scribe 64GB", "B0FC254WQH", "Black and white", "good", "Same size, less money."),
  ("Kindle Scribe 32GB", "B0FC1XB22K", "Cheapest Scribe", "great", "Enough for most notes and books."),
  ("Kindle Scribe Premium Pen", "B0D2FBN1W8", "Upgrade pen", "good", "Eraser and shortcut button.")],
 f"the Kindle Scribe Colorsoft 64GB is {P('B0FC1ZVDRM')} on Amazon UK today. If you don't need colour, the Kindle Scribe 64GB is {P('B0FC254WQH')} and the 32GB {P('B0FC1XB22K')}.",
 [("Is the colour Scribe worth it?", "If you highlight in colour, annotate PDFs or read comics, yes; for plain notes and novels the black-and-white Scribe is better value."),
  ("Does it come with a pen?", "Yes, a pen is included; the Premium Pen is an optional upgrade."),
  ("When is the Kindle Scribe Colorsoft cheapest?", "Amazon devices see their biggest cuts on Prime Day and Black Friday; Boxing Day sometimes brings smaller cuts.")],
 [("Kindle Scribe deals", "kindle-scribe-deals-uk"), ("Kindle Scribe vs Scribe Colorsoft", "kindle-scribe-vs-scribe-colorsoft-uk"), ("Kindle Colorsoft deals", "kindle-colorsoft-deals-uk")])

deals("echo-spot-deals-uk", "Amazon Echo Spot", "B0C2GGRBZR",
 [("Echo Spot", "B0C2GGRBZR", "Best bedside Alexa", "great", "Smart alarm clock, small screen."),
  ("Echo Show 5", "B09B2R18PG", "Camera and video calls", "good", "5.5-inch screen."),
  ("Echo Dot Max", "B0DKLNNB4Y", "No screen, better sound", "good", "Bigger speaker.")],
 f"the Echo Spot is {P('B0C2GGRBZR')} on Amazon UK today. If you want video calls, the Echo Show 5 is {P('B09B2R18PG')}; for better music without a screen, the Echo Dot Max is {P('B0DKLNNB4Y')}.",
 [("Echo Spot or Echo Show 5?", "The Spot has no camera, which many people prefer in a bedroom; the Show 5 adds video calls and a bigger screen."),
  ("Is the Echo Spot a good alarm clock?", "Yes: it shows the time, weather and alarms, with sunrise-style alarms and decent sound for its size."),
  ("When is the Echo Spot cheapest?", "Amazon cuts Echo devices hardest on Prime Day and Black Friday.")],
 [("Echo Show 5 deals", "echo-show-5-deals-uk"), ("Echo Show deals", "echo-show-deals-uk"), ("Echo Dot deals", "echo-dot-deals-uk")])

deals("echo-show-5-deals-uk", "Amazon Echo Show 5", "B09B2R18PG",
 [("Echo Show 5 (Charcoal)", "B09B2R18PG", "Small smart display", "good", "Video calls, alarm clock."),
  ("Echo Show 5 (White)", "B09B2SS2G1", "White", "good", "Same device."),
  ("Echo Spot", "B0C2GGRBZR", "No camera", "great", "Cheaper bedside option."),
  ("Echo Show 8", "B0DTQFN969", "Bigger screen", "good", "8.7-inch, spatial audio.")],
 f"the Echo Show 5 is {P('B09B2R18PG')} on Amazon UK today. The camera-free Echo Spot is {P('B0C2GGRBZR')}, and the bigger Echo Show 8 {P('B0DTQFN969')}.",
 [("Echo Show 5 or Echo Show 8?", "The Show 5 suits a bedside table; the Show 8 is better for kitchens, recipes and video calls."),
  ("Does the Echo Show 5 have a camera?", "Yes, with a physical shutter; the Echo Spot has none."),
  ("When is the Echo Show 5 cheapest?", "Amazon cuts Echo devices hardest on Prime Day and Black Friday.")],
 [("Which Echo Show to buy", "which-echo-show-to-buy-uk"), ("Echo Show deals", "echo-show-deals-uk"), ("Echo Spot deals", "echo-spot-deals-uk")])

deals("garmin-forerunner-970-deals-uk", "Garmin Forerunner 970", "B0F8QWPVNK",
 [("Garmin Forerunner 970", "B0F8QWPVNK", "Flagship runner", "good", "Maps, torch, triathlon."),
  ("Garmin Forerunner 265", "B0BS1T9J4Y", "Best value", "great", "Training readiness, AMOLED."),
  ("Garmin Forerunner 165", "B0CT3SGHXL", "Budget", "good", "Most of the essentials.")],
 f"the Garmin Forerunner 970 is {P('B0F8QWPVNK')} on Amazon UK today. Most runners will be just as happy with the Forerunner 265 at {P('B0BS1T9J4Y')} or the 165 at {P('B0CT3SGHXL')}.",
 [("Is the Forerunner 970 worth it?", "For marathon and triathlon training with maps and long battery, yes; for 5k to half-marathon, the 265 does what you need."),
  ("Forerunner 970 or 965?", "The 970 adds a brighter screen, a torch and better sensors; buy the 965 only if it's much cheaper."),
  ("When are Garmin watches cheapest?", SALES)],
 [("Garmin Forerunner deals", "garmin-forerunner-deals-uk"), ("Forerunner 70 vs 165 vs 265", "garmin-forerunner-70-vs-165-vs-265-uk"), ("Forerunner 265 deals", "garmin-forerunner-265-deals-uk")])

deals("garmin-forerunner-265-deals-uk", "Garmin Forerunner 265", "B0BS1T9J4Y",
 [("Garmin Forerunner 265 (46mm)", "B0BS1T9J4Y", "Best value runner", "great", "AMOLED, training readiness."),
  ("Garmin Forerunner 265S (42mm)", "B0C2QG2D3Y", "Smaller wrists", "good", "Same features."),
  ("Garmin Forerunner 165", "B0CT3SGHXL", "Cheaper", "good", "Fewer training metrics."),
  ("Garmin Forerunner 970", "B0F8QWPVNK", "Flagship", "good", "Maps and torch.")],
 f"the Garmin Forerunner 265 is {P('B0BS1T9J4Y')} on Amazon UK today; the smaller 265S is {P('B0C2QG2D3Y')}. The cheaper 165 is {P('B0CT3SGHXL')}.",
 [("265 or 165?", "The 265 adds training readiness, HRV status and multi-band GPS; worth it if you follow a plan."),
  ("265 or 265S?", "Same watch; the 265S is 42mm for smaller wrists."),
  ("When is the 265 cheapest?", SALES)],
 [("Forerunner 70 vs 165 vs 265", "garmin-forerunner-70-vs-165-vs-265-uk"), ("Garmin Forerunner deals", "garmin-forerunner-deals-uk"), ("Forerunner 970 deals", "garmin-forerunner-970-deals-uk")])

deals("garmin-forerunner-165-deals-uk", "Garmin Forerunner 165", "B0CT3SGHXL",
 [("Garmin Forerunner 165", "B0CT3SGHXL", "Best first running watch", "great", "AMOLED, GPS, workouts."),
  ("Garmin Forerunner 165 Music", "B0CWB662HK", "With music", "good", "Store playlists."),
  ("Garmin Forerunner 70", "B0H1FBRQD9", "Newest budget", "good", "Simple and light."),
  ("Garmin Forerunner 265", "B0BS1T9J4Y", "Step up", "good", "More training data.")],
 f"the Garmin Forerunner 165 is {P('B0CT3SGHXL')} on Amazon UK today; the Music version is {P('B0CWB662HK')}. The newer Forerunner 70 is {P('B0H1FBRQD9')} and the 265 {P('B0BS1T9J4Y')}.",
 [("Is the Forerunner 165 good for beginners?", "Yes: it's the easiest way into Garmin's coaching, with a bright AMOLED screen."),
  ("Do I need the Music version?", "Only if you want to run without your phone and still listen to music."),
  ("When is the 165 cheapest?", SALES)],
 [("Forerunner 70 vs 165 vs 265", "garmin-forerunner-70-vs-165-vs-265-uk"), ("Garmin Forerunner deals", "garmin-forerunner-deals-uk"), ("Forerunner 265 deals", "garmin-forerunner-265-deals-uk")])

deals("ring-battery-doorbell-deals-uk", "Ring Battery Video Doorbell", "B0FHJ91JY5",
 [("Ring Battery Video Doorbell 2K", "B0FHJ91JY5", "Cheapest Ring", "great", "DIY, no wiring."),
  ("Ring Battery Video Doorbell 2K Plus", "B0F6436L5P", "Head-to-toe view", "good", "See parcels on the step."),
  ("Ring Battery Video Doorbell 2K Plus + Chime", "B0GP8Y5H6J", "With chime", "good", "Hear it anywhere in the house."),
  ("Ring Battery Video Doorbell Pro + Chime", "B0GP7FG82H", "Best Ring battery doorbell", "good", "Retinal 4K, 3D motion.")],
 f"the Ring Battery Video Doorbell 2K is {P('B0FHJ91JY5')} on Amazon UK today. The 2K Plus is {P('B0F6436L5P')} ({P('B0GP8Y5H6J')} with a Chime) and the Pro + Chime bundle {P('B0GP7FG82H')}.",
 [("Do I need a Ring subscription?", "Without Ring Home you get live view and alerts; recordings and history need a paid plan."),
  ("2K or 2K Plus?", "The Plus shows head to toe, so you can see parcels on the doorstep; worth it if you get lots of deliveries."),
  ("When are Ring doorbells cheapest?", "Ring is an Amazon brand, so the biggest cuts come on Prime Day and Black Friday.")],
 [("Ring camera deals", "ring-camera-deals-uk"), ("Ring vs Blink", "ring-vs-blink-uk"), ("Echo Show 5 deals", "echo-show-5-deals-uk")])

deals("fire-tv-stick-4k-max-deals-uk", "Fire TV Stick 4K Max", "B0CW4BT33G",
 [("Fire TV Stick 4K Max (newest gen)", "B0CW4BT33G", "Fastest Fire Stick", "great", "Wi-Fi 6E, ambient mode."),
  ("Fire TV Stick 4K Plus", "B0F7ZFCZNL", "Cheaper 4K", "good", "Wi-Fi 6, Dolby Vision."),
  ("Fire TV Stick 4K Select", "B0CN41YQKQ", "Cheapest 4K", "good", "Basic 4K streaming."),
  ("Fire TV Cube", "B09BZVGR73", "Fastest overall", "good", "Hands-free Alexa, HDMI in.")],
 f"the Fire TV Stick 4K Max (newest gen) is {P('B0CW4BT33G')} on Amazon UK today. The 4K Plus is {P('B0F7ZFCZNL')}, the 4K Select {P('B0CN41YQKQ')}, and the Fire TV Cube {P('B09BZVGR73')}. Check the listing says newest gen: older 4K Max listings can cost more.",
 [("4K Max or 4K Plus?", "The Max is faster with Wi-Fi 6E and more storage; worth it for big TVs and gaming apps."),
  ("Fire TV Stick 4K Max or Cube?", "The Cube is quicker and has hands-free Alexa; the Max is the better value for most."),
  ("When is the Fire TV Stick cheapest?", "Amazon cuts Fire TV sticks hardest on Prime Day and Black Friday.")],
 [("Fire TV Stick deals", "fire-tv-stick-deals-uk"), ("Fire TV Stick HD vs 4K vs 4K Max", "fire-tv-stick-hd-vs-4k-vs-4k-max-uk"), ("Fire TV Cube deals", "fire-tv-cube-deals-uk")])

deals("fire-tv-cube-deals-uk", "Amazon Fire TV Cube", "B09BZVGR73",
 [("Fire TV Cube (newest gen)", "B09BZVGR73", "Fastest Fire TV", "good", "Hands-free Alexa, HDMI in."),
  ("Fire TV Stick 4K Max", "B0CW4BT33G", "Best value", "great", "Nearly as quick, much cheaper.")],
 f"the Fire TV Cube is {P('B09BZVGR73')} on Amazon UK today. For most TVs the Fire TV Stick 4K Max at {P('B0CW4BT33G')} is the better value.",
 [("Is the Fire TV Cube worth it?", "If you want hands-free Alexa, Ethernet or to control a soundbar or cable box, yes."),
  ("Does it need a remote?", "A voice remote is included; you can also just talk to it."),
  ("When is the Fire TV Cube cheapest?", "Prime Day and Black Friday bring the biggest cuts.")],
 [("Fire TV Stick 4K Max deals", "fire-tv-stick-4k-max-deals-uk"), ("Fire TV Stick deals", "fire-tv-stick-deals-uk"), ("Fire TV Stick vs Google TV Streamer", "fire-tv-stick-vs-google-tv-streamer-uk")])

deals("shokz-openrun-pro-2-deals-uk", "Shokz OpenRun Pro 2", "B0D2HKCMBP",
 [("Shokz OpenRun Pro 2", "B0D2HKCMBP", "Best running headphones", "great", "Bone conduction, ears open."),
  ("Shokz OpenFit Air 2", "B0GY4QNRSZ", "Earbud style", "good", "Open-ear, no headband.")],
 f"the Shokz OpenRun Pro 2 are {P('B0D2HKCMBP')} on Amazon UK today. If you prefer earbud-style, the OpenFit Air 2 are {P('B0GY4QNRSZ')}.",
 [("Are bone conduction headphones safe for running on roads?", "They leave your ears open so you can hear traffic, which is why runners and cyclists like them."),
  ("OpenRun Pro 2 or OpenFit Air 2?", "The OpenRun Pro 2 stay put better for running; the OpenFit Air 2 are comfier for all-day wear."),
  ("When are Shokz cheapest?", SALES)],
 [("Shokz deals", "shokz-deals-uk"), ("Garmin Forerunner deals", "garmin-forerunner-deals-uk"), ("wireless earbuds deals", "wireless-earbuds-deals-uk")])

deals("beats-studio-pro-deals-uk", "Beats Studio Pro", "B0C95J98LV",
 [("Beats Studio Pro", "B0C95J98LV", "Beats over-ears", "good", "ANC, 40h battery, USB-C audio."),
  ("Beats Powerbeats Pro 2", "B0DT4W6GGL", "For workouts", "good", "Ear hooks, heart-rate."),
  ("Beats Studio Buds+", "B0C384VMY2", "Cheapest Beats", "great", "ANC earbuds.")],
 f"the Beats Studio Pro are {P('B0C95J98LV')} on Amazon UK today, well under their launch price. Powerbeats Pro 2 are {P('B0DT4W6GGL')} and Studio Buds+ {P('B0C384VMY2')}.",
 [("Are the Beats Studio Pro worth it?", "At today's price, yes: good ANC and long battery, and they work well with both iPhone and Android."),
  ("Studio Pro or AirPods Max?", "AirPods Max sound and feel more premium but cost much more; the Studio Pro are the value pick."),
  ("When are Beats cheapest?", SALES)],
 [("Beats deals", "beats-deals-uk"), ("AirPods Max deals", "airpods-max-deals-uk"), ("Powerbeats Pro 2 deals", "powerbeats-pro-2-deals-uk")])

deals("powerbeats-pro-2-deals-uk", "Beats Powerbeats Pro 2", "B0DT4W6GGL",
 [("Beats Powerbeats Pro 2", "B0DT4W6GGL", "Best gym earbuds", "great", "Ear hooks, ANC, heart-rate."),
  ("Shokz OpenRun Pro 2", "B0D2HKCMBP", "Ears open", "good", "For road running."),
  ("Beats Studio Buds+", "B0C384VMY2", "Cheaper Beats", "good", "No ear hooks.")],
 f"the Powerbeats Pro 2 are {P('B0DT4W6GGL')} on Amazon UK today. For road running with your ears open, Shokz OpenRun Pro 2 are {P('B0D2HKCMBP')}.",
 [("Do Powerbeats Pro 2 work with Android?", "Yes; there's a Beats app for Android, though some features are iPhone-only."),
  ("Do they track heart rate?", "Yes, they have built-in heart-rate sensors that work with fitness apps."),
  ("When are they cheapest?", SALES)],
 [("Beats deals", "beats-deals-uk"), ("Beats Studio Pro deals", "beats-studio-pro-deals-uk"), ("Shokz OpenRun Pro 2 deals", "shokz-openrun-pro-2-deals-uk")])

print(len(NEW), NEW)
