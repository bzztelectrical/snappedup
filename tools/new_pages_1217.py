# 17 Dec 2026 morning (generator copied from 1216): 5 evergreen pages around today's top landers
# (ipad-deals, airpods, best-pokemon-packs, airtag-deals, tech-gifts-under-50) + Google autocomplete
# ("airtag holder/wallet/keychain/battery", "ipad for kids", "pokemon card sleeves/binder", "tech gifts under 30/100").
# Card prices: data/amz-prices.json dated 16-17 Dec, plus today's /api/amz results (API below). Text uses live {{p:ASIN}} tokens.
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


API = {  # /api/amz results 17 Dec 2026 (one item per q; Echo Pop £72.90 and a Refurbished Echo Show rejected)
 "B093333693": (6.99, "Belkin Apple AirTag Holder with Key Ring"),
 "B0F9FGVMMH": (7.59, "AirTag Dog Collar Holder 2 pack"),
 "B0B2JWK17V": (4.99, "AirTag Bike Mount Holder with Anti-Theft Screws"),
 "B0FZYJCNX2": (12.99, "Leather AirTag Keyring Holder"),
 "B0BLBDC1F2": (3.82, "100 Penny Sleeves for Pokemon TCG"),
 "B0FLZ9X8L5": (5.99, "Guard-it Toploaders 35pt 25 Pack"),
 "B071V91LGC": (22.99, "Vault X 9 Pocket Zip Binder 360 Cards"),
 "B0DK7Y5QFY": (36.38, "Ultra Pro Pokemon Elite Series Lucario 9-Pocket PRO Binder"),
 "B09MR3NMH5": (17.55, "Ultra Pro Frosted Cube Storage Box"),
 "B0CZ9M6X8Q": (17.99, "Anker Power Bank 10,000mAh 30W"),
 "B09BW4VZBY": (26.99, "Govee RGBIC LED Strip Lights 5m"),
 "B07SV87NPM": (54.89, "Philips Hue White Starter Kit"),
 "B0895PBJCQ": (19.59, "iClever Bluetooth Kids Headphones BTH12"),
 "B0BJNHD924": (9.99, "JETech Screen Protector for iPad (A16) 2-Pack"),
}
for a, (p, t) in API.items():
    if a not in BY or BY[a]["at"] < "2026-12-17": BY[a] = {"p": p, "at": "2026-12-17T08:50", "title": t, "asin": a}

TECH = ("tech",); TOYS = ("toys",); GIFTS = ("gifts",)

# 1 AirTag accessories
s = [("Apple AirTag (2nd gen)", "B0GJTCB2QM", "The tracker", "great", "Precision Finding with iPhone."),
     ("Apple AirTag 4 pack (2nd gen)", "B0GJTMMWRS", "Best value", "great", "Keys, bag, wallet and luggage."),
     ("Belkin AirTag holder with key ring", "B093333693", "Keys", "great", "Secure, scratch-resistant."),
     ("Clear waterproof AirTag keyring", "B0FPR2BSJW", "Cheapest holder", "good", "IP67 case."),
     ("Leather AirTag keyring", "B0FZYJCNX2", "Smart keys", "good", "Leather loop."),
     ("AirTag dog collar holder (2 pack)", "B0F9FGVMMH", "Pets", "good", "Slides onto a collar."),
     ("AirTag bike mount", "B0B2JWK17V", "Bikes", "good", "Hides under the bottle cage, anti-theft screws.")]
page("airtag-accessories-uk", "Best AirTag accessories UK 2026: holders, keyrings, collars and bike mounts",
 "Best AirTag Accessories UK 2026: Holders & Keyrings From {{p:B0FPR2BSJW}} (Checked {{checked}})",
 "AirTag accessories on Amazon UK: keyring holders, a dog collar holder, a hidden bike mount and the right battery, with today's prices.",
 f"an AirTag needs a holder to attach to anything: a Belkin key-ring holder is {P('B093333693')} and a clear waterproof keyring {P('B0FPR2BSJW')}. For pets there's a collar holder ({P('B0F9FGVMMH')}) and for bikes a hidden mount ({P('B0B2JWK17V')}). The AirTag itself is {P('B0GJTCB2QM')}, or {P('B0GJTMMWRS')} for four.",
 s, [("What battery does an AirTag use?", "A CR2032 coin cell, which lasts about a year. Apple notes that some batteries with a bitter coating may not make contact; choose one without the coating if your AirTag doesn't power on."),
     ("Do AirTags work with Android?", "AirTags need an iPhone or iPad to set up and track. Android phones can only scan for an unknown AirTag travelling with them."),
     ("Is an AirTag on a dog collar a good idea?", "It helps find a lost pet nearby, but it isn't a GPS tracker: it relies on passing Apple devices, so it works best in towns."),
     ("Will an AirTag stop a bike being stolen?", "No, but a hidden mount makes it harder to find and remove, which gives you a better chance of locating the bike.")],
 [("AirTag deals", "airtag-deals-uk"), ("Apple deals", "apple-deals-uk")], TECH)

# 2 Pokémon card accessories
s = [("Penny sleeves (100)", "B0BLBDC1F2", "Protect every pull", "great", "Soft sleeves for standard cards."),
     ("Toploaders 35pt (25)", "B0FLZ9X8L5", "For your best cards", "great", "Rigid holders, after a penny sleeve."),
     ("Vault X 9-pocket zip binder (360 cards)", "B071V91LGC", "Best binder", "great", "Side-loading, zip closure."),
     ("Ultra Pro Pokémon Elite Series 9-pocket zip binder", "B0DK7Y5QFY", "Official Pokémon binder", "good", "Lucario design."),
     ("Ultra Pro card storage box", "B09MR3NMH5", "Storage for bulk", "good", "Holds 100+ cards.")]
page("pokemon-card-accessories-uk", "Best Pokémon card accessories UK: sleeves, toploaders and binders",
 "Pokémon Card Sleeves, Toploaders & Binders UK: What to Buy From {{p:B0BLBDC1F2}} (Checked {{checked}})",
 "What to buy to protect Pokémon cards: penny sleeves, toploaders, a 9-pocket zip binder and a storage box, with today's Amazon UK prices.",
 f"protect cards in this order: a penny sleeve for every good card ({P('B0BLBDC1F2')} for 100), a toploader for your best pulls ({P('B0FLZ9X8L5')} for 25), and a 9-pocket zip binder for the collection (Vault X, {P('B071V91LGC')}). That's everything a new collector needs.",
 s, [("Do I need sleeves and toploaders?", "Sleeve first, then toploader: the sleeve stops scratches and the toploader stops bends. Bulk commons can go straight in a box."),
     ("What size sleeves fit Pokémon cards?", "Standard size: 66 x 91-92mm 'penny' sleeves. Japanese cards are smaller and need Japanese-size sleeves."),
     ("Which binder is best for Pokémon cards?", "A side-loading zip binder (cards can't fall out) with acid-free pages. Avoid ring binders: rings dent the cards next to them.")],
 [("best Pokémon packs to buy", "best-pokemon-packs-to-buy-uk"), ("Pokémon TCG deals", "pokemon-tcg-black-friday-deals-2026"), ("Pokémon ETB vs booster bundle", "pokemon-etb-vs-booster-bundle-uk")], TOYS)

# 3 iPad for kids
s = [("Apple iPad 11-inch (A16) 128GB", "B0DZ77X9FQ", "Best iPad for kids", "great", "Fast enough for years of apps."),
     ("Kids case for iPad (A16) with handle", "B0F265H7JL", "Must-have", "great", "Shockproof foam, stand."),
     ("JETech screen protector for iPad (A16), 2 pack", "B0BJNHD924", "Must-have", "good", "Tempered glass."),
     ("iClever kids Bluetooth headphones", "B0895PBJCQ", "Volume-limited", "good", "85dB limit."),
     ("Logitech Crayon", "B07H3HGVDW", "Drawing and school", "good", "Chunky pencil for small hands."),
     ("Amazon Kids Tablet 8 (ages 6+)", "B0FL9S3163", "Cheaper alternative", "good", "Kids+ content and a 2-year guarantee.")]
page("ipad-for-kids-uk", "Best iPad for kids UK 2026 (and what to buy with it)",
 "Best iPad for Kids UK 2026: Which iPad, Case & Headphones ({{p:B0DZ77X9FQ}}, Checked {{checked}})",
 "Which iPad to buy for a child in the UK, plus the case, screen protector, volume-limited headphones and pencil to go with it, with today's Amazon prices and a cheaper Amazon Kids tablet alternative.",
 f"the iPad A16 ({P('B0DZ77X9FQ')}) is the right iPad for kids: older iPads lose app support sooner and the Air and Pro are wasted on them. Add a shockproof kids case ({P('B0F265H7JL')}) and a glass screen protector ({P('B0BJNHD924')}) before it leaves the box. Under about 8, an Amazon Kids tablet ({P('B0FL9S3163')}) is cheaper and comes with a 2-year worry-free guarantee.",
 s, [("What age is an iPad suitable for?", "Many families start at 6-8 with Screen Time limits and Ask to Buy on. For younger children a kids' tablet with a guarantee and built-in parental controls is less risky."),
     ("How do I set up an iPad for a child?", "Create a child Apple Account in Family Sharing, turn on Screen Time, Content & Privacy Restrictions and Ask to Buy before handing it over."),
     ("Do kids need volume-limited headphones?", "It's sensible: 85dB-limited headphones stop them turning it up too loud.")],
 [("iPad deals", "ipad-deals-uk"), ("best tablet for kids", "best-tablet-for-kids-uk"), ("best iPad for students", "best-ipad-for-students-uk")], TECH)

# 4 Tech gifts under £30
s = [("Apple AirTag (2nd gen)", "B0GJTCB2QM", "iPhone users", "great", "Find keys and bags."),
     ("Anker 10,000mAh 30W power bank", "B0CZ9M6X8Q", "Everyone", "great", "Charges a phone about twice."),
     ("TP-Link Tapo smart plug (4 pack)", "B0875CTMGH", "Smart home", "good", "Works with Alexa and Google."),
     ("Govee RGBIC LED strip lights 5m", "B09BW4VZBY", "Teens", "good", "App and Alexa control."),
     ("JBL GO 4 Bluetooth speaker", "B0CX5BN16V", "Music", "great", "Waterproof, 7 hours.")]
page("tech-gifts-under-30-uk", "Best tech gifts under £30 UK",
 "Best Tech Gifts Under £30 UK: AirTag, JBL GO 4, Power Banks (Prices Checked {{checked}})",
 "Tech gifts under £30 on Amazon UK that people actually use: Apple AirTag, Anker power bank, Tapo smart plugs, Govee LED strip and the JBL GO 4, with today's prices.",
 f"the best tech gift under £30 is the JBL GO 4 speaker ({P('B0CX5BN16V')}); for an iPhone user, an AirTag ({P('B0GJTCB2QM')}); and for anyone, an Anker power bank ({P('B0CZ9M6X8Q')}). Smart plugs ({P('B0875CTMGH')} for four) are the easiest first step into a smart home.",
 s, [("What's a good tech gift for someone who has everything?", "A power bank or smart plugs: useful, inexpensive, and people rarely buy them for themselves."),
     ("Do Tapo smart plugs need a hub?", "No: they connect to Wi-Fi and work with Alexa and Google Assistant."),
     ("Is the JBL GO 4 loud enough?", "For a desk, bathroom or picnic, yes; for a party, look at the JBL Flip.")],
 [("tech gifts under £50", "tech-gifts-under-50-uk"), ("tech gifts under £100", "tech-gifts-under-100-uk"), ("smart home gifts", "smart-home-gifts-uk")], GIFTS)

# 5 Tech gifts under £100
s = [("Sony WH-CH720N noise-cancelling headphones", "B0BTDX26B2", "Music lovers", "great", "ANC, 35 hours."),
     ("instax mini 12 instant camera", "B0BV6JGPTG", "Teens and parties", "great", "Prints in seconds."),
     ("Philips Hue White starter kit", "B07SV87NPM", "Smart home", "good", "Two bulbs and the Bridge."),
     ("Logitech MX Master 3S mouse", "B0FHHV6YR5", "Desk workers", "great", "Quiet clicks, fast scroll."),
     ("Amazfit Bip 6 smartwatch", "B0DYP9R6YT", "Fitness", "good", "14-day battery, GPS."),
     ("Fitbit Inspire 3", "B0B6WRPS2L", "Step counting", "good", "Slim tracker with sleep tracking.")]
page("tech-gifts-under-100-uk", "Best tech gifts under £100 UK",
 "Best Tech Gifts Under £100 UK: Headphones, Instax, Smartwatches (Prices Checked {{checked}})",
 "Tech gifts under £100 on Amazon UK: Sony noise-cancelling headphones, instax mini 12, Philips Hue, Logitech MX Master 3S and Amazfit Bip 6, with today's prices.",
 f"for under £100, Sony's WH-CH720N noise-cancelling headphones ({P('B0BTDX26B2')}) are the safest bet. For teens the instax mini 12 ({P('B0BV6JGPTG')}); for anyone at a desk the Logitech MX Master 3S ({P('B0FHHV6YR5')}); for fitness the Amazfit Bip 6 ({P('B0DYP9R6YT')}), which lasts two weeks per charge.",
 s, [("Are the Sony WH-CH720N good?", "They're the best-value noise-cancelling headphones from a big brand: light, 35-hour battery, decent ANC."),
     ("Fitbit or Amazfit?", "Fitbit's app is simpler; Amazfit has built-in GPS and a much longer battery for the money."),
     ("Does Philips Hue need the Bridge?", "The starter kit includes it; it unlocks routines, away-from-home control and more bulbs.")],
 [("tech gifts under £50", "tech-gifts-under-50-uk"), ("tech gifts under £30", "tech-gifts-under-30-uk"), ("noise-cancelling headphones deals", "noise-cancelling-headphones-deals-uk")], GIFTS)

print(len(NEW), "pages:", " ".join(NEW))
