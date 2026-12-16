# 16 Dec 2026 morning (generator copied from 1215): 5 evergreen pages cloned from today's top ChatGPT landers
# (ipad-deals-uk 81 visits/day, pokemon-tcg 33, fire-tv-stick 26, airpods 23) + Google autocomplete
# ("best pokemon packs to buy right now", "fire tv stick vs google tv streamer / roku", "airpods 4 vs 5", "ipad for students").
# Card prices: data/amz-prices.json dated 15-16 Dec only (asserted). Text uses live {{p:ASIN}} tokens.
import json, re
D = json.load(open("data/amz-prices.json"))
BY = {}
for v in D.values():
    a = v.get("asin")
    if a and (a not in BY or v["at"] > BY[a]["at"]): BY[a] = v
def price(a):
    v = BY[a]; assert v["at"][:10] >= "2026-12-15", (a, v["at"]); assert not re.search(r"renewed|refurb|\(Re", v["title"], re.I), a
    return v["p"]
NOTE = "Amazon price refreshed every morning."
A = lambda a: f"https://www.amazon.co.uk/dp/{a}"
P = lambda a: "{{p:" + a + "}}"
NEW = []
def page(slug, title, seo, desc, short, picks, faqs, see, tags, extra=""):
    ds = [{"name": n, "retailer": "Amazon", "price": price(a), "url": A(a), "verdict": v, "verdictLevel": l, "note": f"{note} {NOTE}"} for (n, a, v, l, note) in picks]
    buy = [f"**{v}:** {n} ({P(a)})." for (n, a, v, l, note) in picks]
    body = "## Which to buy\n\n" + "\n".join(f"- {b}" for b in buy) + "\n\n" + "\n\n".join(f"### {q}\n\n{a}" for q, a in faqs) + (f"\n\n{extra}" if extra else "") + "\n\nSee also: " + ", ".join(f"[{t}](/guides/{s}/)" for t, s in see) + "."
    p = {"type": "guide", "date": "2026-12-16", "updated": "2026-12-16", "slug": slug, "tags": list(tags), "title": title, "seoTitle": seo, "description": desc,
         "intro": f"**Short answer (checked {{{{checked}}}}): {short}**\n\nAmazon prices on each card refresh every morning.", "body": body, "deals": ds}
    json.dump(p, open(f"content/posts/guide-{slug}.json", "w"), indent=2, ensure_ascii=False); NEW.append(slug)


TECH = ("tech",); TOYS = ("toys",)

# 1 Best Pokémon packs to buy right now
s = [("Prismatic Evolutions Booster Bundle (6 packs)", "B0DN98RVZM", "Best value packs", "great", "Six packs of the most wanted modern set."),
     ("Mega Evolution Delta Reign Booster Bundle (6 packs)", "B0HG3RVZLW", "Newest set", "great", "Six packs, latest Mega Evolution set."),
     ("Pokémon TCG 30th Celebration Elite Trainer Box", "B0H8SV3WJ8", "Best gift box", "great", "9 packs, full-art promo, sleeves, dice."),
     ("Ascended Heroes Elite Trainer Box", "B0G3CY83L5", "ETB alternative", "good", "9 packs plus accessories."),
     ("Mega Moonlit Tin (Mega Gengar ex)", "B0GWK631XY", "Stocking filler", "good", "4 packs and a foil promo."),
     ("Phantasmal Flames booster pack", "B0FS7FJZGX", "Single pack", "good", "One pack to try a set.")]
page("best-pokemon-packs-to-buy-uk", "Best Pokémon packs to buy right now (UK)",
 "Best Pokémon Packs to Buy Right Now UK: Sets, Bundles & ETBs From {{p:B0FS7FJZGX}} (Checked {{checked}})",
 "The best Pokémon TCG packs and sets to buy in the UK right now: Prismatic Evolutions and Delta Reign booster bundles, the 30th Celebration Elite Trainer Box and Mega Moonlit tins, with today's Amazon prices.",
 f"for opening, the best value is a 6-pack booster bundle: Prismatic Evolutions is {P('B0DN98RVZM')} and Delta Reign {P('B0HG3RVZLW')} today. For a gift, the 30th Celebration Elite Trainer Box ({P('B0H8SV3WJ8')}) has 9 packs plus sleeves, dice and a full-art promo. A Mega Moonlit tin ({P('B0GWK631XY')}) is the stocking filler.",
 s, [("Which Pokémon set is best to buy right now?", "Prismatic Evolutions for the chase cards and collector demand; the newest Mega Evolution sets (Delta Reign, Ascended Heroes) for players and for prices close to RRP."),
     ("Is a booster bundle or an Elite Trainer Box better value?", "Per pack, booster bundles are cheaper. ETBs cost more per pack but add sleeves, dice, energy cards and a promo, which makes them the better present."),
     ("How do I avoid fake Pokémon cards?", "Buy sealed products sold or dispatched by Amazon or the official Pokémon brand store; avoid 'mystery' bundles of loose cards if you want guaranteed packs."),
     ("Will Pokémon prices drop after Christmas?", "Popular sets like Prismatic Evolutions tend to rise once reprints stop; newer sets often dip in January. Our price pages track each product daily.")],
 [("Pokémon TCG deals", "pokemon-tcg-black-friday-deals-2026"), ("Pokémon Elite Trainer Box deals", "pokemon-elite-trainer-box-deals-uk"), ("Pokémon ETB vs booster bundle", "pokemon-etb-vs-booster-bundle-uk"), ("Pokémon gifts", "pokemon-gifts-uk")], TOYS)

# 2 ETB vs booster bundle
s = [("Prismatic Evolutions Elite Trainer Box", "B0DLPL7LC5", "ETB: best present", "great", "9 packs + accessories + promo."),
     ("Prismatic Evolutions Booster Bundle", "B0DN98RVZM", "Bundle: cheapest per pack", "great", "6 packs, nothing else."),
     ("30th Celebration Elite Trainer Box", "B0H8SV3WJ8", "Anniversary ETB", "good", "Full-art promo card."),
     ("Delta Reign Booster Bundle", "B0HG3RVZLW", "Newest bundle", "good", "6 packs.")]
page("pokemon-etb-vs-booster-bundle-uk", "Pokémon Elite Trainer Box vs Booster Bundle: which is better value? (UK)",
 "Pokémon ETB vs Booster Bundle UK: Which Is Better Value? ({{p:B0DLPL7LC5}} vs {{p:B0DN98RVZM}}, Checked {{checked}})",
 "Pokémon Elite Trainer Box vs Booster Bundle: price per pack, what's inside and which to buy as a gift, with today's Amazon UK prices.",
 f"the booster bundle is the cheaper way to open packs: the Prismatic Evolutions bundle is {P('B0DN98RVZM')} for 6 packs, against {P('B0DLPL7LC5')} for the Elite Trainer Box with 9 packs. Buy the ETB as a present (sleeves, dice, storage box and a promo card); buy bundles if you just want to open packs.",
 s, [("What's in a Pokémon Elite Trainer Box?", "Usually 9 booster packs, 65 card sleeves, 45 energy cards, dice, condition markers, a player's guide, a storage box and a promo card."),
     ("What's in a booster bundle?", "Six booster packs of one set, and nothing else."),
     ("Which is better for kids?", "The ETB: the sleeves and box make it feel like a proper present, and the dice and markers help them play.")],
 [("Pokémon Elite Trainer Box deals", "pokemon-elite-trainer-box-deals-uk"), ("best Pokémon packs to buy", "best-pokemon-packs-to-buy-uk"), ("Pokémon TCG deals", "pokemon-tcg-black-friday-deals-2026")], TOYS)

# 3 Fire TV Stick vs Google TV Streamer vs Roku
s = [("Amazon Fire TV Stick 4K Plus", "B0F7ZFCZNL", "Best value 4K", "great", "Wi-Fi 6, Dolby Vision/Atmos, Alexa remote."),
     ("Amazon Fire TV Stick 4K Max", "B0CW4BT33G", "Fastest Fire Stick", "great", "Wi-Fi 6E, more storage."),
     ("Roku Streaming Stick 4K", "B09HMN88PC", "Simplest menus", "good", "No ads on the home screen push."),
     ("Google TV Streamer (4K)", "B0DBLWTQCT", "Best for Google/Android homes", "good", "Box with Ethernet, Matter/Thread hub."),
     ("Amazon Fire TV Cube", "B09BZVGR73", "Hands-free Alexa box", "good", "Built-in speaker, Ethernet.")]
page("fire-tv-stick-vs-google-tv-streamer-uk", "Fire TV Stick vs Google TV Streamer vs Roku (UK)",
 "Fire TV Stick vs Google TV Streamer vs Roku UK 2026: Which to Buy? ({{p:B0F7ZFCZNL}} vs {{p:B0DBLWTQCT}}, Checked {{checked}})",
 "Amazon Fire TV Stick 4K vs Google TV Streamer vs Roku Streaming Stick 4K: apps, speed, menus and today's Amazon UK prices.",
 f"for most UK homes the Fire TV Stick 4K Plus ({P('B0F7ZFCZNL')}) is the best value; the Roku Streaming Stick 4K ({P('B09HMN88PC')}) has the simplest menus; the Google TV Streamer ({P('B0DBLWTQCT')}) is the pick if you use Google Home, a Pixel or YouTube most. All three have BBC iPlayer, ITVX, Channel 4, Netflix, Prime Video and Disney+.",
 s, [("Is the Google TV Streamer better than a Fire TV Stick?", "It's faster, has Ethernet and doubles as a smart-home hub, but costs several times more. For just watching TV, the Fire Stick does the same job."),
     ("Fire TV Stick or Roku?", "Fire TV is better with Alexa and Prime Video; Roku's menu is plainer and less ad-heavy. Both get every UK catch-up app."),
     ("Does the Fire TV Stick work with Freeview Play apps?", "Yes: iPlayer, ITVX, Channel 4, My5 and U are all available.")],
 [("Fire TV Stick deals", "fire-tv-stick-deals-uk"), ("Fire TV Stick HD vs 4K vs 4K Max", "fire-tv-stick-hd-vs-4k-vs-4k-max-uk"), ("Fire TV Stick vs Roku", "fire-tv-stick-vs-roku-uk")], TECH)

# 4 AirPods 4 vs AirPods 5
s = [("Apple AirPods 4", "B0DGHWD7CT", "Cheapest AirPods", "good", "Open fit, no noise cancelling."),
     ("Apple AirPods 4 with Active Noise Cancellation", "B0DGHYDYJL", "AirPods 4 with ANC", "good", "ANC and wireless charging case."),
     ("Apple AirPods 5", "B0HJB781TY", "Best open-fit AirPods", "great", "Newest; ANC."),
     ("Apple AirPods Pro 3", "B0FQF32239", "Best noise cancelling", "great", "In-ear tips, heart-rate sensing.")]
page("airpods-4-vs-airpods-5-uk", "AirPods 4 vs AirPods 5 vs AirPods 4 ANC (UK)",
 "AirPods 4 vs AirPods 5 UK: Differences & Which to Buy ({{p:B0DGHWD7CT}} vs {{p:B0HJB781TY}}, Checked {{checked}})",
 "AirPods 4 vs AirPods 4 with ANC vs AirPods 5 vs AirPods Pro 3: noise cancelling, fit, case and today's Amazon UK prices.",
 f"today AirPods 5 are {P('B0HJB781TY')}, AirPods 4 {P('B0DGHWD7CT')} and AirPods 4 with ANC {P('B0DGHYDYJL')}. When the AirPods 5 cost about the same as AirPods 4, buy the AirPods 5. If you want the best noise cancelling and a secure in-ear fit, AirPods Pro 3 are {P('B0FQF32239')}.",
 s, [("What's the difference between AirPods 4 and AirPods 4 with ANC?", "The ANC model adds active noise cancellation, transparency mode, a wireless-charging case with a speaker for Find My. Same open-fit design."),
     ("AirPods 5 vs AirPods Pro 3?", "AirPods 5 keep the open fit (no silicone tips); AirPods Pro 3 seal in the ear for much stronger noise cancelling and stay in better for running."),
     ("Do AirPods 4 cases fit AirPods 5?", "Check the listing: many cases are sold for both, but the case shapes can differ slightly.")],
 [("AirPods deals", "airpods-black-friday-deals-2026"), ("AirPods 5 vs AirPods Pro 3", "airpods-5-vs-airpods-pro-3"), ("AirPods accessories", "airpods-accessories-uk")], TECH)

# 5 Best iPad for students
s = [("Apple iPad 11-inch (A16) 128GB", "B0DZ77X9FQ", "Best for most students", "great", "Notes, reading, video."),
     ("Apple Pencil (USB-C)", "B0CL7DZXB2", "Pencil for the A16", "good", "Handwritten notes."),
     ("ESR keyboard case for iPad (A16)", "B0FLJS7R9Q", "Cheap keyboard", "good", "Detachable keyboard case."),
     ("Apple iPad Air 11-inch (M4) 128GB", "B0GQVR53CK", "For art and design students", "good", "M4, Pencil Pro support."),
     ("Apple Pencil Pro", "B0D3J7CKFR", "Pencil for the Air", "good", "Pressure and tilt for drawing."),
     ("Logitech Combo Touch for iPad Air 11-inch", "B0D429ZMGM", "Laptop-style keyboard", "good", "Trackpad keyboard case.")]
page("best-ipad-for-students-uk", "Best iPad for students UK 2026 (university, sixth form and note-taking)",
 "Best iPad for Students UK 2026: iPad vs iPad Air for Uni & Notes ({{p:B0DZ77X9FQ}}, Checked {{checked}})",
 "The best iPad for students in the UK: iPad A16 vs iPad Air M4 for note-taking, uni and drawing, which Apple Pencil and keyboard to add, and today's Amazon prices.",
 f"for most students the iPad A16 ({P('B0DZ77X9FQ')}) plus the Apple Pencil USB-C ({P('B0CL7DZXB2')}) is enough for notes, reading and lectures. Art, design and architecture students should buy the iPad Air M4 ({P('B0GQVR53CK')}) with the Apple Pencil Pro ({P('B0D3J7CKFR')}). If you'll type long essays, compare it with a MacBook Air first.",
 s, [("Is an iPad good enough for university?", "For notes, reading PDFs and lectures, yes. For long essays and specialist software, a laptop is easier: see our iPad vs MacBook Air guide."),
     ("Which iPad is best for note-taking?", "The iPad A16 with the Apple Pencil USB-C. Apps like GoodNotes and Notability work on every current iPad."),
     ("Do students get money off on Amazon?", "Prime Student is free for 6 months for UK students and 18–24s, then half price, with free fast delivery. Amazon doesn't run a separate iPad student discount."),
     ("Which keyboard should I get?", "A cheap keyboard case for the A16 is fine for emails; the Logitech Combo Touch for the Air feels closer to a laptop.")],
 [("iPad deals", "ipad-deals-uk"), ("iPad vs MacBook Air", "ipad-vs-macbook-air-uk"), ("Apple Pencil vs Logitech Crayon", "apple-pencil-vs-logitech-crayon-uk"), ("iPad accessories", "ipad-accessories-uk")], TECH)

print(len(NEW), "pages:", " ".join(NEW))
