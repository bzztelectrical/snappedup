# 16 Dec 2026 weekly growth run. New pages (Boxing Day price benchmarks, gift-card spender, new-Kindle, keep-warm after the
# January energy price rise) and rebuilds of pages that led with stale November prices or shops that don't pay us.
# Every price: data/amz-prices.json dated 15-16 Dec (asserted). Text uses live {{p:}} / {{range:}} tokens.
# Energy rates: Ofgem cap, electricity 26.32p/kWh to 31 Dec 2026, 32.69p/kWh 1 Jan-31 Mar 2027 (announced 25 Nov 2026).
import json, re
D = json.load(open("data/amz-prices.json")); BY = {}
for v in D.values():
    a = v.get("asin")
    if a and (a not in BY or v["at"] > BY[a]["at"]): BY[a] = v
P = lambda a: "{{p:" + a + "}}"
R = lambda a: "{{range:" + a + "}}"
LIVE = " Amazon price refreshed every morning."
def card(n, a, v, l, note, renewed=False, **k):
    x = BY[a]; assert x["at"][:10] >= "2026-12-15", (a, x["at"]); assert renewed or not re.search(r"renewed|refurb|\(Re", x["title"], re.I), x["title"]
    w = [t for t in re.sub(r"[^a-z0-9 ]", " ", n.lower()).split() if len(t) > 2]; t = x["title"].lower(); assert sum(q in t for q in w) / len(w) > .45, (n, x["title"])
    return {"name": n, "retailer": "Amazon", "price": x["p"], "url": f"https://www.amazon.co.uk/dp/{a}", "verdict": v, "verdictLevel": l, "note": note + LIVE, **k}
def save(slug, title, seo, desc, intro, deals, body, tags, new=True, **k):
    f = f"content/posts/guide-{slug}.json"
    p = {"type": "guide", "date": "2026-12-16"} if new else json.load(open(f))
    p.update(updated="2026-12-16", slug=slug, tags=tags or p.get("tags", []), title=title, seoTitle=seo, description=desc, intro=intro, deals=deals, body=body, **k)
    assert len(seo) <= 65 and 70 <= len(desc) <= 160, (slug, len(seo), len(desc))
    assert len(re.findall(r"(?m)^### .+\?$", body)) >= 3, slug
    json.dump(p, open(f, "w"), indent=2, ensure_ascii=False)
old = lambda s: json.load(open(f"content/posts/guide-{s}.json"))

# ---------- 1. Keep warm (energy cap +26% on 1 January) ----------
RATE = "32.69p per kWh from 1 January 2027 (26.32p until 31 December)"
SRC = "Rates are the Ofgem price cap averages for direct debit, announced on 25 November 2026. Your own unit rate is on your bill."
save("cheapest-way-to-keep-warm-uk", "Cheapest way to keep warm at home after the January 2027 energy price rise",
 "Cheapest Way to Keep Warm UK 2027: Heater vs Throw vs Blanket", "Electricity rises to 32.69p per kWh on 1 January 2027. What a heater, heated throw, electric blanket and airer cost per hour, with today's Amazon prices.",
 f"**Short answer (prices checked {{{{checked}}}}): heat yourself, not the room. From 1 January 2027 a 120W heated throw costs about 4p an hour and a double electric blanket about 2p, against about 65p for a 2kW heater on full. The cheapest good buys on Amazon today are the Silentnight double electric blanket at {P('B00B0KJ3F2')} and the Sensio heated throw at {P('B0CRHYLZH1')}.**\n\nElectricity under the Ofgem price cap goes up from 26.32p to 32.69p per kWh on 1 January 2027, about 24% more. Gas goes up by more than a third, from 7.97p to 10.96p.",
 [card("Silentnight Comfort Control electric blanket, double", "B00B0KJ3F2", "Cheapest to run", "great", "Warms the bed for about 2p an hour on full from January. No timer, so switch it off before you sleep."),
  card("SensioHome Luxury Heated Throw", "B0CRHYLZH1", "Best for the sofa", "great", "Keeps one or two people warm for a few pence an hour while the heating stays low."),
  card("Slumberdown Sleepy Nights electric blanket, king size", "B08556GCYR", "King size", "great", "A king-size blanket for less than many doubles."),
  card("Black+Decker 3-Tier heated clothes airer with cover, 300W", "B0846GQHMJ", "Instead of a tumble dryer", "good", "About 10p an hour from January. The cover is included and speeds up drying."),
  card("Pro Breeze 12L dehumidifier", "B073XNK45P", "Damp homes", "good", "Dry air is easier to heat, and it helps washing dry indoors."),
  card("Russell Hobbs 2kW oil filled radiator, 9 fin", "B07VV5QMW4", "If you must heat a room", "good", "Has a thermostat, so it switches off once the room is warm. Around 65p an hour while it's on full."),
  card("Tapo P110 energy monitoring smart plug, 2-pack", "B0B831STBX", "See what things cost", "good", "Shows what each appliance uses, so you can find the expensive ones. Check a heater's load is within the plug's 13A limit."),
  card("Hot water bottle with cover, 2L", "B07ZLQVYWC", "Under £10", "good", "The cheapest option of all. Replace any bottle that's cracked or more than a few years old.")],
 f"""## What each one costs per hour from 1 January 2027

Based on {RATE}. {SRC}

- **Double electric underblanket (about 70W):** 2.3p an hour, was 1.8p
- **Heated throw (about 120W):** 3.9p an hour, was 3.2p
- **Dehumidifier (about 155W):** 5.1p an hour, was 4.1p
- **Heated clothes airer (300W):** 9.8p an hour, was 7.9p
- **Halogen heater (1.2kW):** 39p an hour, was 32p
- **Ceramic heater (1.5kW):** 49p an hour, was 39p
- **Fan heater, convector or oil-filled radiator (2kW):** 65p an hour, was 53p

These are the most each can use on full power. Thermostats switch things off and on, so real costs are usually lower. To work out your own: watts ÷ 1,000 × your unit rate.

## What that means over a winter month

Four hours every evening for 30 days from January:

- **Heated throw on full:** about £4.70
- **2kW heater on full:** about £78
- **2kW heater averaging half power on its thermostat:** about £39

So a heated throw at today's {P('B0CRHYLZH1')} can pay for itself within a month if it replaces a heater. It doesn't if you'd run the heater anyway, for example for a baby, an older person or a room with damp.

## When you should still heat the room

Don't rely on a blanket if anyone at home is over 65, under five or has a health condition that the cold makes worse. The NHS advises heating the rooms you use most to at least 18°C in those cases. If you're struggling with bills, ask your supplier about its hardship fund and check whether you qualify for the Warm Home Discount.

## FAQs

### What is the cheapest way to keep warm at home in the UK?

An electric blanket in bed (about 2p an hour from January 2027) and a heated throw on the sofa (about 4p an hour). Both warm you directly, so they use a small fraction of the electricity a heater does.

### How much does a 2kW heater cost to run from January 2027?

About 65p an hour on full power at 32.69p per kWh, up from about 53p. Four hours a night on full is about £2.62.

### How much is the energy price cap going up in January 2027?

By 26%, to £2,166 a year for a typical dual-fuel home paying by direct debit, up from £1,723. It applies from 1 January to 31 March 2027. It caps the unit rates and standing charges, not your total bill.

### Is it cheaper to use an electric heater or gas central heating?

Per unit of heat, gas: 10.96p per kWh against 32.69p for electricity from January. A plug-in heater only saves money if it lets you turn the central heating down and heat one room.

See also: [cheapest electric heater to run](/guides/cheapest-heater-to-run-uk/), [electric blanket deals](/guides/electric-blanket-deals-uk/), [heated throw deals](/guides/heated-throw-deals-uk/), [heated clothes airers](/guides/heated-clothes-airer-deals-uk/), [dehumidifier deals](/guides/dehumidifier-deals-uk/).""", ["home", "winter"])

# ---------- 2. Amazon gift card ----------
FS = next(a for a, v in BY.items() if "Fire TV Stick 4K Select" in v["title"])
ED = next(a for a, v in BY.items() if re.search(r"Echo Dot", v["title"]) and not re.search("Max|Kids|clock", v["title"], re.I) and v["at"][:10] >= "2026-12-15")
print("4K Select", FS, BY[FS]["p"], "| Echo Dot", ED, BY[ED]["p"], BY[ED]["title"])
save("what-to-buy-with-amazon-gift-card-uk", "What to buy with an Amazon gift card: best picks for £10, £25, £50 and £100 (UK)",
 "What to Buy With an Amazon Gift Card UK: £10 to £100 Ideas", "Got an Amazon gift card for Christmas? The best things to buy for £10, £25, £50 and £100 in the UK, with prices checked every morning.",
 f"**Short answer (checked {{{{checked}}}}): with £10, Exploding Kittens at {P('B010TQY7A8')}; with £25, the Fire TV Stick 4K Select at {P(FS)}; with £50, the Echo Dot at {P(ED)}; with £100, put it towards the Kindle at {P('B0G4SM81G1')}.**\n\nAdd the card to your account first and the balance comes off at checkout. You can pay the rest by bank card, so a £20 gift card still works on a £30 item.",
 [card("Amazon Fire TV Stick 4K Select", FS, "Best for a £25 card", "great", "Adds iPlayer, ITVX, Netflix and the rest to any TV with an HDMI port."),
  card("Exploding Kittens card game", "B010TQY7A8", "Best for a £10 card", "great", "Quick, silly and plays in 15 minutes. Ages 7 and up."),
  card("Amazon Echo Dot", ED, "Best for a £50 card", "great", "Small smart speaker for music, timers and radio."),
  card("Amazon Kindle 16GB, newest generation", "B0G4SM81G1", "Best for a £100 card", "great", "Weeks of battery and no distractions. Comes with adverts on the lock screen."),
  card("Tapo P110 smart plug, 2-pack", "B0B831STBX", "Useful under £25", "good", "Shows what each appliance costs you. Handy with energy prices going up in January."),
  card("LEGO Botanicals Orchid 10311", "B09BNV2Q49", "Treat for around £30", "good", "A build for a quiet afternoon that looks good afterwards."),
  card("Tower Vortx 4.2L air fryer", "B0CTS3W442", "Kitchen pick for a £50 card", "good", "Enough for one or two people."),
  card("Yoto Mini kids' audio player, 2024 edition", "B0D541M5C6", "For a child's gift card", "good", "Screen-free stories and music. Cards are sold separately."),
  card("Instant Pot Duo 5.7L multi cooker", "B00OP26T4K", "Around £60", "good", "Pressure cooker, slow cooker and rice cooker in one."),
  card("Apple AirPods 5", "B0HJB781TY", "Just over £100", "great", "Noise cancelling without rubber tips. Best with an iPhone.")],
 f"""## How to use an Amazon gift card

1. Sign in, open **Your Account**, then **Gift cards**.
2. Choose **Redeem a gift card** and type in the claim code.
3. The balance is used first at checkout. Pay anything left over by bank card.

Do this as soon as you get it. Once the code is on your account, you can't lose it.

## Spend it now or wait for the sales?

- **Amazon's own gadgets** (Fire TV, Echo, Kindle) are on offer right now. The Kindle has been {R('B0G4SM81G1')}, so the lower end of that range is the time to buy.
- **LEGO and kitchen kit** often move in the Boxing Day and January sales. Our [Boxing Day sales guide](/guides/boxing-day-sales-2026-uk/) lists the prices to beat.
- **No rush:** a gift card bought from Amazon in the UK lasts for years. Check the expiry date on yours.

## What a gift card won't buy

You can't use one to buy another gift card. You'll usually need a bank card on file for Prime and other subscriptions, even for a [free trial](/guides/amazon-prime-free-trial-black-friday-2026/).

## FAQs

### What can I buy with a £20 Amazon gift card?

Almost anything, because you can top it up with a bank card. Close to £20, the Fire TV Stick HD is {P('B0DJGCX6Q2')} and the 4K Select is {P(FS)}.

### Can I use an Amazon gift card for part of the price?

Yes. Amazon takes the balance off first and charges the rest to your card. Anything unspent stays on your account.

### What is the best thing to buy with a £100 Amazon gift card?

For a reader, the newest Kindle at {P('B0G4SM81G1')}. For music, AirPods 5 at {P('B0HJB781TY')}. For a kitchen, an air fryer and change left over.

### Will Amazon prices drop after Christmas?

Some do. Amazon hasn't announced a named Boxing Day sale for 2026 (checked 16 December), but last year it put new deals live on the morning of 26 December.

See also: [Amazon Boxing Day sale](/guides/amazon-boxing-day-sale-2026/), [January sales 2027](/guides/january-sales-2027-uk/), [best tech under £50](/guides/tech-gifts-under-50-uk/), [new Kindle: what to do first](/guides/new-kindle-what-to-do-first-uk/), [today's price drops](/amazon-price-drops-today/).""", ["tech", "sales"])

# ---------- 3. New Kindle ----------
save("new-kindle-what-to-do-first-uk", "Got a new Kindle? What to do first, and the free trials worth having (UK)",
 "New Kindle for Christmas? What to Do First (UK Setup Guide)", "How to set up a new Kindle in the UK: library books, the free Kindle Unlimited trial, cases that fit and how to cancel, with prices checked daily.",
 f"**Short answer (checked {{{{checked}}}}): charge it, connect it to wi-fi and sign in with your Amazon account. Then start the [Kindle Unlimited free trial](https://www.amazon.co.uk/kindle-dbs/hz/subscribe/ku) if you want lots to read straight away, and buy a case before it goes in a bag: a 6-inch Kindle case is {P('B0CPXQ7YZN')} and a Paperwhite case {P('B0DKSHBGJG')}.**\n\nKindle Unlimited renews at £9.49 a month after the trial unless you cancel, so set a reminder on day one.",
 [card("MoKo case for 6-inch Kindle (2022 and 2024)", "B0CPXQ7YZN", "Fits the basic 2024 Kindle", "great", "Slim cover that wakes the Kindle when you open it. Check your model before you order: it's under Settings, then Device Info."),
  card("Fintie case for Kindle Paperwhite (2024) and Colorsoft, 7-inch", "B0DKSHBGJG", "Fits the 2024 Paperwhite", "great", "Light folding cover for the 7-inch 2024 models."),
  card("TNP stand case with strap for Kindle Paperwhite 2024", "B0F2STYNRS", "With a stand", "good", "Stands up on a table and has a hand strap."),
  card("Amazon Kindle 16GB, newest generation", "B0G4SM81G1", "Still need a Kindle?", "great", "The cheapest new Kindle. Adverts on the lock screen only."),
  card("Amazon Kindle Paperwhite Signature Edition (2024 model)", "B0CFPN47NY", "Best screen for the money", "great", "7-inch screen, auto-adjusting light, wireless charging and no adverts.")],
 f"""## Five things to do in the first ten minutes

1. **Sign in to the right account.** If it was a present, it may be linked to the person who bought it. Go to Settings, then Your Account, to change it.
2. **Let it update.** A new Kindle often downloads an update first. Leave it plugged in.
3. **Set the text size and warmth.** Open any book, tap the top of the screen, then Aa.
4. **Put a PIN on it.** Anyone holding an unlocked Kindle can buy books with your account.
5. **Check the model** under Settings, then Device Info, before you buy a case. The 6-inch, 7-inch and Scribe cases aren't interchangeable.

## How to get books without paying full price

- **Kindle Unlimited:** [30 days free for new members](https://www.amazon.co.uk/kindle-dbs/hz/subscribe/ku), then £9.49 a month. You borrow books rather than keep them. Most big new bestsellers aren't included. Our [Kindle Unlimited guide](/guides/kindle-unlimited-free-trial-uk/) covers cancelling.
- **Prime Reading:** a smaller set of books included if you already pay for Prime.
- **Classics:** out-of-copyright books such as Dickens and Austen are often free in the Kindle Store.
- **Library books:** most UK libraries lend ebooks through the Libby or BorrowBox apps on a phone or tablet. They can't usually be sent to a Kindle in the UK, which surprises a lot of people.

## If you'd rather listen

Newer Kindles play Audible audiobooks through Bluetooth headphones. {{{{until:2026-12-17|Audible is £0.99 a month for three months for eligible members until 17 December.|New Audible members can usually get a 30-day free trial.}}}} See [Audible vs Kindle Unlimited](/guides/audible-vs-kindle-unlimited-uk/) for which suits you.

## FAQs

### Is Kindle Unlimited free with a new Kindle?

Not automatically. New members can usually start a 30-day free trial, and some Kindle listings on Amazon include a longer one, so check your order. After that it's £9.49 a month until you cancel.

### Can I borrow library books on a Kindle in the UK?

Not usually. UK libraries use Libby and BorrowBox, which work on phones, tablets and some other e-readers such as Kobo. Kindle lending through Libby is a US feature.

### How do I remove the adverts from a Kindle?

Sign in on Amazon's website, open Content & Devices, choose your Kindle and look for the special offers setting. Amazon charges a one-off fee to remove them.

### Do I need Amazon Prime to use a Kindle?

No. You only need a free Amazon account. Prime adds Prime Reading and faster delivery.

See also: [Kindle accessories](/guides/kindle-accessories-uk/), [Kindle vs Paperwhite](/guides/kindle-vs-kindle-paperwhite/), [Kindle deals today](/guides/kindle-black-friday-deals-2026/), [gifts for book lovers](/guides/gifts-for-book-lovers-uk/).""", ["kindle", "tech"])

# ---------- 4. Boxing Day price benchmarks ----------
def target(a):  # lowest price we have recorded for this exact product, as of today
    h = [x[1] for v in D.values() for x in v.get("h", []) if len(x) > 2 and x[2] == a]; return min(h)
G = lambda n: f"£{n:,.2f}".replace(".00", "")
BDAY = "Boxing Day is Saturday 26 December 2026, and many shops put their sale prices online from Christmas Eve."
def boxing(slug, what, seo, desc, lead, picks, extra, faqs, see, tags):
    ds = [card(n, a, v, l, note) for n, a, v, l, note in picks]
    lines = "\n".join(f"- **{n}:** {P(a)} today; {R(a)}. **Worth buying on Boxing Day at {G(target(a))} or less.**" for n, a, *_ in picks)
    body = f"""## The prices to beat on Boxing Day

We check these on Amazon UK every morning. "Worth buying" is the lowest price we'd recorded by 16 December, so a Boxing Day "deal" above it isn't one.

{lines}

{extra}

## How to check a Boxing Day price

1. Ignore the crossed-out price. It's often the full launch price, not what the item sold for last week.
2. Compare with our list above, or the price history link on each card.
3. Check who sells it. On Amazon, look for "Dispatched from and sold by Amazon".

## FAQs

""" + "\n\n".join(f"### {q}\n\n{a}" for q, a in faqs) + "\n\nSee also: " + ", ".join(f"[{t}]({u})" for t, u in see) + "."
    save(slug, f"Boxing Day {what} deals 2026 UK: the prices to beat", seo, desc, f"**Short answer (checked {{{{checked}}}}): {lead}**\n\n{BDAY} Amazon hasn't announced a named Boxing Day sale this year (checked 16 December), so judge each price against what it cost before Christmas. That's what this page is for.", ds, body, tags)
BD = ("Boxing Day sales 2026", "/guides/boxing-day-sales-2026-uk/"); JS = ("January sales 2027", "/guides/january-sales-2027-uk/"); ABD = ("Amazon Boxing Day sale", "/guides/amazon-boxing-day-sale-2026/")

boxing("boxing-day-tv-deals-uk", "TV", "Boxing Day TV Deals 2026 UK: Prices to Beat, 43 to 75 Inch", "Boxing Day TV deals 2026 UK: today's Amazon prices for 43, 50, 55, 65 and 75-inch TVs, the lowest we've recorded and what to pay on 26 December.",
 f"the cheapest good 55-inch 4K TV on Amazon is already the Hisense E6 at {P('B0GV57GHGL')}, and the 65-inch Hisense is {P('B0GV4T4VYK')}. Amazon's own 65-inch Mini-LED is {P('B0C7STGH6B')}. Only wait if you'd accept the model you want selling out.",
 [("Hisense 55-inch E6 4K TV", "B0GV57GHGL", "Cheapest 55-inch", "great", "A plain 4K TV for a living room at a low price."),
  ("Hisense 65-inch E6 4K TV", "B0GV4T4VYK", "Cheapest 65-inch", "great", "The big-screen budget pick."),
  ("Amazon Ember 65-inch Mini-LED QLED TV", "B0C7STGH6B", "Biggest recent cut", "great", "Brighter and better contrast than a basic LED. Fire TV built in."),
  ("Amazon Ember 55-inch Mini-LED QLED TV", "B0C7SJFB2W", "Best 55-inch value", "great", "The same Mini-LED screen in a smaller size."),
  ("TCL 75-inch T6C QLED TV", "B0DW8RJSG6", "Cheapest 75-inch", "good", "A huge QLED for the money. Measure the wall first: it's about 1.67m wide."),
  ("Amazon Ember 50-inch 4-Series 4K TV", "B0DFNB2JCM", "Cheap bedroom 50-inch", "good", "Basic 4K TV with Fire TV built in."),
  ("Samsung 43-inch U7000H 4K TV", "B0GYZC811C", "Small room", "good", "For a bedroom or kitchen."),
  ("Samsung 55-inch QN70H Neo QLED", "B0GYZV6H3Y", "Best for gaming", "good", "Mini-LED with a fast panel for a console.")],
 "## Is it worth waiting?\n\nFor last season's premium sets (OLED and Mini-LED), sometimes: shops clear them before new models arrive in spring. For budget 4K TVs, rarely: they're already near their lowest, and the cheapest ones sell out first.",
 [("Are TVs cheaper on Boxing Day or Black Friday?", "Usually Black Friday. Last January TechRadar found the LG B5 55-inch OLED had been £100 cheaper in November. Boxing Day is better for clearing end-of-line models."),
  ("What is a good price for a 55-inch TV on Boxing Day?", f"Around {G(target('B0GV57GHGL'))} for a basic 4K set and around {G(target('B0C7SJFB2W'))} for a Mini-LED, based on the lowest prices we've recorded this December."),
  ("What time do Boxing Day TV deals start?", "Many retailers switch prices online on Christmas Eve or Christmas Day. Amazon put its deals live on the morning of 26 December last year.")],
 [BD, ("55-inch TV deals", "/guides/55-inch-tv-deals-uk/"), ("65-inch TV deals", "/guides/65-inch-tv-deals-uk/"), ("OLED TV deals", "/guides/oled-tv-deals-uk/"), JS], ["tv", "sales"])

boxing("boxing-day-apple-deals-uk", "Apple", "Boxing Day Apple Deals 2026 UK: iPad, AirPods, Watch Prices", "Boxing Day Apple deals 2026 UK: today's Amazon prices for iPad, AirPods and Apple Watch, the lowest we've recorded and what to pay on 26 December.",
 f"AirPods Pro 3 are {P('B0FQF32239')} today and have been as low as {G(target('B0FQF32239'))} this month, so that's the price to beat. The iPad (A16) is {P('B0DZ77X9FQ')} against Apple's £429. Apple itself rarely cuts prices on Boxing Day; Amazon does.",
 [("Apple AirPods Pro 3", "B0FQF32239", "Most likely to drop", "great", "Apple charges £219. Its price on Amazon moves every few days."),
  ("Apple AirPods 5", "B0HJB781TY", "Best under £110", "great", "Noise cancelling without rubber tips."),
  ("Apple iPad 11-inch (A16, 128GB)", "B0DZ77X9FQ", "Best iPad for most people", "good", "Apple charges £429 since its June price rise."),
  ("Apple iPad Air 11-inch (M4, 128GB)", "B0GQVR53CK", "Best iPad saving", "great", "Apple charges £749."),
  ("Apple Pencil USB-C", "B0CL7DZXB2", "Works with every current iPad", "good", "The cheapest Apple Pencil.")],
 "## Why old \"lowest ever\" iPad prices won't come back\n\nApple put UK iPad prices up on 25 June 2026: the basic iPad went from £329 to £429 and the 11-inch Air from £599 to £749. So a £299 iPad you remember from last Christmas was £30 off; the same saving now would make it £399.",
 [("Does Apple have a Boxing Day sale?", "Not usually. Apple's own UK store tends to run one shopping event, around Black Friday. Amazon, Currys, Argos and John Lewis are where Apple prices drop."),
  ("Will AirPods be cheaper on Boxing Day 2026?", f"Possibly by a few pounds. Our lowest recorded price this December for the AirPods Pro 3 is {G(target('B0FQF32239'))}. If you see that or less, buy them."),
  ("Should I buy an iPad now or wait for Boxing Day?", "If it's a present, buy now. If it's for you, waiting costs nothing, as iPads rarely go up after Christmas, but don't expect more than about £30 off.")],
 [("Apple deals today", "/guides/apple-deals-uk/"), ("iPad deals", "/guides/ipad-deals-uk/"), ("AirPods deals", "/guides/airpods-black-friday-deals-2026/"), ("Apple Watch deals", "/guides/apple-watch-deals-uk/"), BD], ["tech", "apple", "sales"])

boxing("boxing-day-vacuum-deals-uk", "Dyson and Shark vacuum", "Boxing Day Vacuum Deals 2026 UK: Dyson & Shark Prices to Beat", "Boxing Day vacuum deals 2026 UK: today's Amazon prices for Dyson and Shark cordless vacuums, the lowest we've recorded and what to pay on 26 December.",
 f"the cheapest Dyson cordless on Amazon is the V8 Origin at {P('B0C144B7XQ')}, and the cheapest Shark we'd buy is the PowerPro Pet at {P('B0DSQZ6T9M')}. The one to wait for is the V10 Konical with its auto-empty dock: it's {P('B0GR5PGML1')} today but was {G(target('B0GR5PGML1'))} earlier this month.",
 [("Dyson V8 Origin cordless vacuum", "B0C144B7XQ", "Cheapest Dyson", "great", "Up to 40 minutes' running time. Fine for a flat or small house."),
  ("Shark PowerPro Pet cordless vacuum", "B0DSQZ6T9M", "Cheapest Shark", "great", "Light, and good on pet hair."),
  ("Dyson V10 Konical cordless vacuum", "B0GR6CYS31", "Best value Dyson", "great", "The V10 Konical without the auto-empty dock."),
  ("Shark Stratos cordless vacuum IZ400UK", "B0B42KZTH2", "Best Shark", "great", "Anti hair wrap and strong suction on carpet."),
  ("Shark PowerDetect Clean and Empty IA3241UKT", "B0GNSQTYHY", "Empties itself", "good", "Comes with a self-emptying dock."),
  ("Dyson V10 Konical vacuum with Auto-empty Dok", "B0GR5PGML1", "Wait for the sale", "wait", "Has been far cheaper this month, so don't pay today's price."),
  ("Dyson V12 Detect Slim Absolute", "B0B1PCD8SN", "Wait for the sale", "wait", "Light with a dust-showing laser, but well above its recent low.")],
 "## Which is the safer wait?\n\nAnything with a big gap between today's price and its recent range above. The V10 with the dock and the V12 have both moved by £100 or more within two weeks, so there's a fair chance they come down again in the sales. The V8 Origin and PowerPro Pet are already at or near their lowest.",
 [("Does Dyson have a Boxing Day sale?", "Dyson usually cuts prices on its own site around Boxing Day, and Amazon, Currys and Argos tend to match."),
  ("What is a good Boxing Day price for a Dyson V8?", f"{G(target('B0C144B7XQ'))} or less for the V8 Origin, the lowest price we've recorded on Amazon this December."),
  ("Is Shark or Dyson better value in the sales?", "Shark, usually. You get anti hair wrap and flexible wands for £200 to £270, where Dyson at that price means its older, simpler V8 and V10 models.")],
 [("Shark vs Dyson cordless", "/guides/shark-vs-dyson-cordless/"), ("Dyson V15 vs V12 vs V8", "/guides/dyson-v15-vs-v12-vs-v8-uk/"), ("robot vacuum deals", "/guides/robot-vacuum-deals-uk/"), ("wet and dry vacuums", "/guides/wet-dry-vacuum-deals-uk/"), BD], ["home", "sales"])

boxing("boxing-day-lego-deals-uk", "LEGO", "Boxing Day LEGO Deals 2026 UK: Set Prices to Beat", "Boxing Day LEGO deals 2026 UK: today's Amazon prices for popular LEGO sets, the lowest we've recorded this December and what to pay on 26 December.",
 f"the LEGO Orchid is {P('B09BNV2Q49')}, the Bonsai Tree {P('B08G4PCG8F')} and the Jango Fett Helmet {P('B0DHSBVRFM')} on Amazon today. LEGO prices move by a few pounds most weeks, so check against the lowest price below before you call anything a Boxing Day deal.",
 [("LEGO Botanicals Orchid 10311", "B09BNV2Q49", "Best seller for adults", "great", "608 pieces and no watering."),
  ("LEGO Botanicals Bonsai Tree 10281", "B08G4PCG8F", "Best display build", "good", "Comes with green leaves and pink blossom."),
  ("LEGO Botanicals Wildflower Bouquet 10313", "B00BLHX6J8", "Flowers that last", "good", "Build the stems one at a time."),
  ("LEGO Technic Ferrari FXX K 42212", "B0DWDRX69Q", "Best car under £40", "good", "Ages 10 and up."),
  ("LEGO Technic Lamborghini Huracán Tecnica 42161", "B0BV7CKX2Q", "For car fans", "good", "Ages 9 and up."),
  ("LEGO Star Wars Jango Fett Helmet 75408", "B0DHSBVRFM", "Star Wars display", "great", "An adult display set."),
  ("LEGO Technic Ferrari SF-24 F1 Car 42207", "B0DHSCYDL2", "Big F1 build", "great", "A large display model for F1 fans.")],
 "## What to look for after Christmas\n\nSets that are about to retire are the ones to grab, because they don't come back. LEGO usually retires a batch at the end of each year, so anything marked as retiring soon on LEGO.com may not be there in January. Christmas sets and advent calendars are cut hardest straight after Christmas.",
 [("Does LEGO have a Boxing Day sale?", "LEGO.com usually puts some sets in its sale section after Christmas. Amazon tends to have better prices on current sets, and that's what we track."),
  ("Are LEGO sets cheaper after Christmas?", "Some are. Big adult sets and Christmas sets see the largest cuts. Botanicals sets hold their price because they sell all year and again at Valentine's and Mother's Day."),
  ("What is a good discount on LEGO?", "On Amazon, 20% off the LEGO.com price is common and 30% or more is good. Compare with LEGO.com rather than the crossed-out price.")],
 [("LEGO deals today", "/guides/lego-black-friday-deals-2026/"), ("LEGO sets for adults", "/guides/lego-gifts-for-adults-uk/"), ("LEGO Botanicals deals", "/guides/lego-botanicals-deals-uk/"), ("LEGO Star Wars deals", "/guides/lego-star-wars-deals-uk/"), BD], ["toys", "lego", "sales"])

# ---------- 5. iPad: our #1 landing page (81 visits a day on 16 Dec) ----------
p = old("ipad-deals-uk")
links = "More: [iPad vs iPad mini](/guides/ipad-vs-ipad-mini-uk/), [iPad vs iPad Air](/guides/ipad-vs-ipad-air-uk/), [iPad vs Samsung Galaxy Tab](/guides/ipad-vs-samsung-galaxy-tab-uk/), [iPad vs MacBook Air](/guides/ipad-vs-macbook-air-uk/), [best iPad for students](/guides/best-ipad-for-students-uk/), [iPad accessories](/guides/ipad-accessories-uk/), [Apple Pencil deals](/guides/apple-pencil-deals-uk/), [Apple Pencil vs Logitech Crayon](/guides/apple-pencil-vs-logitech-crayon-uk/), [Apple deals today](/guides/apple-deals-uk/), [every Apple price we track](/brand/apple/)."
save("ipad-deals-uk", "iPad deals UK: cheapest prices today and which iPad to buy", "iPad Deals UK Today: Cheapest iPad Prices & Which to Buy", "Best iPad deals on Amazon UK today: iPad 11-inch (A16), iPad Air M4 and iPad Pro prices checked every morning, with the lowest we've recorded.",
 f"**Short answer (checked {{{{checked}}}}): the cheapest new iPad on Amazon is the 11-inch iPad (A16, 128GB) at {P('B0DZ77X9FQ')}, against £429 from Apple. The biggest saving is on the iPad Air 11-inch (M4, 128GB) at {P('B0GQVR53CK')}, against £749.**\n\nFor streaming, homework and browsing, buy the iPad. Buy the Air if you'll draw with the Apple Pencil Pro, type on it all day or want it to stay fast for longer.",
 [card("Apple iPad 11-inch (A16, 128GB, Wi-Fi)", "B0DZ77X9FQ", "Best for most people", "great", "Enough for streaming, homework, video calls and drawing with the USB-C Pencil."),
  card("Apple iPad Air 11-inch (M4, 128GB, Wi-Fi)", "B0GQVR53CK", "Biggest saving", "great", "Much faster chip, better screen and Apple Pencil Pro support."),
  card("Apple iPad Air 11-inch (M4, 256GB, Wi-Fi)", "B0GQVJMTYD", "More storage", "good", "Worth it if you keep films, games or large photo libraries on it."),
  card("Apple iPad Air 13-inch (M4, 128GB, Wi-Fi)", "B0GQVH75X6", "Big screen", "good", "The cheaper way to get a 13-inch iPad."),
  card("Apple Pencil (USB-C)", "B0CL7DZXB2", "Add-on", "good", "The cheapest Apple Pencil, and it works with the A16 iPad."),
  card("Apple iPad Pro 11-inch (M5, 1TB, Wi-Fi)", "B0FWD7HHW5", "For creative work", "good", "OLED screen and the fastest chip. Overkill for most people."),
  card("Apple iPad mini (A17 Pro, 128GB) (Renewed)", "B0FH2X4BHH", "Renewed only", "wait", "Amazon's listing for this older mini is refurbished, not new. Fine if you're happy with that; check the seller and the guarantee.", renewed=True)],
 f"""## Which iPad should you buy?

- **iPad (A16):** the one to get for a child, a grandparent or the sofa. Spend the difference on a case.
- **iPad Air (M4):** for drawing, handwritten notes, or using it with a keyboard like a laptop.
- **iPad mini:** for reading and travel. The current model is the A20 Pro version, from £699 at Apple. The older A17 Pro mini is mostly refurbished now.
- **iPad Pro (M5):** for people who edit video or draw for a living.

## What's a good iPad price right now?

Apple raised UK iPad prices on 25 June 2026: the basic iPad went from £329 to £429, the 11-inch Air from £599 to £749 and the 11-inch Pro from £999 to £1,199. Lowest-ever prices from before then, such as £299 for the basic iPad, are unlikely to return.

What each has cost on Amazon at our daily checks:

- **iPad (A16, 128GB):** {R('B0DZ77X9FQ')}. Under £400 is a good price.
- **iPad Air 11-inch (M4, 256GB):** {R('B0GQVJMTYD')}.
- **iPad Air 13-inch (M4, 128GB):** {R('B0GQVH75X6')}.
- **iPad Pro 11-inch (M5, 1TB):** {R('B0FWD7HHW5')}.

Watch out for the 2021 iPad (10.2-inch) at close to £400. The A16 iPad has a newer chip, a bigger screen and USB-C for about the same money.

## Buy now or wait for Boxing Day?

If it's a present, buy now and check the delivery date before you pay. If it's for you, it's fine to wait until 26 December, but expect around £30 off at most on the basic iPad. Our [Boxing Day Apple prices](/guides/boxing-day-apple-deals-uk/) page has the figures to beat.

## iPad FAQs

### What is the cheapest iPad in the UK today?

The iPad 11-inch (A16, 128GB) at {P('B0DZ77X9FQ')} on Amazon is the cheapest new iPad we track. Refurbished models cost less but come with a shorter guarantee.

### Is the basic iPad good enough?

For most people, yes. It handles streaming, email, video calls, homework and most games. You only need the Air or Pro for the Apple Pencil Pro, heavy multitasking or video editing.

### How much storage do I need on an iPad?

128GB is enough if you mostly stream. Go for 256GB if you download films for trips or play large games.

### Will iPads be cheaper on Boxing Day?

A little, perhaps. Amazon's price for the basic iPad has been {R('B0DZ77X9FQ')}. A bigger cut is unlikely since Apple's price rise in June.

### Do students get money off an iPad?

Apple has education prices for students and teachers all year, so compare them with Amazon's price. [Prime Student](/guides/prime-student-uk/) gives six months of free delivery.

{links}""", p["tags"], new=False)

# ---------- 6. AirPods Pro ----------
p = old("airpods-pro-deals-uk")
save("airpods-pro-deals-uk", "AirPods Pro deals UK: cheapest AirPods Pro 3 price today and what to pay", "AirPods Pro Deals UK: Cheapest AirPods Pro 3 Price Today", "The cheapest AirPods Pro 3 price on Amazon UK today, checked every morning, the lowest we've recorded, and when the cheaper AirPods make more sense.",
 f"**Short answer (checked {{{{checked}}}}): AirPods Pro 3 are {P('B0FQF32239')} on Amazon, against £219 from Apple. At our daily checks they've been {R('B0FQF32239')}, so £175 or less is the price to grab.**\n\nWant noise cancelling for less? AirPods 5 are {P('B0HJB781TY')} and AirPods 4 with ANC are {P('B0DGHYDYJL')}.",
 [card("Apple AirPods Pro 3", "B0FQF32239", "Best noise cancelling", "great", "In-ear tips, heart-rate sensing and the strongest noise cancelling of any AirPods earbuds."),
  card("Apple AirPods 5", "B0HJB781TY", "Best value", "great", "Noise cancelling with an open fit, for a lot less."),
  card("Apple AirPods 5 with Wireless Charging Case", "B0HJB8ZJT5", "Wireless charging", "good", "The same earbuds with a wireless charging case."),
  card("Apple AirPods 4 with Active Noise Cancellation", "B0DGHYDYJL", "Last year's model", "good", "Only worth it if it's cheaper than the AirPods 5."),
  card("Spigen Rugged Armor case for AirPods Pro 3", "B0FCV8KYYK", "Protect them", "good", "Tough case for the Pro 3. It won't fit the Pro 2.")],
 f"""## What's a good price for AirPods Pro 3?

- **£189 to £200:** fair. You're saving £20 to £30 on Apple's price.
- **£176 to £188:** good.
- **£175 or less:** excellent. They briefly hit £155.98 for Black Friday, then sold out.

Amazon has charged {R('B0FQF32239')}.

## AirPods Pro 3 or AirPods 5?

- **Buy the Pro 3** if you fly, commute or work somewhere noisy. The silicone tips seal your ear, which makes the noise cancelling much stronger.
- **Buy the AirPods 5** if in-ear tips annoy you. They also cancel noise, but let more in because they don't seal.

Full comparison: [AirPods 5 vs AirPods Pro 3](/guides/airpods-5-vs-airpods-pro-3/).

## How to avoid fakes

Fake AirPods Pro are common on marketplaces and in social media adverts, and they look right in photos. Buy from Amazon itself (check it says sold by Amazon), Apple, John Lewis, Currys or Argos. Brand-new Pro 3 for well under £150 are almost certainly fake.

### What is the cheapest AirPods Pro price in the UK today?

{P('B0FQF32239')} for the AirPods Pro 3 on Amazon (checked {{{{checked}}}}). Apple charges £219.

### Will AirPods Pro be cheaper on Boxing Day?

Maybe by a few pounds. Our lowest December price is £175, so treat that as the target. See [Boxing Day Apple prices to beat](/guides/boxing-day-apple-deals-uk/).

### Are AirPods Pro 2 still worth buying?

Only at a big discount from a shop you trust. The Pro 3 cancel more noise, track heart rate and last longer per charge, and Apple no longer sells the Pro 2.

### Do AirPods Pro 3 work with Android?

Yes, as Bluetooth earbuds with noise cancelling. You lose automatic switching, the hearing tools and easy settings, so Android users usually get more from [other wireless earbuds](/guides/wireless-earbuds-deals-uk/).

See also: [every AirPods model compared](/guides/airpods-black-friday-deals-2026/), [AirPods Pro 3 cases](/guides/airpods-pro-3-case-uk/), [AirPods accessories](/guides/airpods-accessories-uk/), [AirPods Pro 3 vs Sony WF-1000XM5](/guides/airpods-pro-3-vs-sony-wf-1000xm5-uk/).""", p["tags"], new=False)

# ---------- 7. Winter running-cost pages: Amazon cards first, January rates ----------
def sub(body, pairs):
    for a, b in pairs:
        assert a in body, a[:70]; body = body.replace(a, b)
    return body
WARM = "[cheapest way to keep warm](/guides/cheapest-way-to-keep-warm-uk/)"

p = old("cheapest-heater-to-run-uk"); b = p["body"]
b = sub(b, [("At the Ofgem price cap of 26.32p per kWh (1 October to 31 December 2026; electricity carries no VAT until 31 March 2027, so that's the rate you pay):", f"The Ofgem price cap puts electricity at {RATE}. That makes:"),
 ("about 32p an hour.\n", "39p an hour from January (32p now).\n"), ("about 39p an hour on full.", "49p an hour on full from January (39p now)."), ("- **2kW fan or convector heater:** about 53p an hour on full.", "- **2kW fan, convector or oil-filled heater:** 65p an hour on full from January (53p now)."), ("about 66p an hour on full.", "82p an hour on full from January (66p now)."),
 ("costs about £1.05 a night, or roughly £7.40 a week.", "costs about £1.31 a night from January, or roughly £9.15 a week."),
 ("The cap for January to March 2027 is due on 25 November. Forecasters expect electricity to rise to around 30p per kWh, which would add about 7p an hour to a 2kW heater on full.", "The new cap was announced on 25 November 2026 and runs from 1 January to 31 March 2027. It adds about 13p an hour to a 2kW heater on full."),
 ("Gas is 7.97p per kWh under the current cap, about a third of the price of electricity,", "Gas is 10.96p per kWh from January (7.97p now), about a third of the price of electricity,"),
 ("A 1.2kW halogen costs about 32p an hour on full at today's price cap, against about 53p for a 2kW heater.", "A 1.2kW halogen costs about 39p an hour on full from January 2027, against about 65p for a 2kW heater.")])
b = re.sub(r"## What's a good price\?.*?(?=## Electric heater FAQs)", f"## Should you wait for the January sales?\n\nNot if you're cold now. Heaters sell best in January, so prices don't fall much until spring. If you mainly want to warm yourself rather than a room, a heated throw costs about 4p an hour: see the {WARM}.\n\n", b, flags=re.S)
save("cheapest-heater-to-run-uk", "Cheapest electric heater to run UK: cost per hour from January 2027 and the best buys", "Cheapest Electric Heater to Run UK: Cost per Hour 2027", "Which electric heater is cheapest to run? Cost per hour at the new January 2027 price cap, with oil-filled, convector and ceramic heaters on Amazon.",
 f"**Short answer (prices checked {{{{checked}}}}): no plug-in heater makes cheaper heat than another, so buy the lowest wattage that warms your room, with a thermostat. From 1 January 2027 a 2kW heater costs about 65p an hour on full and a 1.5kW one about 49p. The best cheap buy on Amazon is the Russell Hobbs 2kW oil-filled radiator at {P('B07VV5QMW4')}.**\n\nElectricity goes up from 26.32p to 32.69p per kWh on 1 January under the Ofgem price cap, so every heater costs about 24% more to run than it does now.",
 [card("Russell Hobbs 2kW oil filled radiator, 9 fin", "B07VV5QMW4", "Best cheap buy", "great", "Quiet, with a thermostat, and it stays warm after it switches off. Good for long evenings."),
  card("Dreo 1500W electric heater with remote", "B0C9D4KL9D", "Lower wattage", "great", "Tops out at 1.5kW, so it can't cost more than about 49p an hour from January. Heats a small room fast."),
  card("EMtronics 9 fin oil filled radiator, 2000W", "B0CRVSKMRH", "White radiator", "good", "A basic 2kW oil-filled radiator."),
  card("Dimplex HeatLite convector heater, 2kW", "B0G6MF666L", "Known brand", "good", "Light convector with manual controls. Warms a bedroom evenly."),
  card("Dimplex ECR20 oil free portable radiator, 2kW", "B0DL61VNHL", "Quick and quiet", "good", "Heats up faster than an oil-filled model."),
  card("De'Longhi Radia S oil filled radiator, 2000W", "B07KMQDJC4", "Best for long evenings", "good", "Eco mode and timer. De'Longhi rates it for rooms up to 20 square metres."),
  card("SensioHome Luxury Heated Throw", "B0CRHYLZH1", "Costs far less to run", "great", "Warms you rather than the room, for about 4p an hour.")],
 b, p["tags"], new=False)

p = old("heated-clothes-airer-deals-uk"); b = p["body"]
b = sub(b, [("At the Ofgem price cap unit rate of 26.32p per kWh (1 October to 31 December 2026), that works out as:", f"The Ofgem price cap puts electricity at {RATE}. That works out as:"),
 ("about 6p an hour\n", "7p an hour from January (6p now)\n"), ("about 8p an hour\n", "10p an hour from January (8p now)\n"), ("about 26p an hour\n", "33p an hour from January (26p now)\n"), ("costs roughly 48p.", "costs roughly 59p from January (47p now)."),
 ("About 6p to 10p an hour for most models (220W to 390W) at the current price cap rate of 26.32p per kWh. Heater pods of 800W to 1,000W cost about 21p to 26p an hour.", "About 7p to 13p an hour for most models (220W to 390W) from 1 January 2027, when the price cap rate rises to 32.69p per kWh. Heater pods of 800W to 1,000W cost about 26p to 33p an hour.")])
b = re.sub(r"## Which heated airer should you buy\?.*?(?=## Heated clothes airer FAQs)", f"""## Which heated airer should you buy?

- **Best overall:** Black+Decker 3-tier at {P('B0846GQHMJ')}. The cover is in the box, which you'd otherwise pay extra for.
- **Best known:** Lakeland Dry:Soon 3-tier at {P('B07DNYMXXZ')}. The cover is sold separately.

In November Dunelm also had a 15kg 3-tier airer at £66.50 with no timer or cover. It's worth checking its site if you want the cheapest tower airer.

## When are heated airers cheapest?

Prices tend to hold from October to February because that's when everyone wants one. If you're buying for this winter, buy now. If you can wait, spring is cheaper.

For more cheap ways to stay warm, see the {WARM} and our [electric blanket guide](/guides/electric-blanket-deals-uk/).

""", b, flags=re.S)
save("heated-clothes-airer-deals-uk", "Heated clothes airer deals UK: best prices today and running costs", "Heated Clothes Airer Deals UK: Prices & Running Costs 2027", "Heated clothes airer deals UK: Lakeland Dry:Soon and Black+Decker prices on Amazon today, plus the cost per hour at the new January 2027 price cap.",
 f"**Short answer (checked {{{{checked}}}}): the best-value heated airer on Amazon is the Black+Decker 3-tier with cover at {P('B0846GQHMJ')}. The Lakeland Dry:Soon 3-tier is {P('B07DNYMXXZ')}, and at our checks it has been {R('B07DNYMXXZ')}.**\n\nA 300W airer costs about 8p an hour now and about 10p from 1 January 2027, when electricity rises to 32.69p per kWh. That's still far less per hour than a tumble dryer.",
 [card("Black+Decker 3-Tier heated clothes airer with cover, 300W", "B0846GQHMJ", "Best overall", "great", "21m of drying space, wheels and a cover to trap the heat."),
  card("Lakeland Dry:Soon 3-Tier heated clothes airer", "B07DNYMXXZ", "Best known", "great", "The airer most people have heard of. 300W."),
  card("Pro Breeze 12L dehumidifier", "B073XNK45P", "Stops the damp", "good", "Run it next to the airer: clothes dry faster and the windows don't stream.")],
 b, p["tags"], new=False)

p = old("dehumidifier-deals-uk"); b = p["body"]
i = b.index("## What does a dehumidifier cost to run?"); j = b.index("\n## ", i + 5)
print("DEHUMID running section was:\n", b[i:j][:1500])
b = b[:i] + f"""## What does a dehumidifier cost to run?

The Ofgem price cap puts electricity at {RATE}. At each model's rated power:

- **150W (10L to 12L compressor):** about 5p an hour from January, 4p now
- **260W (25L compressor):** about 8.5p an hour from January, 7p now
- **330W (desiccant):** about 11p an hour from January, 9p now

Eight hours a day on a 150W model works out at about 39p a day from January. It switches itself off once the air is dry enough, so most homes pay less.
""" + b[j:]
b = re.sub(r"## Buy now or wait for Black Friday\?.*?(?=\n## |\n### |\Z)", f"## Buy now or wait?\n\nIf you have mould or streaming windows, buy now: this is when you need it. Prices rarely drop in January and February because demand is highest. For other ways to cut bills, see the {WARM}.\n", b, flags=re.S)
b = re.sub(r"## (What's a good price|Good prices|What is a good price)[^\n]*\n.*?(?=\n## )", "", b, flags=re.S)
save("dehumidifier-deals-uk", "Dehumidifier deals UK: best prices today and what each costs to run", "Dehumidifier Deals UK: Best Prices & Running Costs 2027", "Dehumidifier deals UK: Meaco and Pro Breeze prices on Amazon today, what size you need and the cost per hour at the new January 2027 price cap.",
 f"**Short answer (checked {{{{checked}}}}): the cheapest good dehumidifier on Amazon is the Pro Breeze 12L at {P('B073XNK45P')}, and the quiet MeacoDry ABC 10L is {P('B07DFPFZDF')}. Either suits a flat or a two-bed house.**\n\nA 150W model costs about 4p an hour to run now and about 5p from 1 January 2027, when electricity rises to 32.69p per kWh.",
 [card("Pro Breeze 12L dehumidifier with humidity sensor", "B073XNK45P", "Best value", "great", "Removes more water a day than the Meaco ABC for about the same money, and switches off at the humidity you set."),
  card("MeacoDry ABC 10L dehumidifier, silver", "B07DFPFZDF", "Quietest", "great", "Small and quiet enough for a bedroom, with a laundry mode."),
  card("MeacoDry ABC 10L dehumidifier, black", "B07DFPH8PD", "Same, in black", "good", "The same 10L model in black.")],
 b, p["tags"], new=False)

p = old("electric-blanket-deals-uk"); b = p["body"]
b = sub(b, [("The current Ofgem price cap (1 October to 31 December 2026) puts electricity at **26.32p per kWh** on average.", f"The Ofgem price cap puts electricity at **{RATE}**."),
 ("about 1p an hour, or 8–9p for a whole night", "1.3p an hour from January, or about 10p for a whole night"), ("under 2p an hour, or about 15p for eight hours", "2.3p an hour from January, or about 18p for eight hours"), ("2.5–3p an hour", "2.9–3.9p an hour from January"), ("about 2.5–4p an hour", "3.3–4.9p an hour from January"),
 ("Compare that with a 2kW fan heater at over 50p an hour. Our [keep warm for less spotlight](/spotlight/keep-warm-for-less-winter-2026/) compares heaters, airers and throws.", f"Compare that with a 2kW fan heater at about 65p an hour from January. Our guide to the {WARM} puts them side by side."),
 ("The January 2027 price cap hasn't been announced yet, so these costs may change in the new year.", "Until 31 December each figure is about a fifth lower.")])
b = b.replace("with Black Friday on 27 November bringing more cuts, and again in January clearance sales", "around Black Friday, and again in late-winter clearance sales").replace("Our [Black Friday guides](/black-friday/) cover other home buys.", "Our [Boxing Day sales guide](/guides/boxing-day-sales-2026-uk/) covers other home buys.")
b = re.sub(r"Half an hour of pre-heating a double costs under 1p\.", "Half an hour of pre-heating a double costs just over 1p.", b)
save("electric-blanket-deals-uk", "Electric blanket deals UK: best prices today and what they cost to run", "Electric Blanket Deals UK 2027: Prices & Running Costs", "Electric blanket deals UK: double and king-size blankets and heated throws on Amazon today, plus the cost per hour at the January 2027 price cap.",
 f"**Short answer (checked {{{{checked}}}}): the best electric blanket deal on Amazon is the Slumberdown Sleepy Nights king size at {P('B08556GCYR')}. The Silentnight double is {P('B00B0KJ3F2')}, and the best heated throw for the sofa is the Sensio at {P('B0CRHYLZH1')}.**\n\nA double electric blanket costs about 2p an hour on full, even after electricity rises to 32.69p per kWh on 1 January 2027. A heated throw costs about 4p.",
 [card("Slumberdown Sleepy Nights electric blanket, king size", "B08556GCYR", "Best king size", "great", "A king-size blanket for less than many doubles."),
  card("Silentnight Comfort Control electric blanket, double", "B00B0KJ3F2", "Best double", "great", "Three heat settings and overheat protection. No timer, so turn it off before you sleep."),
  card("SensioHome Luxury Heated Throw", "B0CRHYLZH1", "Best throw", "great", "Soft flannel throw for the sofa."),
  card("Slumberdown Elegantly Warm heated throw", "B0HNKGTZSJ", "Six heat settings", "good", "A plush throw from a familiar bedding brand."),
  card("Carmen Core fleece electric heated throw", "B09JSY9FLX", "Nine heat settings", "good", "Can be used as a throw or an over blanket."),
  card("Silentnight Luxury Super Cosy heated throw", "B0DGM1QQFM", "Thick and soft", "good", "Chunky knit look, so it doesn't look like a heated throw.")],
 b, p["tags"], new=False)
