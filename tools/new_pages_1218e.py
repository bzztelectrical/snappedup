# 18 Dec 2026 evening growth run: 8 model-level "<model> deals UK" pages the family generator can't group,
# plus refreshes of 2 ChatGPT landers (pokemon-tcg, ps5). Prices: data/amz-prices.json dated 17-18 Dec only.
import json, re
D = json.load(open("data/amz-prices.json"))
BY = {}
for v in D.values():
    a = v.get("asin")
    if a and (a not in BY or v["at"] > BY[a]["at"]): BY[a] = v
def price(a):
    v = BY[a]; assert v["at"][:10] >= "2026-12-17", (a, v["at"]); assert not re.search(r"renewed|refurb|\(Re", v["title"], re.I), a
    return v["p"]
NOTE = "Amazon price refreshed every morning."
A = lambda a: f"https://www.amazon.co.uk/dp/{a}"
P = lambda a: "{{p:" + a + "}}"
NEW = []
def page(slug, title, seo, desc, short, picks, faqs, see, tags, extra=""):
    ds = [{"name": n, "retailer": "Amazon", "price": price(a), "url": A(a), "verdict": v, "verdictLevel": l, "note": f"{note} {NOTE}"} for (n, a, v, l, note) in picks]
    buy = [f"**{v}:** {n} ({P(a)})." for (n, a, v, l, note) in picks]
    body = "## Which to buy\n\n" + "\n".join(f"- {b}" for b in buy) + "\n\n" + "\n\n".join(f"### {q}\n\n{a}" for q, a in faqs) + (f"\n\n{extra}" if extra else "") + "\n\nSee also: " + ", ".join(f"[{t}](/guides/{s}/)" for t, s in see) + "."
    p = {"type": "guide", "date": "2026-12-18", "updated": "2026-12-18", "slug": slug, "tags": list(tags), "title": title, "seoTitle": seo, "description": desc,
         "intro": f"**Short answer (checked {{{{checked}}}}): {short}**\n\nAmazon prices on each card refresh every morning.", "body": body, "deals": ds}
    json.dump(p, open(f"content/posts/guide-{slug}.json", "w"), indent=2, ensure_ascii=False); NEW.append(slug)

TECH = ("tech",)
R = lambda a: "{{range:" + a + "}}"
def deals(slug, model, lead, picks, short, faqs, rel, tags=TECH, title=None):
    hist = "## What each has cost on Amazon\n\nFrom our own daily checks:\n\n" + "\n".join(f"- **{n}:** {R(a)}." for (n, a, v, l, note) in picks)
    page(slug, title or f"{model} deals UK: today's prices and which to buy",
         f"{model} Deals UK: Cheapest Price Today {{{{p:{lead}}}}}",
         f"{model} deals in the UK: today's Amazon prices, what each has cost on our daily checks, and which one to buy.",
         short, picks, faqs, rel, tags, hist)

deals("samsung-galaxy-watch-8-deals-uk", "Samsung Galaxy Watch8", "B0FBSDVZDG",
 [("Samsung Galaxy Watch8 (cheapest listing)", "B0FBSDVZDG", "Cheapest Watch8", "great", "Check the size and colour in the listing before you pay."),
  ("Samsung Galaxy Watch8 (second listing)", "B0FBSDVW1D", "Other size or colour", "good", "About £219 on every check since 13 December."),
  ("Samsung Galaxy Watch8 Classic 46mm", "B0FBSCD5HV", "Rotating bezel", "great", "The Classic adds the physical rotating bezel."),
  ("Google Pixel Watch 4 (41mm)", "B0FJFVVHNK", "Android alternative", "good", "Down from £349 on 15 December.")],
 f"the Samsung Galaxy Watch8 is {P('B0FBSDVZDG')} on Amazon UK today for the cheapest listing, and the Watch8 Classic 46mm is {P('B0FBSCD5HV')}. Both work best with a Samsung or other Android phone.",
 [("What is the cheapest Samsung Galaxy Watch8 in the UK today?", f"{P('B0FBSDVZDG')} on Amazon UK (checked {{{{checked}}}}). Our daily checks have it {R('B0FBSDVZDG')}."),
  ("Galaxy Watch8 or Watch8 Classic?", f"The Classic ({P('B0FBSCD5HV')}) adds a rotating bezel and a bigger 46mm case. If you don't care about the bezel, the standard Watch8 does the same health tracking for less."),
  ("Does the Galaxy Watch8 work with an iPhone?", "No. Galaxy Watches need an Android phone. With an iPhone, buy an Apple Watch."),
  ("Galaxy Watch8 or Pixel Watch 4?", f"Both run Wear OS. The Galaxy Watch8 has more health features on a Samsung phone; the Pixel Watch 4 ({P('B0FJFVVHNK')}) suits Pixel owners and Fitbit fans."),
  ("Will the Galaxy Watch8 be cheaper in the Boxing Day sales?", "Possibly a little, but its Amazon price has been steady on our December checks, so a current price near the bottom of its range is a fair buy.")],
 [("Samsung Galaxy Watch deals", "samsung-galaxy-watch-deals-uk"), ("smartwatch deals", "smartwatch-deals-uk"), ("Google Pixel deals", "google-pixel-deals-uk"), ("fitness tracker deals", "fitness-tracker-deals-uk")])

deals("google-pixel-watch-4-deals-uk", "Google Pixel Watch 4", "B0FJFVVHNK",
 [("Google Pixel Watch 4 (41mm)", "B0FJFVVHNK", "Cheapest Pixel Watch 4", "great", "Down from £349 on 15 December."),
  ("Google Pixel Watch 4 (45mm)", "B0FJFW5WZV", "Bigger screen and battery", "good", "Easier to read, lasts longer."),
  ("Samsung Galaxy Watch8", "B0FBSDVZDG", "Android alternative", "good", "Best with a Samsung phone.")],
 f"the Google Pixel Watch 4 is {P('B0FJFVVHNK')} for the 41mm and {P('B0FJFW5WZV')} for the 45mm on Amazon UK. The 41mm fell from £349 to £290 on 16 December on our checks.",
 [("What is the cheapest Pixel Watch 4 in the UK today?", f"The 41mm at {P('B0FJFVVHNK')} on Amazon UK. Our daily checks have it {R('B0FJFVVHNK')}."),
  ("41mm or 45mm Pixel Watch 4?", "41mm for smaller wrists; 45mm for a bigger screen and longer battery life. Features are otherwise the same."),
  ("Does the Pixel Watch 4 work with an iPhone?", "No. It needs an Android phone."),
  ("Is the Pixel Watch 4 a good deal right now?", f"At {P('B0FJFVVHNK')} it's below the £349 we saw until mid-December, so yes, unless the price page shows it lower since."),
  ("Do I need Fitbit Premium?", "No. The watch tracks steps, heart rate and sleep without it; Premium adds deeper reports.")],
 [("Google Pixel deals", "google-pixel-deals-uk"), ("Galaxy Watch8 deals", "samsung-galaxy-watch-8-deals-uk"), ("smartwatch deals", "smartwatch-deals-uk"), ("fitness tracker deals", "fitness-tracker-deals-uk")])

deals("oura-ring-4-deals-uk", "Oura Ring 4", "B0D9WVSZ56",
 [("Oura Ring 4, Silver (size 8 listing)", "B0D9WVSZ56", "Cheapest Oura", "great", "Each size is a separate listing: size first with the sizing kit."),
  ("Oura Ring 4, Black (size 10 listing)", "B0D9WV1TPJ", "Black finish", "good", "Same ring, different finish and size."),
  ("Oura Ring 4 sizing kit", "B0DWFSW47F", "Buy this first", "great", "Wear the dummy ring for a day before you order."),
  ("Oura Ring 5, Silver (size 8 listing)", "B0GRK1N94H", "Newest model", "good", "The newer ring costs about £100 more.")],
 f"the Oura Ring 4 is {P('B0D9WVSZ56')} on Amazon UK today (Silver, size 8 listing), and the newer Oura Ring 5 is {P('B0GRK1N94H')}. Order the sizing kit ({P('B0DWFSW47F')}) first: Oura sizes don't match normal ring sizes.",
 [("What is the cheapest Oura Ring in the UK today?", f"The Oura Ring 4 at {P('B0D9WVSZ56')} on Amazon UK. Our daily checks have it {R('B0D9WVSZ56')}."),
  ("Oura Ring 4 or Ring 5?", f"The Ring 4 at {P('B0D9WVSZ56')} tracks sleep, heart rate and activity well; the Ring 5 costs about £100 more. Most people will be happy with the Ring 4 at this price."),
  ("Do you need a subscription for the Oura Ring?", "Yes, for most features: the Oura membership costs £5.99 a month after the free trial. Budget for it before you buy."),
  ("How do I get the right Oura size?", "Use the Oura sizing kit and wear the dummy ring for 24 hours on the finger you'll use. Then buy the listing for that exact size."),
  ("Oura Ring or WHOOP?", "Oura is a ring with a monthly membership; WHOOP is a screenless band sold only as a membership. See our comparison below.")],
 [("Oura vs WHOOP", "oura-ring-vs-whoop-uk"), ("fitness tracker deals", "fitness-tracker-deals-uk"), ("smartwatch deals", "smartwatch-deals-uk")])

deals("ring-indoor-camera-deals-uk", "Ring Indoor Camera", "B0B6GKH3C2",
 [("Ring Indoor Camera (2nd Gen)", "B0B6GKH3C2", "Cheapest Ring camera", "great", "Plug-in 1080p camera with a privacy cover."),
  ("Ring Indoor Camera (2nd Gen), 2-pack", "B0C22B3M2J", "Best value for two rooms", "great", "Two cameras for little more than one."),
  ("Ring Indoor Camera Plus (newest gen), 2-pack", "B0FTSFBG15", "Sharper picture", "good", "The newer Plus model."),
  ("Ring Outdoor Camera Battery (Stick Up Cam)", "B0C5QXCP7Z", "For outside", "good", "Battery-powered, goes anywhere."),
  ("Blink Mini 2K+ (newest gen)", "B0F3BCVPNJ", "Cheaper alternative", "good", "Fell from £29.99 to £16.99 on 18 December.")],
 f"the Ring Indoor Camera (2nd Gen) is {P('B0B6GKH3C2')} on Amazon UK and the 2-pack is {P('B0C22B3M2J')}. If you need two cameras, the 2-pack is the better deal.",
 [("What is the cheapest Ring indoor camera in the UK?", f"The Ring Indoor Camera (2nd Gen) at {P('B0B6GKH3C2')} on Amazon UK. Our daily checks have it {R('B0B6GKH3C2')}."),
  ("Do Ring cameras need a subscription?", "Not to watch live and get alerts. To save and replay recordings you need Ring Home, a monthly plan."),
  ("Ring Indoor Camera or Blink Mini?", f"Both are cheap plug-in cameras. The Blink Mini 2K+ ({P('B0F3BCVPNJ')}) can save clips to a USB stick with a Sync Module; Ring has a privacy cover and works with Ring doorbells."),
  ("Is the 2-pack worth it?", f"Yes if you'll use both: {P('B0C22B3M2J')} for two against {P('B0B6GKH3C2')} for one."),
  ("Does the Ring Indoor Camera work with Alexa?", "Yes. You can view it on an Echo Show and get announcements on Echo speakers.")],
 [("Ring camera deals", "ring-camera-deals-uk"), ("Ring doorbell deals", "ring-doorbell-black-friday-deals-2026"), ("Ring vs Blink", "ring-vs-blink-uk"), ("Blink camera deals", "blink-camera-deals-uk"), ("home security deals", "home-security-deals-uk")])

deals("apple-watch-series-12-deals-uk", "Apple Watch Series 12", "B0HJBD17FW",
 [("Apple Watch Series 12 GPS 42mm", "B0HJBD17FW", "Cheapest Series 12", "great", "The newest Apple Watch."),
  ("Apple Watch Series 12 GPS 46mm", "B0HJBHN45P", "Bigger screen", "good", "Moved between £409.99 and £419 this week."),
  ("Apple Watch Series 11 GPS 46mm, Space Grey", "B0GDP7PK9N", "Save over £100", "great", "Last year's model; this listing has moved between £245 and £294.99 this week."),
  ("Apple Watch SE 3 GPS 40mm", "B0HJ9VKGVW", "Cheapest Apple Watch", "good", "The basics, for less.")],
 f"the Apple Watch Series 12 is {P('B0HJBD17FW')} for the 42mm and {P('B0HJBHN45P')} for the 46mm on Amazon UK. The Series 11 46mm is {P('B0GDP7PK9N')}, so it's the better buy unless you want this year's model.",
 [("What is the cheapest Apple Watch Series 12 in the UK today?", f"The 42mm GPS at {P('B0HJBD17FW')} on Amazon UK. Our daily checks have it {R('B0HJBD17FW')}."),
  ("Is the Series 12 worth it over the Series 11?", f"For most people no: the Series 11 at {P('B0GDP7PK9N')} has the same everyday features. Buy the Series 12 if you want the newest model and the longest software support."),
  ("Has the Apple Watch Series 12 been discounted?", "Not yet on our checks: the 42mm has been £369 every day since 13 December. The 46mm has moved by about £9."),
  ("42mm or 46mm?", "42mm for smaller wrists; 46mm for bigger text and slightly longer battery."),
  ("Does the Series 12 work with Android?", "No. Every Apple Watch needs an iPhone.")],
 [("Apple Watch deals", "apple-watch-deals-uk"), ("Series 11 vs Series 12", "apple-watch-series-11-vs-series-12-uk"), ("Apple Watch Series 11 deals", "apple-watch-series-11-deals-uk"), ("Apple Watch SE 3 deals", "apple-watch-se-3-deals-uk"), ("Garmin vs Apple Watch", "garmin-vs-apple-watch-uk")])

deals("echo-show-11-deals-uk", "Echo Show 11", "B0DTQM7MHB",
 [("Amazon Echo Show 11 (newest gen), Graphite", "B0DTQM7MHB", "The one to buy", "great", "Full HD 11-inch screen."),
  ("Amazon Echo Show 8 (newest gen)", "B0DTQFN969", "Smaller and cheaper", "good", "8.7-inch screen with spatial audio."),
  ("Amazon Echo Show 15 (newest gen)", "B0C7XNR559", "For the wall", "good", "15.6-inch family organiser."),
  ("Amazon Echo Show 5 (newest gen), Charcoal", "B09B2R18PG", "For the bedside", "good", "Compact alarm-clock size.")],
 f"the Echo Show 11 is {P('B0DTQM7MHB')} on Amazon UK today. The Echo Show 8 is {P('B0DTQFN969')} and the wall-mountable Echo Show 15 is {P('B0C7XNR559')}.",
 [("What is the cheapest price for the Echo Show 11?", f"{P('B0DTQM7MHB')} on Amazon UK (checked {{{{checked}}}}). Our daily checks have it {R('B0DTQM7MHB')}."),
  ("Echo Show 11 or Echo Show 8?", f"The Show 11 has a larger Full HD screen, better for recipes, video calls and cameras. The Show 8 ({P('B0DTQFN969')}) is fine for a smaller kitchen or bedroom."),
  ("Can the Echo Show 11 show my Ring or Blink camera?", "Yes. Ask Alexa to show the camera and the live view appears on screen."),
  ("Will the Echo Show 11 be cheaper on Boxing Day?", "Amazon devices are usually cut for big sales, so it may drop again. If today's price is near the bottom of its range on our checks, it's a fair buy now."),
  ("Which Echo Show should I buy?", "See our full guide below: Show 5 for the bedside, Show 8 for most rooms, Show 11 for the kitchen, Show 15 for the wall.")],
 [("Echo Show deals", "echo-show-deals-uk"), ("which Echo Show to buy", "which-echo-show-to-buy-uk"), ("Echo Show 5 deals", "echo-show-5-deals-uk"), ("Amazon Echo deals", "amazon-echo-deals-uk")])

deals("kitchenaid-artisan-stand-mixer-deals-uk", "KitchenAid Artisan stand mixer", "B081S1KWBG",
 [("KitchenAid Artisan 5KSM125 4.7L/4.8L, Matte Black", "B081S1KWBG", "Cheapest Artisan", "great", "The classic tilt-head Artisan."),
  ("KitchenAid Artisan 5KSM125 4.8L, Empire Red", "B07D47V2KM", "Classic red", "good", "Same mixer, the best-known colour."),
  ("KitchenAid Artisan 5KSM125 4.8L, Almond Cream", "B07KFNGSYD", "Cream", "good", "Same mixer."),
  ("KitchenAid Artisan 5KSM125 4.8L, Porcelain White", "B0CLYC2JMY", "White", "good", "Same mixer."),
  ("KitchenAid Artisan 5KSM175 with 4.7L and 3L bowls", "B0DJTCX7G6", "Two bowls", "good", "Adds a second 3L bowl and extra tools.")],
 f"the KitchenAid Artisan stand mixer (5KSM125) is {P('B081S1KWBG')} on Amazon UK in Matte Black, and about the same in Empire Red, Almond Cream and Porcelain White. The 5KSM175 with a second bowl is {P('B0DJTCX7G6')}.",
 [("What is the cheapest KitchenAid Artisan in the UK today?", f"The 5KSM125 at {P('B081S1KWBG')} on Amazon UK. Our daily checks have it {R('B081S1KWBG')}."),
  ("Is the KitchenAid Artisan worth it?", "Yes for regular bakers: it lasts for decades, takes dozens of attachments and holds its value. For occasional baking, a hand mixer is cheaper."),
  ("5KSM125 or 5KSM175?", f"The 5KSM175 ({P('B0DJTCX7G6')}) adds a 3L bowl and a few extra tools. Buy it if you'll use two bowls; otherwise the 5KSM125 is the same motor for less."),
  ("Does colour change the price?", "A little: different colours are separate listings and move independently, so compare the cards above."),
  ("Will the KitchenAid be cheaper in the January sales?", "Possibly. KitchenAid usually sees cuts in big sales, and today's price sits at the bottom of what we've tracked this month, so it's a fair buy now.")],
 [("KitchenAid deals", "kitchenaid-deals-uk"), ("KitchenAid Black Friday deals", "kitchenaid-black-friday-deals-2026"), ("Smeg deals", "smeg-deals-uk")], ("home",))

deals("nespresso-vertuo-pop-deals-uk", "Nespresso Vertuo Pop", "B0DVLPC7YH",
 [("Nespresso Vertuo Pop, Liquorice Black", "B0DVLPC7YH", "Cheapest Vertuo", "great", "Compact pod machine for Vertuo capsules."),
  ("Nespresso Vertuo Pop by De'Longhi, Black", "B0BB7KK5Y6", "Other listing", "good", "Was £47 until 14 December."),
  ("Nespresso Vertuo Pop bundle with Aeroccino milk frother", "B0D1KSJQVZ", "For lattes", "good", "Adds the milk frother."),
  ("Nespresso Vertuo Next by De'Longhi, Black", "B092W97RH8", "Bigger tank", "good", "Larger water tank and more cup sizes.")],
 f"the Nespresso Vertuo Pop is {P('B0DVLPC7YH')} on Amazon UK today, and {P('B0D1KSJQVZ')} with the milk frother. The Vertuo Next is {P('B092W97RH8')}.",
 [("What is the cheapest Nespresso Vertuo Pop in the UK?", f"{P('B0DVLPC7YH')} on Amazon UK (checked {{{{checked}}}}). Our daily checks have it {R('B0DVLPC7YH')}."),
  ("Vertuo Pop or Vertuo Next?", f"The Pop is smaller and cheaper; the Next ({P('B092W97RH8')}) has a bigger water tank and makes larger mugs. Both use the same Vertuo pods."),
  ("Is the bundle with the milk frother worth it?", "Only if you drink lattes or cappuccinos. Bought separately, an Aeroccino usually costs more than the difference."),
  ("Do Vertuo machines take Original Nespresso pods?", "No. Vertuo machines only take Vertuo pods, which read a barcode on the rim."),
  ("Will the Vertuo Pop be cheaper on Boxing Day?", "It's already near the bottom of its range on our checks. If you see it under £40, buy.")],
 [("Nespresso deals", "nespresso-deals-uk"), ("Vertuo Pop vs Next", "nespresso-vertuo-pop-vs-next-uk"), ("Nespresso machine deals", "nespresso-machine-deals-uk"), ("gifts for coffee lovers", "gifts-for-coffee-lovers-uk")], ("home",))

# ---------- links from parent pages ----------
PARENT = {
 "samsung-galaxy-watch-8-deals-uk": ("Galaxy Watch8 deals", ["samsung-galaxy-watch-deals-uk", "smartwatch-deals-uk"]),
 "google-pixel-watch-4-deals-uk": ("Pixel Watch 4 deals", ["google-pixel-deals-uk", "smartwatch-deals-uk", "fitness-tracker-deals-uk"]),
 "oura-ring-4-deals-uk": ("Oura Ring 4 deals", ["oura-ring-vs-whoop-uk", "fitness-tracker-deals-uk", "whoop-deals-uk"]),
 "ring-indoor-camera-deals-uk": ("Ring Indoor Camera deals", ["ring-camera-deals-uk", "ring-vs-blink-uk", "home-security-deals-uk", "ring-doorbell-black-friday-deals-2026"]),
 "apple-watch-series-12-deals-uk": ("Apple Watch Series 12 deals", ["apple-watch-deals-uk", "apple-watch-series-11-vs-series-12-uk", "apple-watch-series-11-deals-uk"]),
 "echo-show-11-deals-uk": ("Echo Show 11 deals", ["echo-show-deals-uk", "which-echo-show-to-buy-uk", "amazon-echo-deals-uk"]),
 "kitchenaid-artisan-stand-mixer-deals-uk": ("KitchenAid Artisan deals", ["kitchenaid-deals-uk", "kitchenaid-black-friday-deals-2026"]),
 "nespresso-vertuo-pop-deals-uk": ("Vertuo Pop deals", ["nespresso-deals-uk", "nespresso-vertuo-pop-vs-next-uk", "nespresso-machine-deals-uk"]),
}
def save(s, p): json.dump(p, open(f"content/posts/guide-{s}.json", "w"), indent=2, ensure_ascii=False)
def load(s): return json.load(open(f"content/posts/guide-{s}.json"))
def cards(picks): return [{"name": n, "retailer": "Amazon", "price": price(a), "url": A(a), "verdict": v, "verdictLevel": l, "note": f"{note} {NOTE}"} for (n, a, v, l, note) in picks]

# ---------- lander refresh 1: Pokémon TCG (#4 ChatGPT lander; slug never changes) ----------
p = load("pokemon-tcg-black-friday-deals-2026"); old = p["body"]
picks = [("Pokémon TCG: 30th Celebration Elite Trainer Box", "B0H8SV3WJ8", "Best Elite Trainer Box", "great", "£5 under the £49.99 RRP. Ignore listings at £130+ from other sellers."),
 ("Pokémon TCG: Mega Evolution Ascended Heroes Elite Trainer Box", "B0G3CY83L5", "Cheapest ETB", "great", "Under RRP on Amazon."),
 ("Pokémon TCG: Mega Evolution Delta Reign Booster Bundle (6 packs)", "B0HG3RVZLW", "Newest set, best per pack", "great", "Six packs for about £4 each."),
 ("Pokémon TCG: Mega Moonlit Tin (Mega Gengar ex)", "B0GWK631XY", "Best stocking filler", "good", "Four packs and a foil promo card."),
 ("Pokémon TCG: Mega Moonlit Tin (Mega Clefable ex)", "B0GWKCLH6G", "Second tin", "good", "Same tin, different promo card."),
 ("Pokémon TCG: Prismatic Evolutions Booster Bundle (6 packs)", "B0DN98RVZM", "Collectors' favourite", "good", "The Eevee set, back near RRP."),
 ("Pokémon TCG: Prismatic Evolutions Elite Trainer Box", "B0DLPL7LC5", "Eevee ETB", "good", "Now at £44.99 on Amazon."),
 ("Pokémon TCG Battle Academy (3 decks)", "B09S3ZC9QH", "Best for learning to play", "good", "Three decks and a play mat."),
 ("Pokémon Winking Pikachu 8-inch plush", "B085ZDVKBL", "For younger fans", "good", "A soft toy, not cards.")]
p.update(updated="2026-12-18",
 title="Pokémon TCG deals UK: Elite Trainer Boxes, tins and booster bundles at RRP",
 seoTitle="Pokémon TCG Deals UK Today: ETBs {{p:B0H8SV3WJ8}}, Tins {{p:B0GWK631XY}}",
 description="Pokémon TCG deals in the UK today: Elite Trainer Boxes, booster bundles and tins at or under RRP on Amazon, checked every morning, plus what to avoid.",
 intro=(f"**Short answer (checked {{{{checked}}}}): the best Pokémon TCG deal on Amazon UK today is the 30th Celebration Elite Trainer Box at {P('B0H8SV3WJ8')}, £5 under the £49.99 RRP. "
        f"For the newest set, the Delta Reign Booster Bundle is {P('B0HG3RVZLW')} (six packs), and the Mega Moonlit Tins are {P('B0GWK631XY')} with four packs.**\n\n"
        "Every price is Amazon's own and refreshes each morning. Skip marketplace listings for the same boxes at two or three times RRP."),
 deals=cards(picks))
s = old.index("## The current sets and their UK RRPs"); e = old.index("## Pokémon TCG Christmas FAQs"); see = old[old.rindex("See also:"):]
p["body"] = ("## Which to buy\n\n" + "\n".join(f"- **{v}:** {n} ({P(a)})." for (n, a, v, l, note) in picks) +
 "\n\n## Prices to avoid today\n\nSome listings are well over RRP: a second 30th Celebration Elite Trainer Box listing is " + P("B0H78BB9TY") +
 ", and the Chaos Rising Booster Bundle is " + P("B0HV7S4J8R") + " against a usual £24.99 RRP. Wait for stock at RRP rather than paying that.\n\n" + old[s:e] +
 "## Pokémon TCG FAQs\n\n"
 f"### What is the best Pokémon TCG deal right now?\n\nThe 30th Celebration Elite Trainer Box at {P('B0H8SV3WJ8')} on Amazon, under the £49.99 RRP. Our daily checks have it {R('B0H8SV3WJ8')}.\n\n"
 f"### What's the best Pokémon product to buy for a child?\n\nBattle Academy ({P('B09S3ZC9QH')}) if they want to learn to play; a Mega Moonlit Tin ({P('B0GWK631XY')}) if they just love opening packs.\n\n"
 "### What's a good price for a Pokémon Elite Trainer Box in the UK?\n\n£49.99 is the RRP, so anything at £44.99–£49.99 from Amazon, Smyths or Argos is good. Don't pay £60+ unless the set has long sold out.\n\n"
 "### Will Pokémon cards be cheaper in the Boxing Day sales?\n\nNew sets almost never drop below RRP. Older tins and collection boxes are the ones that get cut, so buy new-set boxes when you see them at RRP.\n\n"
 "### Is a booster bundle or an ETB better value?\n\nA booster bundle gives six packs for about £24; an ETB gives nine packs plus sleeves, dice and a storage box for about £45. For pure packs, the bundle is cheaper per pack.\n\n" + see)
save("pokemon-tcg-black-friday-deals-2026", p)

# ---------- lander refresh 2: PS5 (#6 ChatGPT lander; slug never changes) ----------
p = load("ps5-black-friday-deals-2026"); old = p["body"]
picks = [("Grand Theft Auto VI (PS5, code in box)", "B0H25M1QJS", "The big new game", "great", "The box holds a download code, not a disc."),
 ("Call of Duty: Black Ops 7 (PS5)", "B0FN4BNPVL", "Cheapest big game", "great", "Well under launch price."),
 ("Hollow Knight: Silksong (PS5)", "B0H33WLVPS", "Best value game", "good", "Boxed copy."),
 ("Minecraft (PS5, disc)", "B0DCPC2N86", "Younger gamers", "good", "Disc version, needs a disc drive."),
 ("Astro Bot (PS5)", "B0D6BZ7HHW", "Best family game", "good", "Game of the Year 2024."),
 ("PlayStation DualSense controller, Cosmic Red", "B094WRT8PD", "Cheapest controller", "great", "£44.99 at its lowest this month."),
 ("PlayStation Store gift card £20", "B00GUXZUSS", "Safe gift", "good", "Code by email; works on any PS5."),
 ("PS5 controller charging station", "B08S3FMVV7", "Stocking filler", "good", "Charges two controllers."),
 ("PlayStation Portal Remote Player, White", "B0CJJCZMKJ", "Big gift for a PS5 owner", "good", "Plays your PS5 over Wi-Fi.")]
p.update(updated="2026-12-18",
 title="PS5 deals UK today: games, controllers and console stock",
 seoTitle="PS5 Deals UK Today: GTA 6 {{p:B0H25M1QJS}}, Controllers {{p:B094WRT8PD}}",
 description="PS5 deals in the UK today: GTA 6, Black Ops 7, DualSense controllers and PlayStation Portal at Amazon prices checked every morning, plus where consoles are in stock.",
 intro=(f"**Short answer (checked {{{{checked}}}}): the best PS5 deals on Amazon UK today are games and controllers. GTA 6 is {P('B0H25M1QJS')} (code in the box), Call of Duty: Black Ops 7 is {P('B0FN4BNPVL')} "
        f"and a DualSense controller is {P('B094WRT8PD')}. Consoles only appear in small drops at other shops: see our [PS5 stock page](/guides/ps5-stock-uk/).**\n\nAmazon prices on each card refresh every morning."),
 deals=cards(picks))
s = old.index("## What to buy\n"); e = old.index("### What is the best PS5 deal in the UK right now?"); see = old[old.rindex("See also:"):]
p["body"] = ("## Which to buy\n\n" + "\n".join(f"- **{v}:** {n} ({P(a)})." for (n, a, v, l, note) in picks) + "\n\n" + old[s:e] +
 f"### What is the best PS5 deal in the UK right now?\n\nCall of Duty: Black Ops 7 at {P('B0FN4BNPVL')} is the biggest saving on a big game; GTA 6 at {P('B0H25M1QJS')} is the one most people want. Our daily checks have GTA 6 {R('B0H25M1QJS')}.\n\n"
 "### Is GTA 6 on PS5 a disc?\n\nNo. The boxed PS5 edition contains a download code, so it works on the Digital Edition too, but you'll need space and a download.\n\n"
 f"### What is the cheapest PS5 controller?\n\nThe DualSense in Cosmic Red at {P('B094WRT8PD')} today; Midnight Black is {P('B094WLFGD3')}. Our daily checks have the Cosmic Red {R('B094WRT8PD')}.\n\n"
 "### Where can I buy a PS5 console in the UK?\n\nTry Argos and Smyths for local stock, then PlayStation Direct, Currys, EE and Amazon. Our [PS5 stock page](/guides/ps5-stock-uk/) shows when each last had consoles. Avoid marketplace sellers charging well over RRP.\n\n"
 "### Will PS5 games be cheaper on Boxing Day?\n\nGames and controllers are the things most often cut in the Boxing Day and January sales; consoles rarely are while stock is short.\n\n" + see)
save("ps5-black-friday-deals-2026", p)

n = 0
for slug, (text, parents) in PARENT.items():
    for h in parents:
        q = load(h); b = q.get("body", "")
        if f"/guides/{slug}/" in b: continue
        m = list(re.finditer(r"See also: (.*)$", b, re.M)); link = f"[{text}](/guides/{slug}/)"
        if m:
            x = m[-1]; line = x.group(1).rstrip()
            b = b[:x.start(1)] + (line[:-1] if line.endswith(".") else line) + f", {link}." + b[x.end(1):]
        else: b = b.rstrip() + f"\n\nSee also: {link}."
        q["body"] = b; save(h, q); n += 1
print(len(NEW), "pages:", " ".join(NEW)); print("links:", n)
