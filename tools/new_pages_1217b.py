# 17 Dec 2026 afternoon (owner 13:35: "we need to increase ChatGPT volume, not just accept it… moving exponentially").
# Evidence (Cloudflare 7d): every top-10 ChatGPT lander is a single-product "<product> deals UK" page (ipad 208, apple-watch 134,
# airpods 79, pokemon 75, ps5 56); no -vs- page is in the top 15. So: scale the winning format model by model.
# 10 model-level deals pages. Prices: data/amz-prices.json dated 16-17 Dec + today's /api/amz (API below).
# Rejected today: Apple Watch Ultra 3 at £430 (implausible vs RRP), iPad mini A17 Pro (Renewed), iPad Air M3 at £1,048 (reseller).
import json, re
D = json.load(open("data/amz-prices.json"))
BY = {}
for v in D.values():
    a = v.get("asin")
    if a and (a not in BY or v["at"] > BY[a]["at"]): BY[a] = v
def price(a):
    v = BY[a]; assert v["at"][:10] >= "2026-12-16", (a, v["at"]); assert not re.search(r"renewed|refurb|\(Re", v["title"], re.I), a
    return v["p"]
NOTE = "Amazon price refreshed every morning."
A = lambda a: f"https://www.amazon.co.uk/dp/{a}"
P = lambda a: "{{p:" + a + "}}"
NEW = []
def page(slug, title, seo, desc, short, picks, faqs, see, tags, extra=""):
    ds = [{"name": n, "retailer": "Amazon", "price": price(a), "url": A(a), "verdict": v, "verdictLevel": l, "note": f"{note} {NOTE}"} for (n, a, v, l, note) in picks]
    buy = [f"**{v}:** {n} ({P(a)})." for (n, a, v, l, note) in picks]
    body = "## Which to buy\n\n" + "\n".join(f"- {b}" for b in buy) + "\n\n" + "\n\n".join(f"### {q}\n\n{a}" for q, a in faqs) + (f"\n\n{extra}" if extra else "") + "\n\nSee also: " + ", ".join(f"[{t}](/guides/{s}/)" for t, s in see) + "."
    p = {"type": "guide", "date": "2026-12-17", "updated": "2026-12-17", "slug": slug, "tags": list(tags), "title": title, "seoTitle": seo, "description": desc,
         "intro": f"**Short answer (checked {{{{checked}}}}): {short}**\n\nAmazon prices on each card refresh every morning.", "body": body, "deals": ds}
    json.dump(p, open(f"content/posts/guide-{slug}.json", "w"), indent=2, ensure_ascii=False); NEW.append(slug)


API = {  # /api/amz 17 Dec 2026 afternoon
 "B0HJ9VKGVW": (219, "Apple Watch SE 3 GPS 40mm"),
 "B0HJBN5H87": (249, "Apple Watch SE 3 GPS 44mm"),
 "B0FQFNPWC8": (269, "Apple Watch Series 11 GPS 42mm"),
 "B0FWDB3X3N": (1299, "Apple iPad Pro 11-inch (M5) 256GB"),
 "B0H3HGXFNM": (1469, "Apple MacBook Pro 14-inch M5 16GB 512GB"),
 "B0DSV17HR4": (650.99, "Apple Mac mini M4 16GB 256GB"),
 "B0CFPWLGF2": (134.99, "Amazon Kindle Paperwhite (2024) 16GB"),
 "B0GV5ZZN91": (289.99, "Amazon Kindle Colorsoft Signature Edition 32GB"),
 "B0FQF32239": (179, "Apple AirPods Pro 3"),
}
for a, (p, t) in API.items():
    if a not in BY or BY[a]["at"] < "2026-12-17T12": BY[a] = {"p": p, "at": "2026-12-17T13:50", "title": t, "asin": a}

TECH = ("tech",)
def deals(slug, model, lead, picks, short, faqs, rel):
    page(slug, f"{model} deals UK: today's cheapest prices",
         f"{model} Deals UK: Cheapest Price Today {{{{p:{lead}}}}} (Checked {{{{checked}}}})",
         f"{model} deals in the UK: today's Amazon prices for every model, the lowest price we've tracked, and whether to buy now or wait. Checked every morning.",
         short, picks, faqs, rel, TECH)

deals("ipad-air-deals-uk", "iPad Air (M4)", "B0GQVR53CK",
 [("iPad Air 11-inch (M4) 128GB", "B0GQVR53CK", "Cheapest iPad Air", "great", "The one most people should buy."),
  ("iPad Air 11-inch (M4) 256GB", "B0GQVJMTYD", "More storage", "good", "For offline video and big apps."),
  ("iPad Air 13-inch (M4) 128GB", "B0GQVH75X6", "Bigger screen", "good", "Best for drawing and split-screen.")],
 f"the cheapest iPad Air on Amazon UK today is the 11-inch M4 128GB at {P('B0GQVR53CK')}. The 256GB is {P('B0GQVJMTYD')} and the 13-inch {P('B0GQVH75X6')}. Buy from Amazon itself (sold and dispatched by Amazon) so the Apple warranty and returns are straightforward.",
 [("What's the cheapest iPad Air in the UK right now?", "The 11-inch M4 with 128GB; today's price is at the top of this page and is re-checked every morning."),
  ("Is the iPad Air worth it over the basic iPad?", "Yes if you'll use an Apple Pencil Pro, a keyboard or demanding apps; for video and browsing, the basic iPad is the better buy."),
  ("Will the iPad Air be cheaper in the sales?", "Apple's own price rarely drops; Amazon usually cuts the iPad Air in Black Friday, Boxing Day and Prime Day sales. Our price page shows the lowest price we've tracked.")],
 [("iPad deals", "ipad-deals-uk"), ("iPad vs iPad Air", "ipad-vs-ipad-air-uk"), ("iPad accessories", "ipad-accessories-uk"), ("iPad Pro deals", "ipad-pro-deals-uk")])

deals("ipad-pro-deals-uk", "iPad Pro (M5)", "B0FWDB3X3N",
 [("iPad Pro 11-inch (M5) 256GB", "B0FWDB3X3N", "Cheapest iPad Pro", "good", "Tandem OLED, M5."),
  ("iPad Pro 13-inch (M5) 256GB", "B0FWDS122F", "Big screen", "good", "For artists and video editors."),
  ("iPad Pro 11-inch (M5) 1TB", "B0FWD7HHW5", "Most storage", "good", "Pro video work.")],
 f"the cheapest iPad Pro on Amazon UK today is the 11-inch M5 256GB at {P('B0FWDB3X3N')}; the 13-inch 256GB is {P('B0FWDS122F')}. Unless you edit video or draw professionally, an iPad Air ({P('B0GQVR53CK')}) does almost everything for much less.",
 [("What's the cheapest iPad Pro in the UK?", "The 11-inch M5 256GB; today's price is at the top of this page."),
  ("iPad Pro or iPad Air?", "The Pro adds an OLED screen, faster chip and Face ID; for most people the Air is the better value."),
  ("Does the iPad Pro come with an Apple Pencil?", "No: the Apple Pencil Pro and Magic Keyboard are sold separately.")],
 [("iPad deals", "ipad-deals-uk"), ("iPad Air deals", "ipad-air-deals-uk"), ("Apple Pencil deals", "apple-pencil-deals-uk")])

deals("macbook-air-deals-uk", "MacBook Air", "B0F5ZMPCV4",
 [("MacBook Air 13-inch (M4) 16GB / 256GB", "B0F5ZMPCV4", "Cheapest MacBook Air", "great", "The best laptop for most people."),
  ("MacBook Air 13-inch (M4) 24GB", "B0F5ZD4NXH", "More memory", "good", "For heavier multitasking."),
  ("MacBook Air 15-inch (M4)", "B0F5Z5TCCB", "Big screen", "good", "15.3-inch display."),
  ("MacBook Air 13-inch (M5)", "B0GR19VZ4T", "Newest chip", "good", "M5."),
  ("MacBook Air 15-inch (M5)", "B0GR12PT91", "Newest, big screen", "good", "M5, 15-inch.")],
 f"the cheapest MacBook Air on Amazon UK today is the 13-inch M4 16GB at {P('B0F5ZMPCV4')}. The newer M5 13-inch is {P('B0GR19VZ4T')}; for most people the M4 is the better value. The 15-inch M4 is {P('B0F5Z5TCCB')}. On a tight budget, the MacBook Neo starts at {P('B0GR6DBM61')}.",
 [("What's the cheapest MacBook Air in the UK?", "Today it's the 13-inch M4 with 16GB memory; the price at the top of this page is re-checked every morning."),
  ("M4 or M5 MacBook Air?", "The M5 is faster, but the M4 is plenty for study, office work and photos; buy the M4 if it's noticeably cheaper."),
  ("MacBook Air or MacBook Neo?", "The Neo is cheaper and fine for browsing, documents and streaming; the Air is faster, has more memory and a better screen. See our MacBook Neo vs MacBook Air guide."),
  ("When is the MacBook Air cheapest?", "Amazon cuts MacBook Air prices in Black Friday, Boxing Day and Prime Day sales; our price pages track every model daily.")],
 [("MacBook Neo vs MacBook Air", "macbook-neo-vs-macbook-air-uk"), ("iPad vs MacBook Air", "ipad-vs-macbook-air-uk"), ("laptop deals", "laptop-deals-uk"), ("MacBook Pro deals", "macbook-pro-deals-uk")])

deals("macbook-neo-deals-uk", "MacBook Neo", "B0GR6DBM61",
 [("MacBook Neo 13-inch (A18 Pro)", "B0GR6DBM61", "Cheapest Mac laptop", "great", "Entry model."),
  ("MacBook Neo 13-inch (A18 Pro), higher spec", "B0GR6C9BXY", "More storage", "good", "Step-up model."),
  ("MacBook Air 13-inch (M4)", "B0F5ZMPCV4", "Step up", "good", "Faster, more memory.")],
 f"the MacBook Neo is {P('B0GR6DBM61')} on Amazon UK today, the cheapest Mac laptop Apple makes; the higher spec is {P('B0GR6C9BXY')}. If you can stretch, the MacBook Air M4 is {P('B0F5ZMPCV4')}.",
 [("What's the cheapest MacBook in the UK?", "The MacBook Neo; today's price is at the top of this page."),
  ("Is the MacBook Neo good for students?", "For notes, essays, browsing and streaming, yes. For video editing or heavy multitasking, the MacBook Air is the safer choice."),
  ("MacBook Neo or MacBook Air?", "See our MacBook Neo vs MacBook Air comparison: the Air is faster with a better screen; the Neo saves money.")],
 [("MacBook Neo vs MacBook Air", "macbook-neo-vs-macbook-air-uk"), ("MacBook Air deals", "macbook-air-deals-uk"), ("laptop deals", "laptop-deals-uk")])

deals("macbook-pro-deals-uk", "MacBook Pro", "B0H3HGXFNM",
 [("MacBook Pro 14-inch (M5) 16GB / 512GB", "B0H3HGXFNM", "Cheapest MacBook Pro", "good", "M5."),
  ("MacBook Pro 14-inch (M6) 1TB", "B0HPGNWFFF", "Newest chip", "good", "M6, 1TB."),
  ("MacBook Pro 14-inch (M5 Pro)", "B0GR1BSSVT", "Pro chip", "good", "For video and code.")],
 f"the cheapest MacBook Pro on Amazon UK today is the 14-inch M5 at {P('B0H3HGXFNM')}; the M6 1TB is {P('B0HPGNWFFF')}. Most people don't need a Pro: the MacBook Air M4 is {P('B0F5ZMPCV4')}.",
 [("What's the cheapest MacBook Pro in the UK?", "The 14-inch M5; today's price is at the top of this page."),
  ("MacBook Pro or MacBook Air?", "The Pro has a fan, a brighter screen and more ports, so it sustains heavy work like video export; the Air is silent and cheaper and enough for most people."),
  ("When is the MacBook Pro cheapest?", "In the big Amazon sales; our price pages track each model daily.")],
 [("MacBook Air deals", "macbook-air-deals-uk"), ("laptop deals", "laptop-deals-uk"), ("Mac mini deals", "mac-mini-deals-uk")])

deals("mac-mini-deals-uk", "Mac mini", "B0DSV17HR4",
 [("Mac mini (M4) 16GB / 256GB", "B0DSV17HR4", "Cheapest Mac", "great", "Tiny, fast, quiet."),
  ("Mac mini (M6)", "B0HGGLYV4H", "Newest chip", "good", "M6, 16GB.")],
 f"the Mac mini M4 is {P('B0DSV17HR4')} on Amazon UK today, the cheapest way into a Mac if you already have a screen, keyboard and mouse. The newer M6 model is {P('B0HGGLYV4H')}.",
 [("What's the cheapest Mac?", "The Mac mini M4; today's price is at the top of this page."),
  ("Mac mini M4 or M6?", "The M6 is faster; the M4 is plenty for office work, photos and light video. See our Mac mini M4 vs M6 guide."),
  ("What else do I need with a Mac mini?", "A monitor, keyboard and mouse: it doesn't come with any.")],
 [("Mac mini M4 vs M6", "mac-mini-m4-vs-m6-uk"), ("MacBook Air deals", "macbook-air-deals-uk"), ("gaming monitor deals", "gaming-monitor-deals-uk")])

deals("airpods-4-deals-uk", "AirPods 4", "B0DGHWD7CT",
 [("AirPods 4", "B0DGHWD7CT", "Cheapest AirPods", "great", "Open fit."),
  ("AirPods 4 with Active Noise Cancellation", "B0DGHYDYJL", "With ANC", "good", "Noise cancelling."),
  ("AirPods 5", "B0HJB781TY", "Newer", "great", "Check the price gap."),
  ("AirPods Pro 3", "B0FQF32239", "Best noise cancelling", "great", "In-ear tips.")],
 f"AirPods 4 are {P('B0DGHWD7CT')} on Amazon UK today and AirPods 4 with noise cancelling {P('B0DGHYDYJL')}. Check the AirPods 5 too ({P('B0HJB781TY')}): when they're close in price, buy the newer model.",
 [("What's the cheapest price for AirPods 4 in the UK?", "Today's Amazon price is at the top of this page; it's re-checked every morning."),
  ("AirPods 4 or AirPods 4 with ANC?", "Pay extra for ANC if you commute or travel; for the gym and home, the standard AirPods 4 are fine."),
  ("AirPods 4 or AirPods Pro 3?", "Pro 3 seal in the ear for much stronger noise cancelling and a more secure fit; AirPods 4 are lighter and cheaper.")],
 [("AirPods 4 vs AirPods 5", "airpods-4-vs-airpods-5-uk"), ("AirPods deals", "airpods-black-friday-deals-2026"), ("AirPods Pro deals", "airpods-pro-deals-uk"), ("AirPods accessories", "airpods-accessories-uk")])

deals("airpods-max-deals-uk", "AirPods Max", "B0GSS2Q1HR",
 [("AirPods Max 2", "B0GSS2Q1HR", "Newest", "good", "Over-ear, ANC."),
  ("AirPods Max (USB-C)", "B0DGHXBDQQ", "Previous model", "good", "Check the price gap.")],
 f"AirPods Max 2 are {P('B0GSS2Q1HR')} on Amazon UK today and the previous AirPods Max {P('B0DGHXBDQQ')}. If they're within a few pounds, buy the Max 2.",
 [("What's the cheapest price for AirPods Max in the UK?", "Today's Amazon prices for both models are at the top of this page, re-checked every morning."),
  ("Are AirPods Max worth it?", "For iPhone owners who want Apple's best over-ear sound and seamless switching, yes; Sony's XM range matches the noise cancelling for less."),
  ("Do AirPods Max come with a case?", "They come with Apple's Smart Case; many owners add a hard case for travel.")],
 [("AirPods deals", "airpods-black-friday-deals-2026"), ("noise-cancelling headphones deals", "noise-cancelling-headphones-deals-uk"), ("Sony headphones deals", "sony-headphones-deals-uk")])

deals("kindle-paperwhite-deals-uk", "Kindle Paperwhite", "B0CFPWLGF2",
 [("Kindle Paperwhite (2024) 16GB", "B0CFPWLGF2", "Best Kindle for most", "great", "7-inch, waterproof."),
  ("Kindle Paperwhite Signature Edition (2024)", "B0CFPN47NY", "Signature", "great", "Wireless charging, auto light."),
  ("Kindle Paperwhite Signature Edition 32GB (newest)", "B0GV6CHW6V", "Newest Signature", "good", "Latest model."),
  ("Kindle Paperwhite Kids", "B0CFPHTQFP", "For kids", "good", "Case, Kids+ and 2-year guarantee."),
  ("Kindle Colorsoft Signature Edition", "B0GV5ZZN91", "Colour", "good", "Colour screen for comics.")],
 f"the Kindle Paperwhite is {P('B0CFPWLGF2')} on Amazon UK today, and the 2024 Signature Edition {P('B0CFPN47NY')}: when they're this close, the Signature (wireless charging, auto-brightness) is the better buy. For a child, the Paperwhite Kids is {P('B0CFPHTQFP')}.",
 [("What's the cheapest Kindle Paperwhite price today?", "Today's Amazon price is at the top of this page, re-checked every morning."),
  ("Paperwhite or Signature Edition?", "The Signature adds wireless charging, an auto-adjusting light and more storage; buy it when the price gap is small."),
  ("Is the Kindle Paperwhite waterproof?", "Yes: it's rated IPX8.")],
 [("Kindle Paperwhite vs Signature Edition", "kindle-paperwhite-vs-signature-edition-uk"), ("Kindle vs Kindle Paperwhite", "kindle-vs-kindle-paperwhite"), ("Kindle deals", "kindle-black-friday-deals-2026"), ("Kindle accessories", "kindle-accessories-uk")])

deals("apple-watch-se-3-deals-uk", "Apple Watch SE 3", "B0HJ9VKGVW",
 [("Apple Watch SE 3 GPS 40mm", "B0HJ9VKGVW", "Cheapest Apple Watch", "great", "Smaller size."),
  ("Apple Watch SE 3 GPS 44mm", "B0HJBN5H87", "Bigger screen", "great", "Larger size."),
  ("Apple Watch Series 11 GPS 42mm", "B0FQFNPWC8", "Step up", "good", "Always-on, more sensors.")],
 f"the Apple Watch SE 3 is {P('B0HJ9VKGVW')} (40mm) and {P('B0HJBN5H87')} (44mm) on Amazon UK today, the cheapest current Apple Watch. The Series 11 42mm is {P('B0FQFNPWC8')}.",
 [("What's the cheapest Apple Watch in the UK?", "The Apple Watch SE 3 40mm; today's price is at the top of this page."),
  ("Apple Watch SE 3 or Series 11?", "The SE 3 covers fitness, notifications and crash detection; the Series 11 adds more health sensors and a brighter display. See our SE 3 vs Series 11 guide."),
  ("40mm or 44mm?", "Try it on your wrist if you can: 40mm suits smaller wrists; 44mm is easier to read.")],
 [("Apple Watch deals", "apple-watch-deals-uk"), ("Apple Watch SE 3 vs Series 11", "apple-watch-se-3-vs-series-11"), ("Apple Watch straps", "apple-watch-straps-uk")])

print(len(NEW), "pages:", " ".join(NEW))
