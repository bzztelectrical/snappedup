import json
L = {"cheapest-way-to-keep-warm-uk": ("cheapest way to keep warm in 2027", ["heated-throw-deals-uk", "hair-dryer-deals-uk", "christmas-gifts-for-grandparents-uk", "smart-home-gifts-uk", "january-sales-2027-uk", "dressing-gown-deals-uk"]),
 "what-to-buy-with-amazon-gift-card-uk": ("what to buy with an Amazon gift card", ["gift-cards-christmas-uk", "digital-christmas-gifts-uk", "amazon-boxing-day-sale-2026", "boxing-day-sales-2026-uk", "january-sales-2027-uk", "tech-gifts-under-50-uk"]),
 "new-kindle-what-to-do-first-uk": ("new Kindle: what to do first", ["kindle-black-friday-deals-2026", "kindle-accessories-uk", "kindle-unlimited-free-trial-uk", "kindle-vs-kindle-paperwhite", "gifts-for-book-lovers-uk"]),
 "boxing-day-tv-deals-uk": ("Boxing Day TV prices to beat", ["boxing-day-sales-2026-uk", "amazon-boxing-day-sale-2026", "january-sales-2027-uk", "tv-black-friday-deals-2026", "55-inch-tv-deals-uk", "65-inch-tv-deals-uk", "oled-tv-deals-uk"]),
 "boxing-day-apple-deals-uk": ("Boxing Day Apple prices to beat", ["boxing-day-sales-2026-uk", "amazon-boxing-day-sale-2026", "january-sales-2027-uk", "apple-deals-uk", "apple-watch-deals-uk", "airpods-black-friday-deals-2026"]),
 "boxing-day-vacuum-deals-uk": ("Boxing Day vacuum prices to beat", ["boxing-day-sales-2026-uk", "january-sales-2027-uk", "dyson-black-friday-deals-2026", "shark-black-friday-deals-2026", "dyson-v15-vs-v12-vs-v8-uk"]),
 "boxing-day-lego-deals-uk": ("Boxing Day LEGO prices to beat", ["boxing-day-sales-2026-uk", "january-sales-2027-uk", "lego-black-friday-deals-2026", "lego-botanicals-deals-uk", "lego-star-wars-deals-uk", "lego-technic-deals-uk"])}
by, n = {}, 0
for s, (t, src) in L.items():
    for x in src: by.setdefault(x, []).append((t, s))
for x, ls in by.items():
    f = f"content/posts/guide-{x}.json"; p = json.load(open(f)); ls = [l for l in ls if f"/guides/{l[1]}/" not in p["body"]]
    if ls: p["body"] = p["body"].rstrip() + "\n\nNew: " + ", ".join(f"[{t}](/guides/{s}/)" for t, s in ls) + "."; n += len(ls); json.dump(p, open(f, "w"), indent=2, ensure_ascii=False)
print(n, "links")
# track extra products for the next price run
f = "data/track.json"; d = json.load(open(f)); q = d["queries"]
new = ["De'Longhi Dragon oil filled radiator", "Dreo ceramic heater 1500W", "Pro Breeze ceramic fan heater", "Tefal convector heater", "heated airer with cover", "winged heated airer", "Meaco Arete One 20L dehumidifier", "Meaco Arete Two 12L", "Duux Bora dehumidifier", "Pro Breeze 20L dehumidifier", "Dreamland electric blanket double", "Dreamland electric blanket king dual control", "Silentnight dual control electric blanket king", "electric mattress topper heated", "draught excluder for doors", "radiator reflector foil", "secondary glazing film", "thermal curtains eyelet", "Tado V3+ smart radiator thermostat", "Hive smart heating thermostat", "oodie hooded blanket", "heated foot warmer electric", "slow cooker 3.5L", "smart meter energy monitor plug", "thermos flask 1L", "Hisense 75 inch TV", "Samsung 65 inch QN70H", "LG C6 55 inch OLED", "Toshiba 43 inch TV", "JMGO projector", "Valentines gift for her", "Valentines gift for him", "LEGO Valentine's Day set", "LEGO roses", "Galentines gift set", "couples gift set", "resistance bands set", "adjustable dumbbells pair", "yoga mat thick", "under desk treadmill", "protein shaker bottle", "meal prep containers glass", "2027 diary A5", "2027 wall calendar", "storage boxes with lids", "vacuum storage bags"]
add = [x for x in new if x.lower() not in {y.lower() for y in q}]; q += add; json.dump(d, open(f, "w"), ensure_ascii=False, indent=1 if open(f).read(3).count("\n") else None); print("+", len(add), "tracked")
