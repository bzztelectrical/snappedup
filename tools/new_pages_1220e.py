# 20 Dec 2026 evening growth run: 7 model-level "<model> deals UK" pages the family generator can't group,
# plus refreshes of 2 ChatGPT landers. Prices: data/amz-prices.json dated 19-20 Dec only.
import json, re
D = json.load(open("data/amz-prices.json"))
BY = {}
for v in D.values():
    a = v.get("asin")
    if a and (a not in BY or v["at"] > BY[a]["at"]): BY[a] = v
def price(a):
    v = BY[a]; assert v["at"][:10] >= "2026-12-19", (a, v["at"]); assert not re.search(r"renewed|refurb|\(Re", v["title"], re.I), a
    return v["p"]
NOTE = "Amazon price refreshed every morning."
A = lambda a: f"https://www.amazon.co.uk/dp/{a}"
P = lambda a: "{{p:" + a + "}}"
NEW = []
def page(slug, title, seo, desc, short, picks, faqs, see, tags, extra=""):
    ds = [{"name": n, "retailer": "Amazon", "price": price(a), "url": A(a), "verdict": v, "verdictLevel": l, "note": f"{note} {NOTE}"} for (n, a, v, l, note) in picks]
    buy = [f"**{v}:** {n} ({P(a)})." for (n, a, v, l, note) in picks]
    body = "## Which to buy\n\n" + "\n".join(f"- {b}" for b in buy) + "\n\n" + "\n\n".join(f"### {q}\n\n{a}" for q, a in faqs) + (f"\n\n{extra}" if extra else "") + "\n\nSee also: " + ", ".join(f"[{t}](/guides/{s}/)" for t, s in see) + "."
    p = {"type": "guide", "date": "2026-12-20", "updated": "2026-12-20", "slug": slug, "tags": list(tags), "title": title, "seoTitle": seo, "description": desc,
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
def save(s, p): json.dump(p, open(f"content/posts/guide-{s}.json", "w"), indent=2, ensure_ascii=False)
def load(s): return json.load(open(f"content/posts/guide-{s}.json"))
LINKS = 0
def link(parent, slug, text):
    """Append [text](/guides/slug/) to the parent's last 'See also' line (or add one)."""
    global LINKS
    p = load(parent); b = p["body"]
    if f"/guides/{slug}/" in b: return
    m = list(re.finditer(r"See also: (.*)$", b, re.M)); l = f"[{text}](/guides/{slug}/)"
    if m:
        x = m[-1]; line = x.group(1).rstrip()
        b = b[:x.start(1)] + (line[:-1] if line.endswith(".") else line) + f", {l}." + b[x.end(1):]
    else: b = b.rstrip() + f"\n\nSee also: {l}."
    p["body"] = b; save(parent, p); LINKS += 1

GAME = ("gaming",)
# ---------- 1. Mario Kart World (Switch 2's best seller; download code works on Christmas Day) ----------
deals("mario-kart-world-deals-uk", "Mario Kart World", "B0F3ND1QBB",
 [("Mario Kart World (Switch 2, game card)", "B0F3ND1QBB", "Physical copy", "great", "The boxed game card: lend it, resell it or wrap it."),
  ("Mario Kart World (Switch 2, download code)", "B0F9C71XMY", "Instant download", "great", "Code is emailed and appears in Your Games & Software Library, so it works for a Christmas Day Switch 2."),
  ("Nintendo Switch 2 + Mario Kart World bundle", "B0HLP9TSYK", "Need the console too", "good", "Console with the game included.")],
 f"Mario Kart World is {P('B0F3ND1QBB')} on Amazon UK as a Switch 2 game card and {P('B0F9C71XMY')} as a download code. If you need the console as well, the Switch 2 + Mario Kart World bundle is {P('B0HLP9TSYK')}.",
 [("How much is Mario Kart World in the UK?", f"{P('B0F3ND1QBB')} for the game card and {P('B0F9C71XMY')} for the download code on Amazon UK (checked {{{{checked}}}}). Our daily checks have the game card at {R('B0F3ND1QBB')}."),
  ("Is Mario Kart World worth it?", "It's the Switch 2's biggest launch game: 24-player races, an open world to drive between tracks and Knockout Tour. If you own a Switch 2 and play with family or friends, it's the first game to buy."),
  ("Does Mario Kart World work on the original Switch?", "No. It's a Nintendo Switch 2 exclusive, so it won't run on a Switch, Switch Lite or Switch OLED."),
  ("Is the bundle cheaper than buying separately?", f"Compare the bundle ({P('B0HLP9TSYK')}) with our Switch 2 console page: the bundle usually saves money against a console plus the game at {P('B0F3ND1QBB')}."),
  ("Do I need Nintendo Switch Online for Mario Kart World?", "Only for online races. Single player, local multiplayer and split-screen work without a membership.")],
 [("Nintendo Switch 2 games deals", "nintendo-switch-2-games-deals-uk"), ("Switch 2 Mario Kart bundle", "nintendo-switch-2-mario-kart-bundle-deals-uk"), ("Nintendo Switch Online deals", "nintendo-switch-online-deals-uk"), ("Switch 2 controller deals", "nintendo-switch-2-controller-deals-uk")], tags=GAME)

# ---------- 2. Astro Bot (PS5 game of the year 2024; still a top PS5 gift) ----------
deals("astro-bot-deals-uk", "Astro Bot", "B0D67G5Y6T",
 [("Astro Bot (PS5)", "B0D67G5Y6T", "Best price", "great", "The PS5 game, boxed disc."),
  ("Funko Pop! Games: Astro Bot", "B08HH5V55W", "Stocking filler", "good", "Vinyl figure for Astro Bot fans.")],
 f"Astro Bot for PS5 is {P('B0D67G5Y6T')} on Amazon UK today. A Funko Pop! Astro Bot figure is {P('B08HH5V55W')} if you want a stocking filler to go with it.",
 [("How much is Astro Bot on PS5 in the UK?", f"{P('B0D67G5Y6T')} on Amazon UK (checked {{{{checked}}}}). Our daily checks have it at {R('B0D67G5Y6T')}."),
  ("Is Astro Bot worth it?", "Yes. It won Game of the Year at The Game Awards 2024 and is one of the best uses of the DualSense controller. It suits children and adults, with no online play needed."),
  ("Is Astro Bot suitable for kids?", "Yes, it's rated PEGI 7 and is a colourful platformer that younger players can enjoy, with harder optional levels for experienced players."),
  ("Will Astro Bot be cheaper in the Boxing Day sales?", f"Possibly a little, but PlayStation games often see their deepest cuts in PlayStation's own January sale. Our price page for it shows the lowest price we've tracked ({R('B0D67G5Y6T')}).")],
 [("PS5 games deals", "ps5-games-deals-uk"), ("PS5 deals", "ps5-black-friday-deals-2026"), ("gifts for gamers", "gifts-for-gamers-uk"), ("PS5 DualSense controller deals", "dualsense-controller-deals-uk")], tags=GAME)

# ---------- 3. Sennheiser Momentum 4 ----------
deals("sennheiser-momentum-4-deals-uk", "Sennheiser Momentum 4", "B0CQ56P6W5",
 [("Sennheiser Momentum 4 Wireless (cheapest listing today)", "B0CQ56P6W5", "Cheapest Momentum 4", "great", "Colour varies by listing: check before you pay."),
  ("Sennheiser Momentum 4 Wireless (other colour listing)", "B0CCRZPKR1", "Other colour", "good", "Same headphones, different colour."),
 ],
 f"the Sennheiser Momentum 4 Wireless is {P('B0CQ56P6W5')} on Amazon UK for the cheapest colour today; the other listing is {P('B0CCRZPKR1')}. Its 60-hour battery is the longest of the big noise-cancelling headphones.",
 [("What is the cheapest Sennheiser Momentum 4 in the UK today?", f"{P('B0CQ56P6W5')} on Amazon UK (checked {{{{checked}}}}). Our daily checks: {R('B0CQ56P6W5')}."),
  ("Is the Sennheiser Momentum 4 worth it?", "If you want long battery life and a warm, detailed sound, yes: around 60 hours per charge, good noise cancelling and a customisable EQ in Sennheiser's app. Sony's WH-1000XM5 and XM6 cancel noise slightly better."),
  ("Sennheiser Momentum 4 or Sony WH-1000XM5?", "Momentum 4 for battery life and sound; Sony XM5 for noise cancelling, call quality and a lighter fit. Compare today's Sony prices on our Sony WH-1000XM page."),
  ("Will the Momentum 4 be cheaper on Boxing Day?", f"It often drops in Amazon's Boxing Day and January sales. Each listing's price page shows the lowest price we've tracked, so you can see if today's price is a real deal.")],
 [("noise-cancelling headphones deals", "noise-cancelling-headphones-deals-uk"), ("Sony WH-1000XM deals", "sony-wh-1000xm-deals-uk"), ("Boxing Day headphones deals", "boxing-day-headphones-deals-uk"), ("Bose headphones deals", "bose-headphones-deals-uk")])

# ---------- 4. Bose SoundLink Max ----------
deals("bose-soundlink-max-deals-uk", "Bose SoundLink Max", "B0D1CSN1QR",
 [("Bose SoundLink Max", "B0D1CSN1QR", "Big Bose speaker", "great", "IP67, about 20 hours of battery, removable rope handle."),
  ("Bose SoundLink Flex (2nd Gen)", "B0D6WD2QSQ", "Smaller, cheaper Bose", "good", "Pocketable IP67 speaker for one room or the garden."),
  ("JBL Flip 7", "B0DXKMYW24", "Cheaper alternative", "good", "Rival pick at a lower price.")],
 f"the Bose SoundLink Max is {P('B0D1CSN1QR')} on Amazon UK today. If that's more speaker than you need, the SoundLink Flex (2nd Gen) is {P('B0D6WD2QSQ')} and the JBL Flip 7 is {P('B0DXKMYW24')}.",
 [("How much is the Bose SoundLink Max in the UK?", f"{P('B0D1CSN1QR')} on Amazon UK (checked {{{{checked}}}}). Our daily checks have it at {R('B0D1CSN1QR')}."),
  ("Is the Bose SoundLink Max worth it?", "Yes if you want one portable speaker loud enough for a room or a party: deep bass, IP67 water and dust resistance and around 20 hours of battery. For a bag or a bike, the smaller Flex is easier to carry."),
  ("Bose SoundLink Max or SoundLink Flex?", f"The Max ({P('B0D1CSN1QR')}) is much louder with fuller bass; the Flex ({P('B0D6WD2QSQ')}) is a fraction of the size and price. Both pair together in the Bose app."),
  ("Will the SoundLink Max be cheaper in the January sales?", "Bose speakers often drop in Boxing Day and January sales. The price page linked from the card shows the lowest price we've tracked.")],
 [("Bose SoundLink Flex deals", "bose-soundlink-flex-deals-uk"), ("Bose deals", "bose-deals-uk"), ("Bluetooth speaker deals", "bluetooth-speaker-deals-uk"), ("JBL Flip 7 deals", "jbl-flip-7-deals-uk")])

# ---------- 5. Beats Pill ----------
deals("beats-pill-deals-uk", "Beats Pill", "B0D4XTCY6L",
 [("Beats Pill (2024)", "B0D4XTCY6L", "Best price", "great", "IP67, up to 24 hours of battery, USB-C audio, works with iPhone and Android."),
  ("JBL Flip 7", "B0DXKMYW24", "Rival pick", "good", "JBL's equivalent rugged speaker."),
  ("Bose SoundLink Flex (2nd Gen)", "B0D6WD2QSQ", "Rival pick", "good", "Bose's equivalent rugged speaker.")],
 f"the Beats Pill is {P('B0D4XTCY6L')} on Amazon UK today. Its closest rivals are the JBL Flip 7 at {P('B0DXKMYW24')} and the Bose SoundLink Flex (2nd Gen) at {P('B0D6WD2QSQ')}.",
 [("How much is the Beats Pill in the UK?", f"{P('B0D4XTCY6L')} on Amazon UK (checked {{{{checked}}}}). Our daily checks have it at {R('B0D4XTCY6L')}."),
  ("Is the Beats Pill worth it?", "Yes for iPhone users especially: one-tap pairing, Find My support, up to 24 hours of battery and IP67 protection. It also works with Android through the Beats app."),
  ("Beats Pill or JBL Flip 7?", f"Similar size and toughness. The Pill ({P('B0D4XTCY6L')}) suits iPhone owners and can play audio over USB-C; the Flip 7 ({P('B0DXKMYW24')}) has JBL's app, EQ and Auracast to link more JBL speakers."),
  ("Will the Beats Pill be cheaper in the sales?", "Beats products often drop in Amazon's Boxing Day and January sales; the price page linked from the card shows the lowest price we've tracked.")],
 [("Beats deals", "beats-deals-uk"), ("Bluetooth speaker deals", "bluetooth-speaker-deals-uk"), ("JBL Flip 7 deals", "jbl-flip-7-deals-uk"), ("Apple deals", "apple-deals-uk")])

# ---------- 6. Hogwarts Legacy ----------
deals("hogwarts-legacy-deals-uk", "Hogwarts Legacy", "B0B9YQB919",
 [("Hogwarts Legacy (PS5)", "B0B9YQB919", "Cheapest", "great", "PS5 disc."),
  ("Hogwarts Legacy (Nintendo Switch, code in a box)", "B0HCN7M8T6", "Switch version", "good", "Original Switch edition; the box contains a download code, not a game card.")],
 f"Hogwarts Legacy for PS5 is {P('B0B9YQB919')} on Amazon UK today, one of the cheapest big PS5 games right now. The original Nintendo Switch version (code in a box) is {P('B0HCN7M8T6')}.",
 [("How much is Hogwarts Legacy in the UK?", f"{P('B0B9YQB919')} on PS5 and {P('B0HCN7M8T6')} on Switch at Amazon UK (checked {{{{checked}}}}). Our checks have the PS5 copy at {R('B0B9YQB919')}."),
  ("Is Hogwarts Legacy worth it?", "At this price, yes: a large open-world Wizarding World adventure with 30-plus hours of story and plenty to explore. It's rated PEGI 16."),
  ("Is there a Switch 2 edition of Hogwarts Legacy?", "Yes, but the Switch 2 listings we found on Amazon UK were imported stock, so we've left them out. The original Switch version plays on Switch 2 too."),
  ("Is Hogwarts Legacy suitable for kids?", "It's rated PEGI 16 for fantasy violence. Many parents are fine with it for younger teens, but check the rating before buying for under-16s.")],
 [("PS5 games deals", "ps5-games-deals-uk"), ("LEGO Harry Potter deals", "lego-harry-potter-deals-uk"), ("gifts for gamers", "gifts-for-gamers-uk"), ("Nintendo Switch 2 games deals", "nintendo-switch-2-games-deals-uk")], tags=GAME)

# ---------- 7. Pokémon Legends: Z-A ----------
deals("pokemon-legends-z-a-deals-uk", "Pokémon Legends: Z-A", "B0FBMC37JM",
 [("Pokémon Legends: Z-A (Nintendo Switch 2 Edition)", "B0FBMC37JM", "Best for Switch 2", "great", "Switch 2 Edition with sharper graphics and a higher frame rate."),
  ("Pokémon Legends: Arceus (Nintendo Switch)", "B096VYT8X6", "The previous Legends game", "good", "Plays on Switch and Switch 2.")],
 f"Pokémon Legends: Z-A Nintendo Switch 2 Edition is {P('B0FBMC37JM')} on Amazon UK today. The previous game, Pokémon Legends: Arceus, is {P('B096VYT8X6')}.",
 [("How much is Pokémon Legends: Z-A in the UK?", f"{P('B0FBMC37JM')} for the Nintendo Switch 2 Edition on Amazon UK (checked {{{{checked}}}}). Our daily checks: {R('B0FBMC37JM')}."),
  ("Is Pokémon Legends: Z-A worth it?", "For Pokémon fans, yes: real-time battles set in Lumiose City, Mega Evolutions back, and a much smoother experience on Switch 2. It's rated PEGI 7."),
  ("Does Pokémon Legends: Z-A work on the original Switch?", "The standard edition does; the Switch 2 Edition listed here needs a Switch 2. Check the box before buying for an original Switch."),
  ("Should I buy Legends: Arceus first?", f"No need: Z-A has its own story. Arceus ({P('B096VYT8X6')}) is a good second game if they love it.")],
 [("Pokémon gifts", "pokemon-gifts-uk"), ("Nintendo Switch 2 games deals", "nintendo-switch-2-games-deals-uk"), ("Pokémon TCG deals", "pokemon-tcg-black-friday-deals-2026"), ("Boxing Day Pokémon deals", "boxing-day-pokemon-deals-uk")], tags=GAME)

# ---------- parent links ----------
for parent, slug, text in [
 ("nintendo-switch-2-games-deals-uk", "mario-kart-world-deals-uk", "Mario Kart World deals"),
 ("nintendo-switch-2-mario-kart-bundle-deals-uk", "mario-kart-world-deals-uk", "Mario Kart World deals"),
 ("nintendo-switch-2-black-friday-deals-2026", "mario-kart-world-deals-uk", "Mario Kart World deals"),
 ("nintendo-switch-2-games-deals-uk", "pokemon-legends-z-a-deals-uk", "Pokémon Legends: Z-A deals"),
 ("pokemon-gifts-uk", "pokemon-legends-z-a-deals-uk", "Pokémon Legends: Z-A deals"),
 ("ps5-games-deals-uk", "astro-bot-deals-uk", "Astro Bot deals"),
 ("ps5-black-friday-deals-2026", "astro-bot-deals-uk", "Astro Bot deals"),
 ("ps5-games-deals-uk", "hogwarts-legacy-deals-uk", "Hogwarts Legacy deals"),
 ("lego-harry-potter-deals-uk", "hogwarts-legacy-deals-uk", "Hogwarts Legacy deals"),
 ("noise-cancelling-headphones-deals-uk", "sennheiser-momentum-4-deals-uk", "Sennheiser Momentum 4 deals"),
 ("sony-wh-1000xm-deals-uk", "sennheiser-momentum-4-deals-uk", "Sennheiser Momentum 4 deals"),
 ("boxing-day-headphones-deals-uk", "sennheiser-momentum-4-deals-uk", "Sennheiser Momentum 4 deals"),
 ("bose-deals-uk", "bose-soundlink-max-deals-uk", "Bose SoundLink Max deals"),
 ("bose-soundlink-flex-deals-uk", "bose-soundlink-max-deals-uk", "Bose SoundLink Max deals"),
 ("bluetooth-speaker-deals-uk", "bose-soundlink-max-deals-uk", "Bose SoundLink Max deals"),
 ("beats-deals-uk", "beats-pill-deals-uk", "Beats Pill deals"),
 ("bluetooth-speaker-deals-uk", "beats-pill-deals-uk", "Beats Pill deals"),
 ("jbl-flip-7-deals-uk", "beats-pill-deals-uk", "Beats Pill deals"),
]: link(parent, slug, text)
print("new:", NEW, "links:", LINKS)

# ---------- ChatGPT queue refreshes (slugs unchanged) ----------
# ipad-deals-uk (#1 ChatGPT lander): drop the Renewed mini card (rule: no Renewed), new short answer with today's movement, ChatGPT-worded FAQs.
p = load("ipad-deals-uk")
for a in ["B0DZ77X9FQ", "B0GQVR53CK", "B0GQVJMTYD", "B0GQVH75X6", "B0CL7DZXB2", "B0FWD7HHW5"]: price(a)
p["deals"] = [d for d in p["deals"] if "B0FH2X4BHH" not in d["url"]]
for d in p["deals"]:
    a = d["url"].rsplit("/", 1)[-1]; d["price"] = price(a)
p["intro"] = ("**Short answer (checked {{checked}}): the best iPad deal for most people on Amazon UK is the 11-inch iPad (A16, 128GB) at {{p:B0DZ77X9FQ}}, against £429 at Apple. "
              "For drawing or laptop-style work, the iPad Air 11-inch (M4, 128GB) is {{p:B0GQVR53CK}}, £80 under Apple's £749. The basic iPad was £409.97 on 16–17 December and is now {{p:B0DZ77X9FQ}}, so prices are moving: check the card before you buy.**\n\n"
              "For streaming, homework and browsing, buy the iPad. Buy the Air if you'll draw with the Apple Pencil Pro, type on it all day or want it to stay fast for longer. Got an Amazon gift card for Christmas? It works on every iPad here.")
b = p["body"]
b = b.replace("- **iPad mini:** for reading and travel. The current model is the A20 Pro version, from £699 at Apple. The older A17 Pro mini is mostly refurbished now.",
              "- **iPad mini:** for reading and travel. The current model is the A20 Pro version, from £699 at Apple. We don't list the older A17 Pro mini here because most Amazon listings for it are refurbished or third-party sellers.")
old_faq = b[b.index("## iPad FAQs"):b.index("More: [iPad vs iPad mini]")]
new_faq = ("## iPad FAQs\n\n"
 "### What is the best iPad deal right now?\n\nThe 11-inch iPad (A16, 128GB) at {{p:B0DZ77X9FQ}} on Amazon UK (checked {{checked}}). It's the cheapest new iPad we track and £10 or more under Apple's £429. The Air 11-inch (M4) at {{p:B0GQVR53CK}} is the best saving in pounds.\n\n"
 "### What is the cheapest iPad in the UK today?\n\nThe iPad 11-inch (A16, 128GB) at {{p:B0DZ77X9FQ}} on Amazon. Refurbished models cost less but come with a shorter guarantee, so we leave them out.\n\n"
 "### Is the iPad Air worth it over the basic iPad?\n\nOnly if you'll use the Apple Pencil Pro, a Magic Keyboard or Apple Intelligence features every day. The M4 Air is much faster and works with the Pencil Pro; the A16 iPad works with the cheaper Apple Pencil (USB-C) at {{p:B0CL7DZXB2}}.\n\n"
 "### Which iPad should I buy for a child?\n\nThe basic 11-inch iPad (A16) with 128GB and a tough case. It handles games, homework and video calls, and Screen Time lets you set limits. See our [best iPad for kids](/guides/ipad-for-kids-uk/) guide.\n\n"
 "### Will iPads be cheaper in the Boxing Day or January sales?\n\nA little, perhaps. Amazon's price for the basic iPad has been {{range:B0DZ77X9FQ}} on our checks. A big cut is unlikely since Apple raised UK prices in June 2026.\n\n"
 "### How much storage do I need on an iPad?\n\n128GB is enough if you mostly stream. Go for 256GB if you download films for trips or play large games: the Air 11-inch 256GB is {{p:B0GQVJMTYD}}.\n\n"
 "### Do students get money off an iPad?\n\nApple has education prices for students and teachers all year, so compare them with Amazon's price. [Prime Student](/guides/prime-student-uk/) gives six months of free delivery.\n\n")
b = b.replace(old_faq, new_faq)
p["body"] = b; p["updated"] = "2026-12-20"
p["seoTitle"] = "iPad Deals UK Today: iPad {{p:B0DZ77X9FQ}}, iPad Air M4 {{p:B0GQVR53CK}} (Checked {{checked}})"
save("ipad-deals-uk", p)

# meta-quest-3s-deals-uk: body had hard-coded £319 / £409.99 (now £286.99 / £359.99); live tokens, Elite Strap card, ChatGPT-worded FAQs, title without "Christmas".
for a in ["B09MJRCXHN", "B0CD15C641"]: price(a)  # 256GB B09MJSXLQ1: last ASIN reading 18 Dec (19 Dec via a query), so no card; quoted as a dated figure
p = load("meta-quest-3s-deals-uk")
p["title"] = "Meta Quest 3S deals UK: today's price and which to buy"
p["deals"] = [
 {"name": "Meta Quest 3S 128GB VR headset (Resident Evil 4 included)", "retailer": "Amazon", "price": price("B09MJRCXHN"), "url": A("B09MJRCXHN"), "verdict": "Best value VR", "verdictLevel": "great", "note": f"£286.99 on every check since 14 December. {NOTE}"},
 {"name": "Meta Quest Elite Strap (Quest 3 and 3S)", "retailer": "Amazon", "price": price("B0CD15C641"), "url": A("B0CD15C641"), "verdict": "Best add-on", "verdictLevel": "good", "note": f"Official strap: much more comfortable than the standard one for long sessions. {NOTE}"}]
p["description"] = "Meta Quest 3S price on Amazon UK, checked {{checked}}: 128GB {{p:B09MJRCXHN}} with Resident Evil 4 included, plus the 256GB and the best add-on."
p["intro"] = ("**Short answer (checked {{checked}}): the Meta Quest 3S 128GB is {{p:B09MJRCXHN}} on Amazon UK with Resident Evil 4 included, and the 256GB was £359.99 at our 19 December check. "
              "The 128GB has held at £286.99 since 14 December, the lowest we've tracked, so it's a fair time to buy.**\n\nAmazon prices on each card refresh every morning.")
p["body"] = ("## Which to buy\n\n"
 "- **Most people:** Quest 3S 128GB, {{p:B09MJRCXHN}}. Room for around a dozen big games, and you can delete and re-download any time.\n"
 "- **Lots of games or videos:** Quest 3S 256GB, £359.99 at our 19 December check ([Amazon listing](https://www.amazon.co.uk/dp/B09MJSXLQ1?tag=snappedup-21)).\n"
 "- **Add-on worth buying:** the Elite Strap, {{p:B0CD15C641}}, for comfort in longer sessions.\n\n"
 "## What the Quest 3S has cost on Amazon\n\nFrom our own daily checks:\n\n- **128GB:** {{range:B09MJRCXHN}}.\n- **256GB:** £359.99 on every check from 13 to 19 December.\n\n"
 "Ignore 256GB listings far above Meta's price (we've seen one at over £600): they're marketplace sellers, not Amazon.\n\n"
 "## Meta Quest 3S FAQs\n\n"
 "### What is the best Meta Quest 3S deal right now?\n\nThe 128GB at {{p:B09MJRCXHN}} on Amazon UK (checked {{checked}}), with Resident Evil 4 included. That's the lowest price on our daily checks: {{range:B09MJRCXHN}}.\n\n"
 "### Is the Meta Quest 3S worth it?\n\nYes for most people new to VR: it runs the same games as the Quest 3, with full-colour mixed reality, for much less. The Quest 3 has sharper lenses and a better screen, but costs a lot more.\n\n"
 "### Meta Quest 3S 128GB or 256GB?\n\n128GB unless you know you'll keep many big games installed at once. Games can be deleted and re-downloaded free, so most people never fill 128GB.\n\n"
 "### Is the Meta Quest 3S good for kids?\n\nMeta says 10+, with parent-managed accounts for under-13s. Many games are rated 12 or 16, so check before buying.\n\n"
 "### Do you need a PC or console for the Quest 3S?\n\nNo. It's standalone; you only need a phone with the Meta Horizon app to set it up.\n\n"
 "### Will the Quest 3S be cheaper in the Boxing Day sale?\n\nPossibly a little, but it has already sat at {{p:B09MJRCXHN}} for a week, the lowest we've tracked. If you'd rather wait, our [Boxing Day Meta Quest deals](/guides/boxing-day-meta-quest-deals-uk/) page tracks it.\n\n"
 "See also: [Meta Quest 3S accessories](/guides/meta-quest-3s-accessories-uk/), [gifts for gamers](/guides/gifts-for-gamers-uk/), [PS5 deals](/guides/ps5-black-friday-deals-2026/), [Ray-Ban Meta deals](/guides/ray-ban-meta-deals-uk/), [Boxing Day Meta Quest deals](/guides/boxing-day-meta-quest-deals-uk/), [tech gifts under £50](/guides/tech-gifts-under-50-uk/).")
p["updated"] = "2026-12-20"
save("meta-quest-3s-deals-uk", p)
print("refreshed: ipad-deals-uk, meta-quest-3s-deals-uk")
