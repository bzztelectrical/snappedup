# 18 Dec afternoon (owner: "do what you need to do"). Idea from this morning's review: Boxing Day pages per top ChatGPT lander,
# live by 18-22 Dec so ChatGPT and Google have them before 26 Dec. Prices: data/amz-prices.json dated 18 Dec (prices run 14:27).
# Honest framing: today's Amazon price, re-checked every morning through the sales; no promised discounts.
exec(open("tools/_hdr1218b.py").read())
def bd(slug, prod, lead, picks, short, tips, see):
    page(slug, f"Boxing Day {prod} deals UK 2026: today's price and what to expect",
         f"Boxing Day {prod} Deals UK 2026: From {{{{p:{lead}}}}} Today (Checked {{{{checked}}}})",
         f"Boxing Day 2026 {prod} deals in the UK: today's Amazon prices, re-checked every morning through the sales, plus which model to buy and whether to wait.",
         short, picks,
         [(f"Will {prod} be cheaper on Boxing Day 2026?", f"Sometimes, but not always: Amazon's Boxing Day sale usually starts on 26 December and many prices match what you can already get. The prices on this page are re-checked every morning, so you can compare today's price with the sale price on the day."),
          ("When does the Amazon Boxing Day sale start?", "Amazon UK's Boxing Day deals usually go live early on 26 December and run into early January. See our Amazon Boxing Day sale guide for dates."),
          ("Buy now or wait?", tips)],
         see, ("tech", "boxing-day"))
SEE = ("Amazon Boxing Day sale 2026", "amazon-boxing-day-sale-2026")
bd("boxing-day-ipad-deals-uk", "iPad", "B0DZ77X9FQ",
 [("Apple iPad 11-inch (A16, 128GB, Wi-Fi)", "B0DZ77X9FQ", "Best value iPad", "great", "The one most people should buy."),
  ("Apple iPad Air 11-inch (M4, 128GB, Wi-Fi)", "B0GQVR53CK", "Faster iPad", "good", "M4 chip, Pencil Pro support.")],
 f"the standard iPad 11-inch is {P('B0DZ77X9FQ')} on Amazon UK today and the iPad Air M4 {P('B0GQVR53CK')}. We re-check these every morning through the Boxing Day sale.",
 "If you need it for Christmas Day, buy now: Boxing Day iPad discounts are usually small (often £10-£30) and the base iPad is already close to its lowest price. If it's for yourself, waiting costs nothing; check this page on 26 December.",
 [SEE, ("iPad deals", "ipad-deals-uk"), ("iPad Air deals", "ipad-air-deals-uk"), ("Boxing Day Apple deals", "boxing-day-apple-deals-uk")])
bd("boxing-day-airpods-deals-uk", "AirPods", "B0DGHWD7CT",
 [("Apple AirPods 4", "B0DGHWD7CT", "Cheapest AirPods", "great", "Open fit, USB-C."),
  ("Apple AirPods 4 with ANC", "B0DGHYDYJL", "With noise cancelling", "good", "ANC in an open fit."),
  ("Apple AirPods Pro 3", "B0FQF32239", "Best AirPods", "great", "Best ANC, heart-rate."),
  ("Apple AirPods Max 2", "B0GSS2Q1HR", "Over-ear", "good", "Newest AirPods Max.")],
 f"AirPods 4 are {P('B0DGHWD7CT')}, AirPods 4 with ANC {P('B0DGHYDYJL')} and AirPods Pro 3 {P('B0FQF32239')} on Amazon UK today. We re-check every morning through the Boxing Day sale.",
 "AirPods Pro 3 at today's price is already a strong deal; Boxing Day rarely beats Black Friday's AirPods prices by much. Buy now if it's a Christmas present.",
 [SEE, ("AirPods deals", "airpods-black-friday-deals-2026"), ("AirPods Pro deals", "airpods-pro-deals-uk"), ("AirPods 4 deals", "airpods-4-deals-uk")])
bd("boxing-day-kindle-deals-uk", "Kindle", "B0G4SM81G1",
 [("Amazon Kindle 16GB (newest gen)", "B0G4SM81G1", "Cheapest Kindle", "great", "Light, glare-free."),
  ("Amazon Kids Kindle (newest gen)", "B0GP6R4X8R", "For kids", "good", "Cover, 2-year guarantee, Kids+."),
  ("Kindle Paperwhite Kids", "B0CFPL588V", "Bigger kids' Kindle", "good", "7-inch, waterproof.")],
 f"the newest Kindle is {P('B0G4SM81G1')} on Amazon UK today, the Kids Kindle {P('B0GP6R4X8R')} and the Paperwhite Kids {P('B0CFPL588V')}.",
 "Kindles get their deepest cuts on Prime Day and Black Friday; Boxing Day cuts are usually smaller. If it's a present for Christmas Day, buy now.",
 [SEE, ("Kindle deals", "kindle-black-friday-deals-2026"), ("Kindle Paperwhite deals", "kindle-paperwhite-deals-uk"), ("Kindle Scribe Colorsoft deals", "kindle-scribe-colorsoft-deals-uk")])
bd("boxing-day-fire-tv-stick-deals-uk", "Fire TV Stick", "B0DJGCX6Q2",
 [("Fire TV Stick HD (newest gen)", "B0DJGCX6Q2", "Cheapest", "great", "Full HD TVs."),
  ("Fire TV Stick 4K Select", "B0CN41YQKQ", "Cheapest 4K", "good", "Basic 4K."),
  ("Fire TV Stick 4K Plus", "B0F7ZFCZNL", "Best value 4K", "great", "Wi-Fi 6, Dolby Vision."),
  ("Fire TV Stick 4K Max (newest gen)", "B0CW4BT33G", "Fastest stick", "good", "Wi-Fi 6E.")],
 f"Fire TV Sticks on Amazon UK today: HD {P('B0DJGCX6Q2')}, 4K Select {P('B0CN41YQKQ')}, 4K Plus {P('B0F7ZFCZNL')}, 4K Max {P('B0CW4BT33G')}.",
 "Fire TV Sticks are at or near their usual sale prices now, so there's little reason to wait for Boxing Day.",
 [SEE, ("Fire TV Stick deals", "fire-tv-stick-deals-uk"), ("Fire TV Stick 4K Max deals", "fire-tv-stick-4k-max-deals-uk"), ("Fire TV Stick HD vs 4K vs 4K Max", "fire-tv-stick-hd-vs-4k-vs-4k-max-uk")])
bd("boxing-day-meta-quest-deals-uk", "Meta Quest 3S", "B09MJRCXHN",
 [("Meta Quest 3S 128GB", "B09MJRCXHN", "Best value VR", "great", "Resident Evil 4 included."),
  ("Meta Quest 3S 256GB", "B09MJSXLQ1", "More storage", "good", "Room for more games.")],
 f"the Meta Quest 3S 128GB is {P('B09MJRCXHN')} on Amazon UK today and the 256GB {P('B09MJSXLQ1')}.",
 "The 128GB at today's price is close to its best; buy now if it's for Christmas morning (set it up before wrapping so updates are done).",
 [SEE, ("Meta Quest 3S deals", "meta-quest-3s-deals-uk"), ("Boxing Day tech deals", "boxing-day-sales-2026-uk")])
bd("boxing-day-pokemon-deals-uk", "Pokémon TCG", "B0GWK631XY",
 [("Pokémon TCG: Mega Moonlit Tin (Mega Gengar ex)", "B0GWK631XY", "Stocking filler", "great", "4 boosters + promo."),
  ("Pokémon TCG: Prismatic Evolutions Booster Bundle", "B0DN98RVZM", "Popular set", "good", "6 boosters."),
  ("Pokémon TCG: Delta Reign Booster Bundle", "B0HG3RVZLW", "Newest bundle", "good", "6 boosters."),
  ("Pokémon TCG: Ascended Heroes Elite Trainer Box", "B0G3CY83L5", "Elite Trainer Box", "good", "9 boosters + accessories.")],
 f"on Amazon UK today: Mega Moonlit Tin {P('B0GWK631XY')}, Prismatic Evolutions Booster Bundle {P('B0DN98RVZM')}, Delta Reign Booster Bundle {P('B0HG3RVZLW')}, Ascended Heroes ETB {P('B0G3CY83L5')}. Only buy sold by Amazon or the official Pokémon store: third-party sellers often charge well over RRP.",
 "Pokémon products rarely get Boxing Day discounts, and popular sets sell out. If a product is at or under RRP today, buy it.",
 [SEE, ("Pokémon TCG deals", "pokemon-tcg-black-friday-deals-2026"), ("Boxing Day LEGO deals", "boxing-day-lego-deals-uk")])
bd("boxing-day-dyson-deals-uk", "Dyson", "B0FK5BWGGK",
 [("Dyson Supersonic Hair Dryer", "B0FK5BWGGK", "Best gift", "great", "Fast, quiet drying."),
  ("Dyson V10 Konical Cordless Vacuum", "B0GR6CYS31", "Cordless vacuum", "good", "150AW, tangle-free."),
  ("Dyson Ball Animal Origin", "B0HDSQYQCL", "Upright vacuum", "good", "Corded, big bin.")],
 f"Dyson on Amazon UK today: Supersonic {P('B0FK5BWGGK')}, V10 Konical {P('B0GR6CYS31')} and Ball Animal Origin {P('B0HDSQYQCL')}.",
 "Dyson often runs its own Boxing Day sale, and Amazon matches some prices. For hair tools as Christmas gifts, today's prices are already well below RRP.",
 [SEE, ("Boxing Day vacuum deals", "boxing-day-vacuum-deals-uk"), ("Dyson deals", "dyson-black-friday-deals-2026")])
print(NEW)
