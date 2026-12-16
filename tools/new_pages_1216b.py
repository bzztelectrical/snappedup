# 16 Dec 2026 evening: 15 new pages (GTA 6, LED masks, IPL, SAD lamps, air purifiers, mini projectors, 43/50-inch TVs, Venu 3 vs 4,
# COROS Pace 3 vs 4, Mac mini M4 vs M6, DJI minis, nutribullet vs Ninja, three Boxing Day price pages) + 2 rebuilds.
# No browser this run: every price is data/amz-prices.json dated 16 Dec (asserted). Text uses live {{p:}} / {{range:}} tokens.
import json, re
D = json.load(open("data/amz-prices.json")); BY = {}
for v in D.values():
    a = v.get("asin")
    if a and (a not in BY or v["at"] > BY[a]["at"]): BY[a] = v
P = lambda a: "{{p:" + a + "}}"
R = lambda a: "{{range:" + a + "}}"
LIVE = " Amazon price refreshed every morning."
def hist(a): return {x[0]: x[1] for v in D.values() for x in v.get("h", []) if len(x) > 2 and x[2] == a}
G = lambda n: f"£{n:,.2f}".replace(".00", "")
def target(a): h = hist(a); assert len(h) >= 4, ("too few checks for a 'lowest' claim", a); return min(h.values())
def card(n, a, v, l, note, **k):
    x = BY[a]; assert x["at"][:10] == "2026-12-16", (a, x["at"]); assert not re.search(r"renewed|refurb|\(Re", x["title"], re.I), x["title"]
    w = [t for t in re.sub(r"[^a-z0-9 ]", " ", n.lower()).split() if len(t) > 2]; t = x["title"].lower(); assert sum(q in t for q in w) / len(w) > .45, (n, x["title"])
    return {"name": n, "retailer": "Amazon", "price": x["p"], "url": f"https://www.amazon.co.uk/dp/{a}", "verdict": v, "verdictLevel": l, "note": note + LIVE, **k}
NEW = []
def save(slug, title, seo, desc, intro, deals, body, tags, new=True):
    f = f"content/posts/guide-{slug}.json"
    p = {"type": "guide", "date": "2026-12-16"} if new else json.load(open(f))
    p.update(updated="2026-12-16", slug=slug, tags=tags, title=title, seoTitle=seo, description=desc, intro=intro, deals=deals, body=body)
    assert len(seo) <= 65 and 70 <= len(desc) <= 160, (slug, len(seo), len(desc))
    assert len(re.findall(r"(?m)^### .+\?$", body)) >= 3, slug
    for a in re.findall(r"\{\{(?:p|range):([A-Z0-9]{10})\}\}", intro + body): assert a in json.dumps(deals), (slug, a)
    json.dump(p, open(f, "w"), indent=2, ensure_ascii=False); NEW.append(slug)
def page(slug, title, seo, desc, lead, more, picks, body, faqs, see, tags, new=True):
    buy = "\n".join(f"- **{v}:** {n} ({P(a)})." for n, a, v, l, note in picks)
    save(slug, title, seo, desc, f"**Short answer (checked {{{{checked}}}}): {lead}**\n\n{more}", [card(*x) for x in picks],
         f"## Which to buy\n\n{buy}\n\n{body}\n\n## FAQs\n\n" + "\n\n".join(f"### {q}\n\n{a}" for q, a in faqs) + "\n\nSee also: " + ", ".join(f"[{t}](/guides/{s}/)" for t, s in see) + ".", tags, new)

# 1 GTA 6
page("gta-6-ps5-price-uk", "GTA 6 on PS5: UK price today and what's in the box", "GTA 6 PS5 Price UK Today & What's Really in the Box",
 "GTA 6 on PS5: today's Amazon UK price, why the boxed copy has a code instead of a disc, how much space it needs and what to buy with it.",
 f"the boxed PS5 copy of Grand Theft Auto VI is {P('B0H25M1QJS')} on Amazon, against £69.99 as a download from the PlayStation Store. There's no disc in the box: you get a download code.",
 "It came out on 19 November 2026 on PS5 and Xbox Series X and S. It's rated PEGI 18, so it isn't a present for a child.",
 [("Grand Theft Auto VI, PS5 (code in box)", "B0H25M1QJS", "Cheapest boxed copy we track", "great", "A box to wrap, with a download code inside. PEGI 18."),
  ("PlayStation Store gift card, £50", "B01LWQ3JQ3", "If you're not sure they have it", "good", "Goes towards the download or anything else in the store. UK accounts only."),
  ("PlayStation DualSense controller, Cosmic Red", "B094WRT8PD", "Spare controller", "good", "For anyone whose first controller is worn out.")],
 """## Boxed copy or download?

- **Boxed copy:** usually a few pounds cheaper and something to wrap. The box has a code, an empty disc holder and a poster. You can't lend it or sell it on once the code is used.
- **Download:** the standard edition is £69.99 and the Ultimate Edition £89.99 in the PlayStation and Xbox stores.

Either way, the whole game has to be downloaded. PlayStation lists it at 212GB, so clear some space and start the download on Christmas Eve if it's a present.

## Check before you buy

1. **Which console?** A PS5 code won't work on Xbox. There's no PC version.
2. **Who sells it?** Buy from Amazon or another shop you know. There have been reports of codes that were already used, and a shop has to replace or refund a code that doesn't work.
3. **Don't buy second-hand.** A used code is worthless.""",
 [("Is GTA 6 on disc?", "No. The boxed version for PS5 and Xbox has a download code instead of a disc."),
  ("How much is GTA 6 in the UK?", f"{P('B0H25M1QJS')} for the boxed PS5 version on Amazon today. The download is £69.99, and the Ultimate Edition is £89.99."),
  ("Will GTA 6 be cheaper on Boxing Day?", "A big cut is unlikely so soon after launch. Shops have been competing by a few pounds, so anything under £60 for a genuine boxed copy would be a good price."),
  ("What age is GTA 6 for?", "It's rated PEGI 18, so shops shouldn't sell it to anyone younger.")],
 [("PS5 stock in the UK", "ps5-stock-uk"), ("PS5 deals", "ps5-black-friday-deals-2026"), ("PS5 games deals", "ps5-games-deals-uk"), ("PS5 accessories", "ps5-accessories-uk"), ("gifts for gamers", "gifts-for-gamers-uk")], ["tech", "gaming"])

# 2 LED masks
page("led-face-mask-deals-uk", "LED face mask deals UK: Shark CryoGlow vs Philips ReAura vs CurrentBody", "LED Face Masks UK: Shark vs Philips vs CurrentBody Prices",
 "Shark CryoGlow, Philips ReAura or CurrentBody Series 2? Light wavelengths, minutes per session and today's Amazon UK prices for LED face masks.",
 f"the Philips ReAura is the cheapest of the three big names at {P('B0H1MVGMNF')} on Amazon, against a £349.99 full price. The Shark CryoGlow is {P('B0DFWZQ1TQ')} and adds under-eye cooling. CurrentBody's Series 2 is {P('B0DHRW819R')}.",
 "Red and near-infrared light have the most evidence behind them. Blue light for spots has less. All of them need weeks of regular use, so only buy one if you'll stick with it.",
 [("Philips ReAura LED face mask", "B0H1MVGMNF", "Cheapest of the three", "great", "Red, near-infrared and blue light. Splits into face, eye and neck pieces."),
  ("Shark CryoGlow LED face mask", "B0DFWZQ1TQ", "Shortest sessions", "good", "Red, near-infrared and blue light, plus cooling pads under the eyes."),
  ("CurrentBody LED face mask, Series 2", "B0DHRW819R", "Anti-ageing only", "good", "Red, near-infrared and deep near-infrared. No blue light, so it isn't the one for spots.")],
 f"""## Shark vs Philips vs CurrentBody

- **Philips ReAura:** blue 415nm, red 630nm, near-infrared 830nm. 10 minutes for the anti-ageing and blemish programmes, every other day. Soft silicone with a separate controller.
- **Shark CryoGlow:** blue 415nm, red 630nm, near-infrared 830nm. 6 or 8 minutes a day for eight weeks, then 4 minutes a day. Rigid mask with under-eye cooling.
- **CurrentBody Series 2:** red 633nm, near-infrared 830nm, deep near-infrared 1072nm. 10 minutes, three to five times a week.

## What they've cost on our daily checks

- **Philips ReAura:** {R('B0H1MVGMNF')}
- **Shark CryoGlow:** {R('B0DFWZQ1TQ')}
- **CurrentBody Series 2:** {R('B0DHRW819R')}

## Who should check with a doctor first

Speak to a pharmacist or GP before using one if you take medicine or use skincare that makes your skin sensitive to light, or if you have an eye or skin condition. Use the eye protection that comes with the mask, especially with blue light.""",
 [("Do LED face masks work?", "They can help with fine lines and mild spots if you use them regularly for weeks. The best evidence is for red and near-infrared light. Results are gradual and differ from person to person."),
  ("Which LED mask is best for acne?", "Choose one with blue light: the Shark CryoGlow or the Philips ReAura. The CurrentBody Series 2 doesn't have it. The evidence for blue light is weaker than for red, and a pharmacist can suggest cheaper treatments to try first."),
  ("Is the Shark CryoGlow ever cheaper?", f"On our daily Amazon checks it has been {R('B0DFWZQ1TQ')}, so it hasn't moved in the Christmas sales."),
  ("How long before you see results?", "Philips suggests at least eight weeks for its anti-ageing programme and four for blemishes. Shark's main programme is eight weeks.")],
 [("beauty gift sets", "beauty-gift-sets-uk"), ("hair dryer deals", "hair-dryer-deals-uk"), ("IPL hair removal prices", "braun-vs-philips-lumea-ipl-uk"), ("gifts for women who have everything", "gifts-for-women-who-have-everything-uk")], ["beauty"])

# 3 IPL
page("braun-vs-philips-lumea-ipl-uk", "Braun Silk-expert Pro 5 vs Philips Lumea 9000: which IPL to buy (UK)", "Braun Silk-expert Pro 5 vs Philips Lumea 9000 UK: Which IPL?",
 "Braun Silk-expert Pro 5 or Philips Lumea 9000 for IPL hair removal at home? How they differ, who can't use IPL and today's Amazon UK prices.",
 f"the Braun Silk-expert Pro 5 is cheaper today at {P('B07N1GCPC9')}, against {P('B0H2DT5TJ9')} for the Philips Lumea 9000. Buy the Braun for speed on legs. Buy the Philips if you want different heads for the face, underarms and bikini line.",
 "Check the skin and hair chart first. IPL needs a contrast between dark hair and lighter skin, so it doesn't work for everyone.",
 [("Braun IPL Silk-expert Pro 5 (PL5137)", "B07N1GCPC9", "Cheaper and quick on legs", "great", "Rated for 400,000 flashes. Plugs into the mains."),
  ("Philips Lumea 9000 IPL", "B0H2DT5TJ9", "Better for smaller areas", "good", "Comes with attachments shaped for different areas. Check the listing for which are included.")],
 f"""## The main differences

- **Speed:** Braun says a full-body session takes about 10 minutes. Both have a gliding mode for legs.
- **Schedule:** Braun recommends one session every two weeks for six sessions, then top-ups.
- **Attachments:** the Lumea range uses separate curved heads for different areas. Braun relies on one main head plus a precision head, depending on the set.
- **Skin sensor:** both read your skin tone and set the strength of the flash.

## Who shouldn't use IPL

- People with very dark skin, because the skin can absorb the light and burn
- People with white, grey, red or very light blonde hair, because it won't work
- Anyone who is pregnant or breastfeeding: manufacturers advise against it because it hasn't been tested
- On tattoos, moles, dark spots, or recently tanned skin

Read the full list in the manual, and ask a pharmacist if you take medicine that makes you sensitive to light.

## What they've cost on our daily checks

- **Braun Silk-expert Pro 5:** {R('B07N1GCPC9')}
- **Philips Lumea 9000:** {R('B0H2DT5TJ9')}""",
 [("Is Braun or Philips better for IPL?", "Braun for quick sessions on legs and a lower price today. Philips for shaped attachments on the face, underarms and bikini line."),
  ("Is IPL permanent?", "No. It reduces hair growth for as long as you keep up the top-up sessions, and hair can grow back if you stop."),
  ("Does IPL work on blonde or grey hair?", "Not on grey, white, red or very light blonde hair. There isn't enough pigment for the light to work on."),
  ("When should I start IPL for summer?", "January or February. The first course takes about three months, and you shouldn't treat tanned skin.")],
 [("LED face masks", "led-face-mask-deals-uk"), ("electric shaver deals", "electric-shaver-deals-uk"), ("January sales 2027", "january-sales-2027-uk")], ["beauty"])

# 4 SAD lamps
page("sad-lamp-deals-uk", "SAD lamp deals UK: Lumie and Beurer light therapy lamps", "SAD Lamps UK: Lumie vs Beurer Prices & What to Look For",
 "SAD lamps on Amazon UK: today's Lumie and Beurer prices, why 10,000 lux matters and how a light therapy lamp differs from a sunrise alarm clock.",
 f"the cheapest SAD lamp we'd look at is the Lumie Vitamin L at {P('B073P2WNDS')} on Amazon. The bigger Beurer TL 95 is {P('B0BTZ972BL')}. A sunrise alarm such as the Lumie Glow 150 ({P('B07HWGS78Y')}) wakes you gently, but it isn't bright enough to be a SAD lamp.",
 "The NHS says 10,000 lux is standard for a light box, and that it should be UV-free with a UKCA or CE mark.",
 [("Lumie Vitamin L SAD light", "B073P2WNDS", "Cheapest proper SAD lamp", "great", "Slim enough for a desk. Made for light therapy."),
  ("Beurer TL 95 SAD lamp", "B0BTZ972BL", "Bigger and brighter", "good", "Listed at 14,000 lux and as a medical device."),
  ("Lumie Bodyclock Glow 150 wake-up light", "B07HWGS78Y", "For dark mornings", "good", "A sunrise alarm clock, not a SAD lamp."),
  ("Lumie Bodyclock Shine 300 wake-up light", "B07FTPFWBH", "Sunrise alarm with radio", "good", "More sounds than the Glow 150. Also not a SAD lamp.")],
 """## SAD lamp or sunrise alarm?

- **SAD lamp:** a very bright light you sit near during the day, usually in the morning. Look for 10,000 lux.
- **Sunrise alarm:** a bedside light that brightens slowly before your alarm. It makes waking in the dark easier but is far dimmer.

## Do SAD lamps work?

The NHS says there isn't enough evidence to be sure, which is why they aren't usually available on the NHS. It also says many people find they help. So buy from a shop with an easy return, use it as the instructions say, and see how you feel.

**Speak to a GP first** if you have an eye condition or take medicine that makes you sensitive to light. If low mood is affecting your daily life, a GP can help with treatments that are better proven than a lamp.

## Check the distance

A lamp's lux figure only applies at a certain distance, and it's often quite close. Check that distance on the listing before you compare two lamps.""",
 [("How many lux should a SAD lamp be?", "10,000 lux is the standard, according to the NHS. Check how close you have to sit to get it."),
  ("Can I use a normal bright lamp instead?", "No. Ordinary room lighting is usually only a few hundred lux, far below a light box."),
  ("Is a Lumie Bodyclock a SAD lamp?", "No. Bodyclocks are sunrise alarm clocks. Lumie's light therapy lamps, such as the Vitamin L, are separate products."),
  ("When are SAD lamps cheapest?", "Demand is highest from October to February, so spring can be cheaper. If you want one for this winter, waiting defeats the point.")],
 [("sunrise alarm clocks", "sunrise-alarm-clock-deals-uk"), ("cheapest way to keep warm", "cheapest-way-to-keep-warm-uk"), ("January sales 2027", "january-sales-2027-uk")], ["home"])

# 5 Air purifiers
page("air-purifier-deals-uk", "Air purifier deals UK: Levoit, Philips and Dyson prices", "Air Purifier Deals UK: Levoit, Philips & Dyson Prices Today",
 "Air purifier prices on Amazon UK today: Levoit Core Mini, Philips 600 and 900, Dyson HushJet. Which suits your room and which to wait for.",
 f"for a small bedroom, buy the Levoit Core Mini at {P('B0CG1N11DV')} on Amazon. For a living room, wait on the Philips 600 Series: it's {P('B0CCF2KFHR')} today but was {G(target('B0CCF2KFHR'))} earlier this week.",
 "Air purifiers catch dust, pollen and pet dander. They don't remove damp, so for condensation or mould you need a dehumidifier.",
 [("Levoit Core Mini air purifier", "B0CG1N11DV", "Small bedroom", "great", "Small, quiet and cheap. Too small for a living room."),
  ("Philips Air Purifier 600 Series", "B0CCF2KFHR", "Wait for it to drop", "wait", "Made for rooms up to 44m². It has been about £40 cheaper this week."),
  ("Philips Air Purifier 900 Series", "B0DJPL8V7K", "Large rooms", "wait", "For rooms up to 65m². We recorded it at £99.99 on 14 December."),
  ("Dyson HushJet Purifier Compact", "B0G3X45QNJ", "Quiet and compact", "good", "Looks smart and runs quietly, but you pay for the name."),
  ("MeacoDry Arete One 20L dehumidifier and purifier", "B093TK2M7F", "Damp and dust together", "good", "A dehumidifier with a HEPA filter, for homes with condensation.")],
 f"""## What they've cost on our daily checks

- **Levoit Core Mini:** {R('B0CG1N11DV')}
- **Philips 600 Series:** {R('B0CCF2KFHR')}
- **Dyson HushJet Compact:** {R('B0G3X45QNJ')}

## How to choose

1. **Match the room.** The room size on the box is usually a best case. Buy one rated for more than your room so it can run on a quieter setting.
2. **Compare CADR.** The clean air delivery rate tells you how fast it cleans. Higher is faster.
3. **Look for real HEPA.** "HEPA-type" and "HEPA-style" don't promise the same standard.
4. **Add up the filters.** Check the price of a replacement filter and how often you need one. A cheap purifier with dear filters isn't cheap.

Which? puts electricity at about £6 to £45 a year, based on 12 hours a day on the highest setting.""",
 [("Do air purifiers help with allergies?", "Which? says a HEPA purifier may ease allergy symptoms, especially if you also vacuum regularly and keep pets out of the bedroom."),
  ("Do air purifiers get rid of mould?", "They can catch spores in the air, but they don't fix the cause. Deal with the damp first: a dehumidifier and better ventilation help more."),
  ("Where should I put an air purifier?", "In the room where you spend most time, usually the bedroom, with space around it so air can flow."),
  ("What is a good price for a Philips 600 Series air purifier?", f"About {G(target('B0CCF2KFHR'))}. That's the lowest we've recorded this December.")],
 [("dehumidifier deals", "dehumidifier-deals-uk"), ("cheapest way to keep warm", "cheapest-way-to-keep-warm-uk"), ("robot vacuum deals", "robot-vacuum-deals-uk"), ("gifts for new homeowners", "gifts-for-new-homeowners-uk")], ["home"])

# 6 Mini projectors
page("mini-projector-deals-uk", "Mini projector deals UK: Nebula, XGIMI, Aurzen and JMGO", "Mini Projector Deals UK: Nebula Capsule 3 vs XGIMI MoGo 2 Pro",
 "Best mini projectors on Amazon UK today: Nebula Capsule 3 vs XGIMI MoGo 2 Pro, Aurzen ZIP and a 4K JMGO, with prices checked every morning.",
 f"the Nebula Capsule 3 is the mini projector to buy today at {P('B0CKMRCZ1Q')} on Amazon: 1080p, the size of a drinks can and with its own battery. The XGIMI MoGo 2 Pro is brighter, but wait: it's {P('B0FCL79PGS')} today and was {G(target('B0FCL79PGS'))} earlier this month.",
 "Mini projectors need a dark room. In daylight, any TV at this price looks better.",
 [("Nebula Capsule 3 mini projector", "B0CKMRCZ1Q", "Best portable", "great", "1080p with a battery, so it works in a tent or garden."),
  ("XGIMI MoGo 2 Pro projector", "B0FCL79PGS", "Wait for it to drop", "wait", "Brighter than the Capsule 3, but it needs a plug or power bank."),
  ("Aurzen ZIP tri-fold projector", "B0FJ2C2KDY", "Fits in a pocket", "good", "Folds flat for travel. Better for phone clips than film night."),
  ("JMGO N1S Ultimate 4K projector", "B0H3T8JNP2", "To replace a TV", "good", "Triple-laser 4K and far brighter. A home projector more than a portable one.")],
 f"""## Nebula Capsule 3 or XGIMI MoGo 2 Pro?

RTINGS tested both and rated the XGIMI slightly higher because it's brighter. It found the Nebula easier to carry, because the battery is built in. So:

- **You'll move it around or use it outdoors:** Nebula
- **It will stay near a plug:** XGIMI, at the right price

## What they've cost on our daily checks

- **Nebula Capsule 3:** {R('B0CKMRCZ1Q')}
- **XGIMI MoGo 2 Pro:** {R('B0FCL79PGS')}
- **Aurzen ZIP:** {R('B0FJ2C2KDY')}

## Watch out for cheap projectors

Many £50 to £100 projectors claim "4K support" and thousands of lumens. That often means they accept a 4K signal but show it in far lower detail. Look for the **native resolution** (1080p or better) and for brightness in **ANSI or ISO lumens**. If neither is listed, skip it.""",
 [("Are mini projectors any good?", "Yes for film nights in a dark room. They're too dim for daytime TV, and the built-in speakers are small."),
  ("How many lumens do I need?", "200 ANSI lumens is enough for a dark bedroom. For a room with some light, you need far more, which means a full-size projector."),
  ("Can I plug a Fire TV Stick into a mini projector?", "Yes, if it has an HDMI port. Both the Nebula Capsule 3 and XGIMI MoGo 2 Pro do."),
  ("Do I need a screen?", "No. A plain white wall works well. A screen gives a slightly cleaner picture.")],
 [("Fire TV Stick deals", "fire-tv-stick-deals-uk"), ("TV deals", "tv-black-friday-deals-2026"), ("Bluetooth speaker deals", "bluetooth-speaker-deals-uk"), ("gifts for men who have everything", "gifts-for-men-who-have-everything-uk")], ["tech"])

# 7 43 and 50-inch TVs
page("43-inch-tv-deals-uk", "43-inch and 50-inch TV deals UK: cheapest 4K TVs today", "43 Inch TV Deals UK: Cheapest 43 & 50 Inch 4K TVs Today",
 "The cheapest 43-inch and 50-inch 4K TVs on Amazon UK today, from Samsung, Hisense, LG and Amazon Ember, with prices checked every morning.",
 f"the cheapest 43-inch 4K TV we track on Amazon is the Samsung U7000H at {P('B0GYZC811C')}. The cheapest 50-inch is the LG UA74 at {P('B0H9T6RNG5')}.",
 "If the wall and the budget allow it, buy the 50-inch. A 43-inch TV suits a bedroom, kitchen or small flat.",
 [("Samsung 43-inch U7000H 4K TV", "B0GYZC811C", "Cheapest 43-inch", "great", "Simple 4K TV with Samsung's own apps."),
  ("Amazon Ember 43-inch 4-Series 4K TV", "B0DFNW3BRR", "Fire TV built in", "good", "No streaming stick needed. Works with Alexa."),
  ("Hisense 43-inch E6 4K TV (43E6STUK)", "B0GV56B1FX", "43-inch alternative", "good", "Another plain 4K set at about the same price."),
  ("LG 50-inch UA74 4K TV", "B0H9T6RNG5", "Cheapest 50-inch", "great", "LG's menus and a 60Hz screen. Fine for TV and films."),
  ("Amazon Ember 50-inch 4-Series 4K TV", "B0DFNB2JCM", "50-inch with Fire TV", "great", "Was £499.99 until 13 December."),
  ("Amazon Ember 50-inch QLED TV", "B0DD29WRFH", "Better picture", "good", "QLED screen with richer colour than the 4-Series.")],
 f"""## 43 or 50 inch: which size?

- **43 inch:** about 96cm wide. Best if you sit up to about 1.5 to 2 metres away.
- **50 inch:** about 112cm wide. Best at about 2 metres.
- **Further back than that:** look at [55-inch TVs](/guides/55-inch-tv-deals-uk/) instead. The cheapest don't cost much more.

Measure the stand as well as the wall. Many TVs have feet near the edges, so a narrow unit may not fit.

## What they've cost on our daily checks

- **Samsung 43-inch U7000H:** {R('B0GYZC811C')}
- **Hisense 43-inch E6:** {R('B0GV56B1FX')}
- **LG 50-inch UA74:** {R('B0H9T6RNG5')}
- **Amazon Ember 50-inch 4-Series:** {R('B0DFNB2JCM')}""",
 [("What is the cheapest 43-inch 4K TV in the UK?", f"Of the ones we track on Amazon, the Samsung U7000H at {P('B0GYZC811C')}."),
  ("Is a 43-inch TV big enough for a living room?", "For a small one, yes. If you sit more than two metres away, a 50 or 55-inch will be easier to watch."),
  ("Are 43-inch TVs good for gaming?", "These budget sets are 60Hz, which is fine for casual play. A PS5 or Xbox Series X at 120Hz needs a 120Hz screen, which starts at larger sizes or gaming monitors."),
  ("Will small TVs be cheaper on Boxing Day?", "Perhaps by a little. Budget 4K TVs are already close to their lowest and the cheapest sell out first.")],
 [("55-inch TV deals", "55-inch-tv-deals-uk"), ("65-inch TV deals", "65-inch-tv-deals-uk"), ("Boxing Day TV prices to beat", "boxing-day-tv-deals-uk"), ("Fire TV Stick deals", "fire-tv-stick-deals-uk"), ("soundbar deals", "soundbar-deals-uk")], ["tv"])

# 8 Venu 3 vs 4
page("garmin-venu-3-vs-venu-4-uk", "Garmin Venu 3 vs Venu 4: which to buy (UK)", "Garmin Venu 3 vs Venu 4 UK: Differences & Which to Buy",
 "Garmin Venu 3 or Venu 4? GPS, battery life, torch and training tools compared, with today's Amazon UK prices for both and cheaper Garmins.",
 f"buy the Venu 4. The 41mm is {P('B0FRG54M5R')} on Amazon today, against {P('B0CDC6H66Y')} for the older 45mm Venu 3, and it adds more accurate GPS, a torch and much better training tools. Pick the Venu 3 if you want the bigger screen and longer battery for the money.",
 f"The Venu 4 41mm fell from £321.20 to £270 on Amazon on 16 December. If it has gone back up, the Venu 3 is the better value.",
 [("Garmin Venu 4, 41mm", "B0FRG54M5R", "Best buy today", "great", "Dual-band GPS, torch and full training tools. About 10 days' battery."),
  ("Garmin Venu 3, 45mm", "B0CDC6H66Y", "Bigger screen, longer battery", "good", "About 14 days' battery. No torch or dual-band GPS."),
  ("Garmin Vivoactive 6", "B0FHBYJCS9", "Cheaper all-rounder", "great", "Most of the health tracking for much less. No speaker for calls."),
  ("Garmin Venu Sq 2", "B0B7MSV1YX", "Cheapest Venu", "good", "Square screen and the basics, from an older range."),
  ("Garmin Venu X1", "B0GF446459", "Thin with a huge screen", "good", "A 2-inch screen in a very slim case. Battery life is shorter.")],
 f"""## Venu 3 vs Venu 4: the differences

- **GPS:** the Venu 4 uses dual-band GPS, which is more accurate near tall buildings and trees. The Venu 3 doesn't.
- **Battery:** Venu 3 45mm 14 days, Venu 4 45mm 12 days, both 41mm sizes 10 days.
- **Torch:** only the Venu 4 has one.
- **Training:** the Venu 4 adds training load, race predictor, lactate threshold and pacing tools.
- **Weight:** the Venu 3 is lighter: 47g against 56g in the 45mm size, with the strap.
- **The same on both:** AMOLED touchscreen, speaker and microphone for calls, ECG.

**Check the size.** The Venu 4 at this price is the 41mm. The Venu 3 is the 45mm.

## What they've cost on our daily checks

- **Venu 4 41mm:** {R('B0FRG54M5R')}
- **Venu 3 45mm:** {R('B0CDC6H66Y')}
- **Vivoactive 6:** {R('B0FHBYJCS9')}""",
 [("Is the Garmin Venu 4 worth it over the Venu 3?", "Yes when they're within about £50 of each other, as they were on 16 December. If the gap is bigger than that, the Venu 3 is still a very good watch."),
  ("Is the Venu 4 good for running?", "Yes. It has the training tools the Venu 3 lacked. If running is your main sport, look at a Forerunner 265 instead."),
  ("Can you take calls on a Garmin Venu?", "Yes on the Venu 3 and Venu 4, when your phone is nearby. The Vivoactive 6 has no speaker or microphone."),
  ("Does the Garmin Venu work with iPhone?", "Yes, with both iPhone and Android. You can't reply to texts from the watch on an iPhone.")],
 [("Garmin deals", "garmin-deals-uk"), ("Garmin vs Apple Watch", "garmin-vs-apple-watch-uk"), ("Forerunner 70 vs 165 vs 265", "garmin-forerunner-70-vs-165-vs-265-uk"), ("Fitbit vs Garmin", "fitbit-vs-garmin-uk")], ["fitness", "tech"])

# 9 COROS
page("coros-pace-3-vs-pace-4-uk", "COROS Pace 3 vs Pace 4: which to buy (UK)", "COROS Pace 3 vs Pace 4 UK: Differences & Which to Buy",
 "COROS Pace 3 or Pace 4? Screen, battery life and weight compared, with today's Amazon UK prices and how they stack up against Garmin.",
 f"spend the extra on the Pace 4. It's {P('B0FYGTCX83')} on Amazon against {P('B0D6VRD4SB')} for the Pace 3, and you get a bright AMOLED screen and about twice the battery life when recording with GPS. The Pace 3 is still the choice if you prefer a screen that's always on and easy to read in sunlight.",
 f"On a tighter budget, the Garmin Forerunner 165 is {P('B0CT3SGHXL')} and has an AMOLED screen too.",
 [("COROS Pace 4", "B0FYGTCX83", "Best buy", "great", "AMOLED screen, up to 31 hours of dual-band GPS and 32g with the nylon band."),
  ("COROS Pace 3", "B0D6VRD4SB", "Cheaper", "good", "Always-on screen that's clear in sunlight. 30g with the nylon band."),
  ("Garmin Forerunner 165", "B0CT3SGHXL", "Cheapest here", "great", "AMOLED screen and Garmin's app, for less than either COROS."),
  ("Garmin Forerunner 70", "B0H1FBRQD9", "Garmin's newer basic model", "good", "Simple running watch with an AMOLED screen.")],
 """## Pace 3 vs Pace 4: the differences

- **Screen:** both are 1.2 inches. The Pace 4 is AMOLED, so it's brighter and more colourful. The Pace 3 uses a reflective screen that's dimmer indoors.
- **Battery as a watch:** Pace 4 up to 19 days (6 with the screen always on), Pace 3 up to 15 days.
- **Battery with dual-band GPS:** Pace 4 up to 31 hours, Pace 3 up to 15 hours.
- **Weight:** 32g and 30g with nylon bands, so you won't feel the difference.
- **Extras on the Pace 4:** a microphone for voice notes and an extra button.

Both have dual-band GPS, training plans and breadcrumb navigation, with no subscription. The Pace 3 is being phased out, so the Pace 4 should get updates for longer.

## COROS or Garmin?

COROS gives you more battery for the money and a simple app. Garmin has more smartwatch features, more models in UK shops and a bigger community. For a first running watch, the Forerunner 165 is hard to beat at today's price.""",
 [("Is the COROS Pace 4 worth the upgrade from the Pace 3?", "If you run ultras or want a brighter screen, yes. If your Pace 3 still does what you need, there's no rush."),
  ("Does the COROS Pace 4 need a subscription?", "No. The COROS app and training plans are free."),
  ("Can the COROS Pace play Spotify?", "No. You can load your own MP3 files, but there's no Spotify. For that, look at the music version of a Garmin Forerunner."),
  ("Which is better for a marathon, COROS or Garmin?", "Either will last the distance easily. Choose by app and screen. Garmin's 265 adds training readiness.")],
 [("Garmin deals", "garmin-deals-uk"), ("Forerunner 70 vs 165 vs 265", "garmin-forerunner-70-vs-165-vs-265-uk"), ("gifts for runners", "gifts-for-runners-uk"), ("smartwatch deals", "smartwatch-deals-uk")], ["fitness", "tech"])

# 10 Mac mini
page("mac-mini-m4-vs-m6-uk", "Mac mini M4 vs M6: which to buy (UK)", "Mac Mini M4 vs M6 UK: Is the New One Worth the Extra?",
 "Mac mini M4 or M6? Speed, ports and UK prices compared, with today's Amazon prices and who should still buy the older M4.",
 f"buy the Mac mini M4 while it's still around. It's {P('B0DSV17HR4')} on Amazon, against {P('B0HGGLYV4H')} for the M6, and it's fast enough for office work, photos and light video editing. Get the M6 for heavy video, 3D or running AI tools on your own Mac.",
 "Apple sells the M6 from £899 with 16GB of memory and 256GB of storage. Amazon's listing may be a bigger storage size, so check which one is selected.",
 [("Apple Mac mini M4 (16GB, 256GB)", "B0DSV17HR4", "Best value", "great", "10-core CPU and GPU with 16GB of memory."),
  ("Apple Mac mini M6 (16GB)", "B0HGGLYV4H", "For heavy work", "good", "12-core CPU and GPU, Wi-Fi 7 and faster Ethernet."),
  ("Apple Magic Mouse (USB-C)", "B0DL6KSW78", "If you need a mouse", "good", "The Mac mini comes without one. Any Bluetooth mouse works.")],
 f"""## Mac mini M4 vs M6: the differences

- **Processor:** 12 cores on the M6, 10 on the M4. Early tests put the M6 about 25% ahead on single tasks and nearly 50% ahead when all cores are busy.
- **Graphics:** 12 cores against 10, and about 60% faster in an early test.
- **Wireless:** the M6 has Wi-Fi 7 and Bluetooth 6. The M4 has Wi-Fi 6E and Bluetooth 5.3.
- **Wired network:** 2.5Gb on the M6, 1Gb on the M4.
- **The same on both:** the size, the port layout and 16GB of memory as standard.

## What you need to add

A Mac mini is just the computer. You'll need a monitor with HDMI or USB-C, a keyboard and a mouse. If you have none of those, price up a [MacBook](/guides/macbook-neo-vs-macbook-air-uk/) too, because it may cost less overall.

## What they've cost on our daily checks

- **Mac mini M4:** {R('B0DSV17HR4')}
- **Mac mini M6:** {R('B0HGGLYV4H')}""",
 [("Is the Mac mini M4 still worth buying?", "Yes. It's quick, quiet and has 16GB of memory. It's the better buy for everyday work as long as it stays well below the M6."),
  ("Why is the new Mac mini more expensive?", "Apple raised the starting price. The M4 launched at £599 in October 2024, and the M6 starts at £899."),
  ("Is 256GB enough on a Mac mini?", "For documents and browsing, yes. For photos and video, add an external SSD. It costs much less than Apple's storage upgrades."),
  ("Will the Mac mini be cheaper on Boxing Day?", f"The M4 has been {R('B0DSV17HR4')} on our checks, so don't expect a big fall.")],
 [("MacBook Neo vs MacBook Air", "macbook-neo-vs-macbook-air-uk"), ("Apple deals", "apple-deals-uk"), ("laptop deals", "laptop-deals-uk"), ("gaming monitor deals", "gaming-monitor-deals-uk")], ["tech", "apple"])

# 11 DJI
page("dji-mini-4k-vs-mini-4-pro-uk", "DJI Mini 4K vs Mini 4 Pro: which drone to buy (UK)", "DJI Mini 4K vs Mini 4 Pro UK: Which to Buy + 2026 Rules",
 "DJI Mini 4K or Mini 4 Pro? What the extra money buys, today's Amazon UK prices and the CAA IDs you need before you fly either one.",
 f"for a first drone, buy the DJI Mini 4K. The Fly More Combo with three batteries is {P('B0CXJBF6NQ')} on Amazon. The Mini 4 Pro is {P('B0CFF38HMJ')} with one battery, and worth it if you want obstacle sensors and a drone that can follow you.",
 "Both need paperwork. Since January 2026, anyone flying a drone of 100g or more in the UK needs a Flyer ID, and a drone with a camera needs an Operator ID as well.",
 [("DJI Mini 4K drone, Fly More Combo", "B0CXJBF6NQ", "Best first drone", "great", "Three batteries, so you get a proper session out of it."),
  ("DJI Mini 4 Pro drone (RC-N2)", "B0CFF38HMJ", "Safer and cleverer", "good", "Obstacle sensing and subject tracking. One battery in this set."),
  ("DJI Osmo Pocket 3 camera, Creator Combo", "B0CG19FGQ5", "If you mostly film on foot", "good", "Smooth handheld video with no flying rules to learn.")],
 """## Mini 4K vs Mini 4 Pro: the differences

- **Avoiding crashes:** the Mini 4 Pro senses obstacles all around it. The Mini 4K doesn't, so keep it away from trees.
- **Following you:** the Mini 4 Pro can track a person or bike. The Mini 4K can't.
- **Video:** both film in 4K. The Mini 4 Pro has a better sensor, smoother high frame rates and true vertical video.
- **Weight:** both are just under 250g.

## UK rules before you fly

1. **Flyer ID:** for anyone flying a drone of 100g or more. You pass a short online theory test from the CAA.
2. **Operator ID:** for whoever is responsible for a drone of 100g or more that has a camera. You must be 18 or over, so a parent registers for a child. Put the ID on the drone.
3. **Check the map.** Don't fly near airports or in restricted areas.

Register only through the CAA's own website. If it's a Christmas present, do the test before the day so it can fly on Boxing Day.""",
 [("Do I need a licence to fly a DJI Mini in the UK?", "You need a Flyer ID and an Operator ID, because both drones weigh over 100g and have a camera. It's a registration and an online test, not a pilot's licence."),
  ("Is the DJI Mini 4 Pro worth it over the Mini 4K?", "If you'll film moving people or fly near trees, yes. For holiday landscapes, the Mini 4K does nearly as well for much less."),
  ("Can a child fly a DJI Mini?", "Yes, with their own Flyer ID. A parent or guardian has to hold the Operator ID."),
  ("Do I need insurance for a drone?", "Not for flying for fun with a drone this size, though it's sensible. You do need it if you're paid for the flight.")],
 [("instant camera deals", "instant-camera-deals-uk"), ("gifts for men who have everything", "gifts-for-men-who-have-everything-uk"), ("power bank deals", "power-bank-deals-uk")], ["tech"])

# 12 Blenders
page("nutribullet-vs-ninja-blender-uk", "nutribullet vs Ninja blender: which to buy (UK)", "Nutribullet vs Ninja Blender UK: Which Is Best for Smoothies?",
 "nutribullet or Ninja for smoothies, ice and soup? Today's Amazon UK prices for the 600, 900, Nutri-Blender, Blast and UltraCrush.",
 f"for one smoothie a day, buy the nutribullet 600 at {P('B01N27W15O')} on Amazon, or the 900 at {P('B01N39HGLD')} if you use a lot of frozen fruit. For crushed ice or big batches, get the Ninja UltraCrush jug at {P('B0GS6QVSSY')}.",
 f"To blend at work or the gym, the nutribullet Portable is {P('B0D264SM2Q')} and the Ninja Blast {P('B0CNH4G2TV')}.",
 [("nutribullet 600 Series blender", "B01N27W15O", "Best for daily smoothies", "great", "Small, simple and quick to rinse."),
  ("nutribullet 900 Series blender", "B01N39HGLD", "Frozen fruit and seeds", "great", "More power for tougher ingredients."),
  ("Ninja UltraCrush jug blender (BP201UK)", "B0GS6QVSSY", "Ice and family batches", "good", "A 1.9-litre jug for several drinks at once."),
  ("Ninja Foodi Power Nutri Blender (CB100UK)", "B08RJVDD69", "Smoothies and thick bowls", "good", "1100W and a twist tamper for thick mixes."),
  ("nutribullet Portable blender", "B0D264SM2Q", "Cheapest to carry", "good", "475ml and rechargeable."),
  ("Ninja Blast portable blender", "B0CNH4G2TV", "Best to carry", "great", "530ml with a leakproof lid.")],
 f"""## nutribullet or Ninja?

- **One smoothie at a time:** nutribullet. You blend in the cup you drink from, with no settings to learn.
- **Ice, slush and frozen drinks:** Ninja crushes ice more finely.
- **Soups, dips and batches:** a Ninja jug. nutribullet cups need plenty of liquid and only make one or two servings.
- **On the move:** the Ninja Blast is the better of the two, and the nutribullet is cheaper.

Never blend hot liquid in a sealed cup. Pressure can build up and force it open.

## What they've cost on our daily checks

- **nutribullet 600:** {R('B01N27W15O')}
- **nutribullet 900:** {R('B01N39HGLD')}
- **Ninja Power Nutri Blender:** {R('B08RJVDD69')}
- **nutribullet Portable:** {R('B0D264SM2Q')}""",
 [("Is the nutribullet 900 better than the 600?", "It's stronger, so it copes better with frozen fruit, nuts and seeds. If the gap is £10 or less, the 900 is worth it. For soft fruit and yoghurt, the 600 is plenty."),
  ("Can a nutribullet crush ice?", "A few cubes with plenty of liquid, yes. For crushed ice on its own, use a Ninja jug blender."),
  ("Are portable blenders any good?", "For protein shakes and soft fruit, yes. They struggle with hard frozen fruit and big chunks."),
  ("Will blenders be cheaper in January?", f"Some are, because shops promote them for new-year diets. The nutribullet 900 has been {R('B01N39HGLD')} on our checks.")],
 [("Ninja deals", "ninja-black-friday-deals-2026"), ("Ninja CREAMi deals", "ninja-creami-deals-uk"), ("home gym equipment", "home-gym-equipment-deals-uk"), ("gifts for people who love cooking", "gifts-for-people-who-love-cooking-uk")], ["kitchen"])

# 13-15 Boxing Day price benchmarks (same format as the four shipped this morning)
BDAY = "Boxing Day is Saturday 26 December 2026, and many shops put their sale prices online from Christmas Eve."
def boxing(slug, what, seo, desc, lead, picks, extra, faqs, see, tags):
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

""" + "\n\n".join(f"### {q}\n\n{a}" for q, a in faqs) + "\n\nSee also: " + ", ".join(f"[{t}](/guides/{s}/)" for t, s in see) + "."
    save(slug, f"Boxing Day {what} deals 2026 UK: the prices to beat", seo, desc, f"**Short answer (checked {{{{checked}}}}): {lead}**\n\n{BDAY} Judge each price against what it cost before Christmas. That's what this page is for.", [card(*x) for x in picks], body, tags)
BD = ("Boxing Day sales 2026", "boxing-day-sales-2026-uk"); JS = ("January sales 2027", "january-sales-2027-uk")
T = lambda a: G(target(a))
boxing("boxing-day-air-fryer-deals-uk", "air fryer", "Boxing Day Air Fryer Deals 2026 UK: Ninja Prices to Beat", "Boxing Day air fryer deals 2026 UK: today's Amazon prices for Ninja, Tower, Instant and Tefal, the lowest we've recorded and what to pay.",
 f"the one to wait for is the Ninja CRISPi PRO XL: it's {P('B0G8K46DDM')} today but was {T('B0G8K46DDM')} earlier this month. If you need an air fryer now, the 8-litre Instant Vortex Dual is {P('B0DMDZW5BJ')} and hasn't moved since we started checking.",
 [("Ninja CRISPi PRO XL glass air fryer", "B0G8K46DDM", "Wait for the sale", "wait", "Has been far cheaper this month, so don't pay today's price."),
  ("Ninja CRISPi 3.8L glass air fryer", "B0DK253CM2", "Small kitchens", "good", "Cooks in a glass dish you can put in the fridge."),
  ("Ninja Double Stack 7.6L air fryer", "B0D3V52R7T", "Best two-drawer Ninja", "great", "Drawers sit one above the other, so it takes less worktop."),
  ("Ninja Foodi Dual Zone 7.6L (AF300UK)", "B08CN3G4N9", "Side-by-side drawers", "good", "The classic two-drawer Ninja."),
  ("Instant Pot Vortex Dual air fryer, 8L", "B0DMDZW5BJ", "Best cheap dual", "great", "Two drawers for far less than a two-drawer Ninja."),
  ("Tower Vortx 9L dual basket air fryer", "B09GBDY9D6", "Cheap family size", "good", "Big enough for four."),
  ("Tower Vortx 4.2L air fryer", "B0CTS3W442", "Under £40", "great", "One basket for one or two people."),
  ("Salter 8.2L dual air fryer", "B09DDFDJKR", "Wait for the sale", "wait", "Was under £66 until 14 December.")],
 "## Which are the safer waits?\n\nThe CRISPi PRO XL, the small CRISPi and the Salter have all been clearly cheaper this month, so they could drop again. The Instant Vortex Dual and Tower 4.2L have stayed at the same price on every check, so there's little to gain by waiting.",
 [("Are air fryers cheaper on Boxing Day?", "Some are, especially Ninja, which often joins the big sales. Budget brands such as Tower change less. Use the lowest prices above as your guide."),
  ("What is a good Boxing Day price for a Ninja Double Stack?", f"{T('B0D3V52R7T')} or less for the 7.6L, the lowest we've recorded this December."),
  ("Is it worth waiting for January?", "If yours still works, yes. Shops keep promoting air fryers through January for new-year cooking.")],
 [("air fryer deals", "air-fryer-deals-uk"), ("Ninja vs Cosori", "ninja-vs-cosori-air-fryer-uk"), ("Ninja CRISPi deals", "ninja-crispi-deals-uk"), ("Ninja Double Stack deals", "ninja-double-stack-deals-uk"), BD, JS], ["kitchen", "sales"])
boxing("boxing-day-coffee-machine-deals-uk", "coffee machine", "Boxing Day Coffee Machine Deals 2026 UK: Prices to Beat", "Boxing Day coffee machine deals 2026 UK: today's Amazon prices for De'Longhi, Sage and Nespresso, the lowest we've recorded and what to pay.",
 f"the cheapest bean-to-cup machine worth having is the De'Longhi Magnifica S at {P('B00400OMU0')}, and the cheapest Nespresso is the Vertuo Pop at {P('B0BB7KK5Y6')}. Wait for the Sage Bambino Plus: it's {P('B07Q2LS4XK')} today but was {T('B07Q2LS4XK')} this month.",
 [("De'Longhi Magnifica S bean to cup", "B00400OMU0", "Cheapest bean to cup", "great", "Grinds and brews at the press of a button. You froth the milk yourself."),
  ("De'Longhi Magnifica Evo Next bean to cup", "B0FBRSF4JC", "Milk drinks at a touch", "good", "Makes 13 drinks, with the milk done for you."),
  ("De'Longhi Magnifica Start bean to cup", "B0GPDP94CJ", "Wait for the sale", "wait", "Was £30 cheaper on 13 December."),
  ("Sage Bambino Plus espresso machine", "B07Q2LS4XK", "Wait for the sale", "wait", "Heats up fast and steams milk automatically. You need ground coffee or a grinder."),
  ("De'Longhi Dedica Style espresso machine", "B06WGTZ874", "Slim and cheap", "good", "For ground coffee or pods, in a narrow body."),
  ("Nespresso Vertuo Pop", "B0BB7KK5Y6", "Cheapest Nespresso", "great", "Small pod machine for a short or long coffee."),
  ("Nespresso Essenza Mini with 50 pods", "B0H12CTZ8L", "Wait for the sale", "wait", "Was £20 cheaper on 13 December.")],
 "## Pods, espresso or bean to cup?\n\nPod machines are the cheapest to buy and the dearest per cup. Bean-to-cup machines cost more up front and much less per coffee, so they suit a home that drinks several a day. A manual espresso machine is for people who enjoy making it.",
 [("Do coffee machines go down on Boxing Day?", "Often, yes. De'Longhi, Sage and Nespresso are regulars in the sales, and several here have already been £20 to £40 cheaper this month."),
  ("What is a good price for a De'Longhi Magnifica S?", f"About {T('B00400OMU0')}, the lowest we've recorded on Amazon this December."),
  ("Is a bean-to-cup machine cheaper than pods?", "Over time, usually. Beans cost far less per cup than pods, so the more you drink, the sooner it pays for itself.")],
 [("bean-to-cup deals", "bean-to-cup-coffee-machine-deals-uk"), ("Nespresso deals", "nespresso-deals-uk"), ("Sage Bambino vs Dedica", "sage-bambino-vs-delonghi-dedica-uk"), ("Vertuo Pop vs Next", "nespresso-vertuo-pop-vs-next-uk"), BD, JS], ["kitchen", "sales"])
boxing("boxing-day-headphones-deals-uk", "headphones", "Boxing Day Headphones Deals 2026 UK: Sony & Bose to Beat", "Boxing Day headphones deals 2026 UK: today's Amazon prices for Sony, Bose, Beats and AirPods, the lowest we've recorded and what to pay.",
 f"Beats Studio Pro are the standout at {P('B0C95J98LV')} on Amazon today, down from £159 on 14 December. Sony's WH-1000XM5 are {P('B09Y2MYL5C')} and the XM6 {P('B0F2TT8Q7M')}: neither has moved since 7 December, so any cut on Boxing Day is a real one.",
 [("Beats Studio Pro headphones", "B0C95J98LV", "Biggest recent cut", "great", "Noise cancelling, and they work well with iPhone and Android."),
  ("Sony WH-1000XM5 headphones", "B09Y2MYL5C", "Best all-round value", "great", "Excellent noise cancelling for much less than the XM6."),
  ("Sony WH-1000XM6 headphones", "B0F2TT8Q7M", "Newest Sony", "good", "Better noise cancelling than the XM5, and they fold."),
  ("Bose QuietComfort headphones", "B0CCZ26B5V", "Most comfortable", "great", "Soft and light for long flights."),
  ("Bose QuietComfort Ultra headphones (2nd Gen)", "B0FDKPFLFP", "Best Bose", "good", "Bose's strongest noise cancelling."),
  ("Sennheiser Momentum 4 headphones", "B0CQ56P6W5", "Longest battery", "good", "Up to 60 hours between charges."),
  ("JBL Live 770NC headphones", "B0CHMN4KVN", "Under £70", "great", "Noise cancelling on a budget."),
  ("Apple AirPods Pro 3 earbuds", "B0FQF32239", "Best earbuds for iPhone", "great", "The price moves every few days.")],
 "## Buy now or wait?\n\nBuy now if it's the Beats: £125 on 16 December was the lowest price we'd recorded. Wait for the Sony and Bose pairs if you can: their prices have been steady all month, and they usually join the big sales.",
 [("Will Sony headphones be cheaper on Boxing Day?", f"They may be. The XM5 have been {T('B09Y2MYL5C')} and the XM6 {T('B0F2TT8Q7M')} on every check since 7 December, so anything below that is a genuine saving."),
  ("What is a good price for AirPods Pro 3?", f"{T('B0FQF32239')} or less, the lowest we've recorded on Amazon this December. Apple charges £219."),
  ("Are Boxing Day headphone deals better than Black Friday?", "Usually they're about the same for older models. Prices on the newest models tend to be lower in November.")],
 [("noise-cancelling headphones", "noise-cancelling-headphones-deals-uk"), ("Sony XM5 vs XM6", "sony-wh-1000xm5-vs-xm6-uk"), ("Bose deals", "bose-deals-uk"), ("AirPods deals", "airpods-black-friday-deals-2026"), BD, JS], ["tech", "sales"])
N = len(NEW)

# ---------- Rebuilds from the CHATGPT QUEUE ----------
page("oled-tv-deals-uk", "OLED TV deals UK: cheapest LG, Samsung and Sony OLED prices", "OLED TV Deals UK Today: Cheapest LG, Samsung & Sony Prices",
 "The cheapest OLED TVs on Amazon UK today: Samsung S83H, LG B6 and C6, and Sony Bravia 8 II, with prices checked every morning.",
 f"the cheapest 55-inch OLED we track on Amazon is the Samsung S83H at {P('B0GYZKRK7N')}, with the LG B6 close behind at {P('B0GT9ZHJSC')}. For a bright room or serious gaming, the LG C6 is {P('B0GT9VGFLR')}.",
 "OLED is the best screen type for films in a dim room. In a very sunny room, a Mini-LED TV can look better and costs less.",
 [("Samsung S83H 55-inch OLED TV", "B0GYZKRK7N", "Cheapest OLED", "great", "2026 model with a 120Hz screen. No Dolby Vision, like every Samsung TV."),
  ("LG OLED B6 55-inch TV", "B0GT9ZHJSC", "Best value LG", "great", "2026 model with Dolby Vision, 120Hz and four HDMI 2.1 ports."),
  ("LG OLED evo C6 55-inch TV", "B0GT9VGFLR", "Bright rooms and gaming", "good", "Brighter than the B6, with a faster processor."),
  ("LG OLED evo C6 65-inch TV", "B0GT9SP9M3", "Bigger screen", "good", "The same TV in a larger size."),
  ("Sony Bravia 8 II 55-inch QD-OLED TV", "B0FG465NBM", "Best picture here", "good", "For film fans who want the most accurate colour.")],
 f"""## LG B6, LG C6 or Samsung S83H?

- **Samsung S83H:** the lowest price. Choose it for TV and casual gaming.
- **LG B6:** costs a little more and adds Dolby Vision, which Netflix and Disney+ use for many films and shows.
- **LG C6:** worth the extra if your room gets a lot of light or you play on a PS5, Xbox or PC most days.

## What they've cost on our daily checks

- **LG C6 55-inch:** {R('B0GT9VGFLR')}
- **LG B6 55-inch:** {R('B0GT9ZHJSC')}
- **Samsung S83H 55-inch:** {R('B0GYZKRK7N')}

In late November the LG B6 55-inch was £876.60 on Amazon, so under £880 is a strong price in the Boxing Day sales.

## What size?

For 4K, most people sit 2 to 2.5 metres from the screen, which suits 55 or 65 inches.

## Check the model number

The same TV can have slightly different codes at different shops. Look for the core name (B6, C6, S83H) and the screen size, and check that the year is 2026.""",
 [("What is the cheapest OLED TV in the UK?", f"Of the ones we track on Amazon, the Samsung S83H 55-inch at {P('B0GYZKRK7N')}."),
  ("Is an OLED TV worth it?", "Yes, if you mostly watch in the evening or in a room without strong sun. Black looks properly black, which makes films look better. For a very bright room, look at Mini-LED."),
  ("LG B6 or C6: which should I buy?", "The B6 for value. The C6 if your room is bright or you want the best gaming performance."),
  ("Do OLED TVs get burn-in?", "It's rare with normal viewing. The main risk is leaving the same news ticker or game display on screen for many hours every day."),
  ("Will OLED TVs be cheaper on Boxing Day?", "Some may dip, and last year's models are cleared before new ones arrive in spring. Compare any offer with the prices above.")],
 [("Boxing Day TV prices to beat", "boxing-day-tv-deals-uk"), ("55-inch TV deals", "55-inch-tv-deals-uk"), ("65-inch TV deals", "65-inch-tv-deals-uk"), ("43 and 50-inch TV deals", "43-inch-tv-deals-uk"), ("soundbar deals", "soundbar-deals-uk")], ["tv"], new=False)
page("fitness-tracker-deals-uk", "Fitness tracker deals UK: best Fitbit, Garmin and Amazfit prices", "Fitness Tracker Deals UK Today: Fitbit, Garmin & Amazfit",
 "Fitness tracker deals on Amazon UK today: Fitbit Charge 6, Inspire 3, Amazfit Bip 6, Garmin Forerunner 165 and Apple Watch SE 3 prices.",
 f"the best fitness tracker deal is the Fitbit Charge 6 at {P('B0CHN2F11G')} on Amazon, with built-in GPS and heart rate in a slim band. To spend less, the Fitbit Inspire 3 is {P('B0B6WRPS2L')}. Runners should get the Garmin Forerunner 165 at {P('B0CT3SGHXL')}.",
 "Prices move a little each day and often dip again in January, when people start new-year fitness plans.",
 [("Fitbit Charge 6", "B0CHN2F11G", "Best for most people", "great", "Built-in GPS, heart rate and Google Wallet."),
  ("Fitbit Inspire 3", "B0B6WRPS2L", "Cheapest worth buying", "great", "Steps, sleep and heart rate in a tiny band. Uses your phone's GPS."),
  ("Google Fitbit Air", "B0GHSNQKXX", "No screen", "good", "For tracking without another screen to look at."),
  ("Amazfit Bip 6", "B0DYP9R6YT", "Big screen for the money", "great", "GPS, maps and up to 14 days' battery."),
  ("Huawei Watch Fit 4", "B0F1DP6R3X", "Slim watch", "good", "Up to 10 days' battery. Works with iPhone and Android."),
  ("Amazfit Active Max", "B0G1ZGK7MV", "Longest battery", "good", "Up to 25 days between charges, with GPS and maps."),
  ("Garmin Forerunner 165", "B0CT3SGHXL", "Best for runners", "great", "Accurate GPS, AMOLED screen and training plans."),
  ("Garmin Vivoactive 6", "B0FHBYJCS9", "Gym and everyday", "good", "Tracks almost any sport, with days of battery."),
  ("Apple Watch SE 3, 40mm", "B0HJ9SC198", "iPhone owners", "good", "A full smartwatch that needs charging most days."),
  ("Samsung Galaxy Watch8, 40mm", "B0FBSDVZDG", "Android owners", "good", "Doesn't work with iPhone.")],
 f"""## Tracker or smartwatch?

A **fitness tracker** is a slim band for steps, heart rate and sleep. It's light enough to wear in bed and lasts for days. A **smartwatch** adds a bigger screen, apps and maps, but most need charging far more often. If you mainly want to move more and sleep better, a band is enough.

## How to choose

- **Match your phone.** Apple Watch only works with iPhone, and Galaxy Watch only with Android. Fitbit, Garmin, Amazfit and Huawei work with both.
- **GPS:** you need it built in if you run or cycle without your phone. The Inspire 3 doesn't have it.
- **Subscriptions:** everything here works without one. Fitbit's paid plan adds extra insights.

## What they've cost on our daily checks

- **Fitbit Charge 6:** {R('B0CHN2F11G')}
- **Fitbit Inspire 3:** {R('B0B6WRPS2L')}
- **Amazfit Bip 6:** {R('B0DYP9R6YT')}
- **Garmin Forerunner 165:** {R('B0CT3SGHXL')}
- **Garmin Vivoactive 6:** {R('B0FHBYJCS9')}""",
 [("What is the best fitness tracker in the UK?", f"For most people, the Fitbit Charge 6 at {P('B0CHN2F11G')}. Runners will get more from the Garmin Forerunner 165."),
  ("Is a Fitbit or a Garmin better?", "Fitbit is simpler for everyday health, sleep and steps. Garmin is better for running, cycling and training. Both work with iPhone and Android."),
  ("Do I need a subscription for a fitness tracker?", "No, not for the ones here. Steps, heart rate, sleep and workouts are free."),
  ("Will fitness trackers be cheaper in January?", f"They're often promoted again then. Compare with what we've recorded: the Charge 6 has been {R('B0CHN2F11G')}.")],
 [("Fitbit deals", "fitbit-deals-uk"), ("Garmin deals", "garmin-deals-uk"), ("Fitbit vs Garmin", "fitbit-vs-garmin-uk"), ("Oura Ring vs WHOOP vs Fitbit Air", "oura-ring-vs-whoop-uk"), ("Garmin Venu 3 vs Venu 4", "garmin-venu-3-vs-venu-4-uk"), ("smartwatch deals", "smartwatch-deals-uk")], ["fitness", "tech"], new=False)
print(N, "new,", len(NEW) - N, "rebuilt:", " ".join(NEW))
import glob, os
for s in NEW:
    for t in re.findall(r"/guides/([a-z0-9-]+)/", json.load(open(f"content/posts/guide-{s}.json"))["body"]): assert os.path.exists(f"content/posts/guide-{t}.json"), (s, t)
