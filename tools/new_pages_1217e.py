# 17 Dec 2026 evening growth run: 13 model-level "<model> deals UK" pages the family generator can't group,
# plus refreshes of 4 landers (apple-watch, oral-b, airtag, switch 2) whose copy still quoted November prices.
# Prices: data/amz-prices.json dated 16-17 Dec only (no live API or browser this run).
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

TECH = ("tech",)
R = lambda a: "{{range:" + a + "}}"
def deals(slug, model, lead, picks, short, faqs, rel, tags=TECH, title=None):
    hist = "## What each has cost on Amazon\n\nFrom our own daily checks:\n\n" + "\n".join(f"- **{n}:** {R(a)}." for (n, a, v, l, note) in picks)
    page(slug, title or f"{model} deals UK: today's prices and which to buy",
         f"{model} Deals UK: Cheapest Price Today {{{{p:{lead}}}}}",
         f"{model} deals in the UK: today's Amazon prices, what each has cost on our daily checks, and which one to buy.",
         short, picks, faqs, rel, tags, hist)

deals("nintendo-switch-2-console-deals-uk", "Nintendo Switch 2 console", "B0HPFMF49X",
 [("Nintendo Switch 2 console", "B0HPFMF49X", "Cheapest console", "great", "The console on its own, the version with a replaceable battery."),
  ("Nintendo Switch 2 + Mario Kart World bundle", "B0HLP9TSYK", "Best if you want Mario Kart", "good", "£439 until 16 December."),
  ("Nintendo Switch 2 Pro Controller", "B0F3JR79YY", "Best add-on for TV play", "great", "£63 until 14 December."),
  ("Nintendo Switch 2 Joy-Con 2 pair (Blue/Red)", "B0F3JM95S4", "For four players", "good", "A second pair for family games."),
  ("Nintendo SanDisk microSD Express card for Switch 2", "B0F3P3X5P2", "More storage", "good", "Ordinary microSD cards won't store Switch 2 games.")],
 f"the Nintendo Switch 2 console is {P('B0HPFMF49X')} on Amazon UK and the Mario Kart World bundle is {P('B0HLP9TSYK')}. If you want Mario Kart, compare the bundle with the console plus the download version of the game ({P('B0F9C71XMY')}): the bundle only saves money when it's below that total.",
 [("What is the cheapest Nintendo Switch 2 in the UK today?", f"The console on its own at {P('B0HPFMF49X')} on Amazon. Our daily checks have it {R('B0HPFMF49X')}."),
  ("Is the Switch 2 Mario Kart World bundle worth it?", f"Yes if you'd buy the game anyway and the bundle is cheaper than buying both separately. It is {P('B0HLP9TSYK')} today and was £439 until 16 December."),
  ("Will the Switch 2 be cheaper in the Boxing Day sales?", "We can't promise it. The console's price hasn't moved at all on our December checks, while the controllers have been cut. Bundles with a game are the usual saving."),
  ("Does the Switch 2 play old Switch games?", "Yes, nearly all Switch games work on it."),
  ("Do I need a memory card?", "Not on day one: it has 256GB built in. When you run out, it needs a microSD Express card, not an ordinary microSD.")],
 [("Switch 2 deals and bundles", "nintendo-switch-2-black-friday-deals-2026"), ("Switch 2 games deals", "nintendo-switch-2-games-deals-uk"), ("Switch 2 accessories", "nintendo-switch-2-accessories-uk"), ("Switch 2 vs Switch OLED", "nintendo-switch-2-vs-switch-oled-uk"), ("PS5 vs Switch 2", "ps5-vs-nintendo-switch-2")], ("gaming", "tech"))

deals("ray-ban-meta-deals-uk", "Ray-Ban Meta glasses", "B0FLYDJHB4",
 [("Ray-Ban Meta Gen 2 Wayfarer AI glasses (Matte Black)", "B0FLYDJHB4", "The one to buy", "great", "Camera, speakers and Meta AI in a normal Wayfarer frame."),
  ("Meta Quest 3S 128GB VR headset", "B09MJRCXHN", "For games instead", "good", "A VR headset, not everyday glasses.")],
 f"the Ray-Ban Meta Gen 2 Wayfarer in Matte Black is {P('B0FLYDJHB4')} on Amazon UK, the cheapest Gen 2 pair we track. Our daily checks have it {R('B0FLYDJHB4')}.",
 [("What is the cheapest price for Ray-Ban Meta glasses in the UK?", f"{P('B0FLYDJHB4')} on Amazon today for the Gen 2 Wayfarer in Matte Black. Other frames, colours and lenses cost different amounts, so check the exact version before you pay."),
  ("Do Ray-Ban Meta glasses work with iPhone and Android?", "Yes. They pair with the Meta AI app on either, and you need a Meta account."),
  ("Can you get prescription lenses in Ray-Ban Meta glasses?", "Yes, but not on the standard Amazon listing. Order through Ray-Ban or an optician if you need them."),
  ("Do people know when you're recording?", "A small white light on the frame comes on when the camera is in use. Ask before filming people, and expect some places to say no."),
  ("Should I wait for Boxing Day?", "The price has been flat on our December checks. If it's a present, buy now and check the delivery date; if it's for you, waiting until 26 December risks little.")],
 [("tech gifts under £100", "tech-gifts-under-100-uk"), ("Meta Quest 3S deals", "meta-quest-3s-deals-uk"), ("wireless earbuds deals", "wireless-earbuds-deals-uk")])

deals("apple-watch-series-11-deals-uk", "Apple Watch Series 11", "B0FQFNPWC8",
 [("Apple Watch Series 11 GPS 42mm (Space Grey)", "B0FQFNPWC8", "Cheapest Series 11", "great", "£319 until 9 December."),
  ("Apple Watch Series 11 GPS 46mm (Jet Black)", "B0FQFM22W2", "Bigger screen", "great", "Easier to read and longer battery."),
  ("Apple Watch SE 3 GPS 40mm", "B0HJ9VKGVW", "Spend less", "good", "The basics, for less."),
  ("Apple Watch Series 12 GPS 42mm", "B0HJBD17FW", "Newest", "good", "This year's model.")],
 f"the Apple Watch Series 11 is {P('B0FQFNPWC8')} for the 42mm and {P('B0FQFM22W2')} for the 46mm on Amazon UK. The newer Series 12 starts at {P('B0HJBD17FW')}, so the Series 11 is the better value for most people.",
 [("What is the cheapest Apple Watch Series 11 in the UK?", f"The 42mm GPS at {P('B0FQFNPWC8')} on Amazon today. Our daily checks have it {R('B0FQFNPWC8')}."),
  ("Is the Series 11 still worth buying?", "Yes. It has the always-on display, ECG app and sleep tracking most people want, and it's cheaper now the Series 12 is out."),
  ("Series 11 or SE 3?", f"Buy the SE 3 ({P('B0HJ9VKGVW')}) if you mainly want notifications and workouts. Pay more for the Series 11 for the ECG app and a bigger, brighter screen."),
  ("42mm or 46mm?", "42mm suits smaller wrists. Pick 46mm if you want larger text and more battery."),
  ("Does it work with Android?", "No. You need an iPhone to set up and use any Apple Watch.")],
 [("Apple Watch deals", "apple-watch-deals-uk"), ("Series 11 vs Series 12", "apple-watch-series-11-vs-series-12-uk"), ("SE 3 vs Series 11", "apple-watch-se-3-vs-series-11"), ("Apple Watch SE 3 deals", "apple-watch-se-3-deals-uk"), ("Apple Watch straps", "apple-watch-straps-uk")])

deals("airpods-5-deals-uk", "AirPods 5", "B0HJB781TY",
 [("Apple AirPods 5", "B0HJB781TY", "Best for most people", "great", "Open fit with noise cancelling."),
  ("Apple AirPods 4", "B0DGHWD7CT", "Cheapest AirPods", "good", "Last year's basic pair, no noise cancelling."),
  ("Apple AirPods Pro 3", "B0FQF32239", "Best noise cancelling", "great", "Silicone tips that seal in the ear.")],
 f"AirPods 5 are {P('B0HJB781TY')} on Amazon UK. AirPods 4 are {P('B0DGHWD7CT')}, so unless the gap is large, buy the newer pair, which adds noise cancelling. AirPods Pro 3 are {P('B0FQF32239')}.",
 [("What is the cheapest price for AirPods 5 in the UK?", f"{P('B0HJB781TY')} on Amazon today. Our daily checks have them {R('B0HJB781TY')}."),
  ("AirPods 5 or AirPods 4?", "AirPods 5 when they're within about £20. The standard AirPods 4 have no noise cancelling."),
  ("AirPods 5 or AirPods Pro 3?", "Choose the Pro 3 for flights, commuting and running, because the tips seal in your ear. Choose the AirPods 5 if you dislike in-ear tips."),
  ("Which AirPods 5 box is this price for?", "The standard charging case. There's a separate, dearer version with a wireless charging case, so check the title before you pay.")],
 [("AirPods deals", "airpods-black-friday-deals-2026"), ("AirPods 4 vs AirPods 5", "airpods-4-vs-airpods-5-uk"), ("AirPods 5 vs AirPods Pro 3", "airpods-5-vs-airpods-pro-3"), ("AirPods 4 deals", "airpods-4-deals-uk"), ("AirPods Pro deals", "airpods-pro-deals-uk")])

deals("shark-cryoglow-deals-uk", "Shark CryoGlow", "B0DFWZQ1TQ",
 [("Shark CryoGlow LED face mask", "B0DFWZQ1TQ", "Best value", "great", "£299.99 until 16 December. Includes under-eye cooling."),
  ("Shark CryoGlow Clinic LED face mask", "B0HF5MBZ2Q", "Newer model", "good", "Adds blemish-clearing routines."),
  ("Silk'n LED mask for face and neck", "B0CPSR9J8C", "Covers the neck too", "good", "A two-piece set."),
  ("Therabody TheraFace Mask Glo", "B0FW51KPT5", "Cordless alternative", "good", "Red and blue light.")],
 f"the Shark CryoGlow is {P('B0DFWZQ1TQ')} on Amazon UK. It was £299.99 at every check from 10 to 16 December. The newer CryoGlow Clinic is {P('B0HF5MBZ2Q')}.",
 [("What is the cheapest Shark CryoGlow price in the UK?", f"{P('B0DFWZQ1TQ')} on Amazon today. Our daily checks have it {R('B0DFWZQ1TQ')}."),
  ("Do LED face masks work?", "Small studies support red light for fine lines and blue light for mild spots, but results vary and take weeks of regular use. Treat it as a routine, not a quick fix."),
  ("Who shouldn't use an LED mask?", "Check with a pharmacist or GP first if you have epilepsy, an eye condition or a light-sensitive skin condition, or take medicine that makes skin sensitive to light. Follow the instructions in the box."),
  ("CryoGlow or CryoGlow Clinic?", "The original covers anti-ageing and blemish programmes as well as cooling, so it's the better buy unless you specifically want the Clinic's newer routines."),
  ("Is it a good Christmas present?", "Yes for someone who already enjoys skincare. Check the delivery date and the returns window, as opened beauty devices can be hard to send back.")],
 [("LED face mask deals", "led-face-mask-deals-uk"), ("Shark deals", "shark-black-friday-deals-2026"), ("Shark FlexStyle deals", "shark-flexstyle-deals-uk")], ("beauty",))

deals("remarkable-tablet-deals-uk", "reMarkable tablet", "B0F8Z5WDB2",
 [("reMarkable 2 with Marker Plus and Leather Book Folio", "B0F8Z5WDB2", "Cheapest reMarkable", "great", "Includes the pen and the folio."),
  ("reMarkable Paper Pro with Marker Plus and Book Folio", "B0DGBDR2PM", "Colour and a light", "good", "11.8-inch colour screen."),
  ("Amazon Kindle Scribe 16GB (without front light)", "B0FBSBHLT9", "Cheaper alternative", "good", "Reads Kindle books too."),
  ("Amazon Kindle Scribe Colorsoft 64GB", "B0FC1K5QZ9", "Colour alternative", "good", "Colour screen, Kindle library.")],
 f"the cheapest reMarkable on Amazon UK is the reMarkable 2 with Marker Plus and leather folio at {P('B0F8Z5WDB2')}; the colour Paper Pro bundle is {P('B0DGBDR2PM')}. If you also want to read Kindle books, the Kindle Scribe is {P('B0FBSBHLT9')}.",
 [("What is the cheapest reMarkable 2 price in the UK?", f"{P('B0F8Z5WDB2')} on Amazon today, with the Marker Plus pen and leather Book Folio in the box."),
  ("reMarkable or Kindle Scribe?", "reMarkable for handwritten notes and marking up PDFs with few distractions. Kindle Scribe if reading books matters as much as writing."),
  ("Does the reMarkable 2 have a light?", "No. You need a lamp to use it in the dark. The Paper Pro has a built-in reading light."),
  ("Do you need a subscription?", "No. The tablet works without one. The optional Connect plan adds unlimited cloud storage and extra features."),
  ("Can you read Kindle books on a reMarkable?", "No. It opens PDFs and unprotected EPUB files, not Kindle purchases.")],
 [("Kindle Scribe deals", "kindle-scribe-deals-uk"), ("Kindle Scribe vs Scribe Colorsoft", "kindle-scribe-vs-scribe-colorsoft-uk"), ("iPad Air deals", "ipad-air-deals-uk")])

deals("owala-freesip-deals-uk", "Owala FreeSip", "B0C59CLN29",
 [("Owala FreeSip 710ml (Iced Breeze)", "B0C59CLN29", "Best size for most", "great", "Fits most bags and cup holders."),
  ("Owala FreeSip 945ml (Iced Breeze)", "B0C59F7Y8J", "Bigger bottle", "great", "Often costs less than the 710ml."),
  ("Owala FreeSip 710ml (Black Cherry)", "B0FJN3BTPV", "Dark colour", "good", "Same bottle, different colour."),
  ("Owala FreeSip 710ml (Foggy Tide)", "B0C59C39PV", "Neutral colour", "good", "Same bottle, different colour."),
  ("Owala FreeSip Sway 1.18L (Foggy Tide)", "B0FK1C3GDW", "Biggest", "good", "Carry handle, for desks and cars.")],
 f"the Owala FreeSip 710ml is {P('B0C59CLN29')} in Iced Breeze on Amazon UK and the larger 945ml is {P('B0C59F7Y8J')}. Colours are priced separately, so check two or three before you buy.",
 [("What is the cheapest Owala FreeSip in the UK?", f"Compare the 945ml in Iced Breeze ({P('B0C59F7Y8J')}) with the 710ml ({P('B0C59CLN29')}): the bigger bottle is sometimes the cheaper one."),
  ("Is the Owala FreeSip leakproof?", "Yes with the lid closed and locked. Drink through the straw upright or tilt it to swig."),
  ("Owala or Stanley?", "Owala for a bag, school or the gym. Stanley's Quencher suits a desk or car because it can spill when tipped over."),
  ("Which size should I get?", "710ml for most people and for school bags; 945ml for the gym or a full day out."),
  ("Can it go in the dishwasher?", "Owala says the lid can go in the dishwasher and the steel bottle should be washed by hand.")],
 [("Stanley vs Owala", "stanley-vs-owala-uk"), ("Stanley cup deals", "stanley-cup-deals-uk"), ("gifts for runners", "gifts-for-runners-uk")], ("home",))

deals("yoto-player-deals-uk", "Yoto Player", "B0D541M5C6",
 [("Yoto Mini (2024 edition)", "B0D541M5C6", "Cheapest Yoto", "great", "Small enough for the car and holidays."),
  ("Yoto Player (3rd generation)", "B0DCK7H8LV", "Best for a bedroom", "great", "Bigger speaker, night light and clock."),
  ("Yoto Mini Adventure Jacket", "B09HSPLJRL", "Protects the Mini", "good", "£19.99 on 14 December."),
  ("Yoto card: Marvel Spidey & His Amazing Friends", "B0DGTKXCQ6", "Extra card", "good", "A cheap add-on present.")],
 f"the Yoto Mini is {P('B0D541M5C6')} on Amazon UK and the larger Yoto Player {P('B0DCK7H8LV')}. Buy the Mini for travel and the Player for a bedroom, where the night light and okay-to-wake clock are useful.",
 [("What is the cheapest Yoto Player in the UK?", f"The Yoto Mini at {P('B0D541M5C6')} on Amazon. Our daily checks have it {R('B0D541M5C6')}."),
  ("Yoto Mini or Yoto Player?", "They play the same cards. The Mini is smaller and easier to carry; the Player has better sound, a night light and a room thermometer."),
  ("What age is Yoto for?", "Amazon lists both for ages 3 to 12. Younger toddlers may find a Toniebox easier."),
  ("Do you need a subscription?", "No. Yoto Club is optional. Cards can be bought one at a time, and the free radio and daily podcast need only wifi."),
  ("Will Yoto be cheaper on Boxing Day?", "The prices haven't moved on our December checks, so don't hold back a Christmas present for it.")],
 [("Yoto vs Toniebox", "yoto-vs-toniebox-uk"), ("Toniebox 2 deals", "toniebox-2-deals-uk"), ("best toys for 3 year olds", "best-toys-for-3-year-olds-2026")], ("toys", "kids"))

deals("echo-dot-max-deals-uk", "Echo Dot Max", "B0DKLNNB4Y",
 [("Amazon Echo Dot Max (Amethyst)", "B0DKLNNB4Y", "Cheapest Dot Max", "great", "Same speaker, purple finish."),
  ("Amazon Echo Dot Max (Graphite)", "B0DKLH4NPS", "Plain colour", "great", "£119.99 until 13 December."),
  ("Amazon Echo Dot (newest gen)", "B0GMKJ3T9X", "Smaller", "good", "Simpler speaker, no hub."),
  ("Amazon Echo Dot (5th gen)", "B09B96TG33", "Cheapest Echo", "great", "The older Dot."),
  ("Amazon Echo Studio", "B0DXMSWMDT", "Best sound", "good", "For music in a big room.")],
 f"the Echo Dot Max is {P('B0DKLNNB4Y')} in Amethyst and {P('B0DKLH4NPS')} in Graphite on Amazon UK. The Graphite one was £119.99 until 13 December. If you only want timers and radio, the older Echo Dot is {P('B09B96TG33')}.",
 [("What is the cheapest Echo Dot Max in the UK?", f"Check both colours: Amethyst is {P('B0DKLNNB4Y')} and Graphite {P('B0DKLH4NPS')} today."),
  ("Is the Echo Dot Max worth it over the Echo Dot?", f"Yes when the prices are close. It has a separate woofer and tweeter and a built-in smart home hub. The standard Dot is {P('B0GMKJ3T9X')}."),
  ("Will the Echo Dot Max be cheaper on Boxing Day?", "It has already been cut to about half its usual price, so there's little to gain by waiting."),
  ("Does Alexa need a subscription?", "No. Timers, radio and smart home control are free. Music services such as Spotify Premium cost extra.")],
 [("Echo Dot deals", "echo-dot-deals-uk"), ("Echo Dot vs Echo Dot Max", "echo-dot-vs-echo-dot-max-uk"), ("Echo Show deals", "echo-show-deals-uk"), ("Amazon Echo deals", "amazon-echo-deals-uk")])

deals("suri-toothbrush-deals-uk", "SURI toothbrush", "B0GXBK19Z2",
 [("SURI Core sonic electric toothbrush", "B0GXBK19Z2", "Cheapest SURI", "great", "Up to four weeks' battery."),
  ("SURI Pro sonic electric toothbrush", "B0FLRBX9PD", "With UV travel case", "good", "Over four weeks' battery."),
  ("Oral-B iO 3 electric toothbrush (Ice Blue)", "B0D5QV14TK", "Main alternative", "good", "Round head, travel case.")],
 f"the SURI Core is {P('B0GXBK19Z2')} on Amazon UK and the SURI Pro, which comes with a UV cleaning travel case, is {P('B0FLRBX9PD')}. The Oral-B iO 3 is {P('B0D5QV14TK')} if you prefer a round head.",
 [("What is the cheapest SURI toothbrush in the UK?", f"The SURI Core at {P('B0GXBK19Z2')} on Amazon today. Our daily checks have it {R('B0GXBK19Z2')}."),
  ("SURI Core or SURI Pro?", "The Core is enough for most bathrooms. Pay more for the Pro if you travel, since it includes the UV cleaning case."),
  ("SURI or Oral-B iO?", "SURI is slimmer and its plant-based heads can be posted back for recycling. Oral-B heads are easier to find in supermarkets and chemists."),
  ("Is a SURI toothbrush a good present?", "Yes for someone who travels or cares about waste. Add a pack of heads if the budget allows.")],
 [("electric toothbrush deals", "electric-toothbrush-deals-uk"), ("Oral-B deals", "oral-b-black-friday-deals-2026"), ("Oral-B vs Philips Sonicare", "oral-b-vs-philips-sonicare-uk")], ("beauty",))

deals("fitbit-charge-6-deals-uk", "Fitbit Charge 6", "B0CHN2F11G",
 [("Fitbit Charge 6", "B0CHN2F11G", "Best Fitbit for most", "great", "Built-in GPS and ECG."),
  ("Fitbit Inspire 3", "B0B6WRPS2L", "Cheapest", "good", "Slimmer, no built-in GPS."),
  ("Fitbit Air", "B0GHSNQKXX", "No screen", "good", "Tracks in the background; check the app for your stats.")],
 f"the Fitbit Charge 6 is {P('B0CHN2F11G')} on Amazon UK. The slimmer Inspire 3 is {P('B0B6WRPS2L')} and the screen-free Fitbit Air {P('B0GHSNQKXX')}. The Charge 6 is worth the small extra over the Inspire 3 for its built-in GPS.",
 [("What is the cheapest Fitbit Charge 6 price in the UK?", f"{P('B0CHN2F11G')} on Amazon today. Our daily checks have it {R('B0CHN2F11G')}."),
  ("Does the Fitbit Charge 6 have GPS?", "Yes, built in, though you get better battery life and accuracy if you take your phone."),
  ("Charge 6 or Inspire 3?", "Charge 6 for runs, walks and contactless payments. Inspire 3 for steps, sleep and heart rate on a smaller band."),
  ("Do I need to pay for a subscription?", "No. Steps, sleep and heart rate work without one. The membership that comes free for a few months renews at a price, so cancel it if you don't want it."),
  ("Does it work with iPhone?", "Yes, and with Android. You need a Google account.")],
 [("Fitbit deals", "fitbit-deals-uk"), ("Fitbit vs Garmin", "fitbit-vs-garmin-uk"), ("fitness tracker deals", "fitness-tracker-deals-uk")])

deals("bose-quietcomfort-ultra-deals-uk", "Bose QuietComfort Ultra", "B0FDKPFLFP",
 [("Bose QuietComfort Ultra Headphones (2nd gen)", "B0FDKPFLFP", "Best noise cancelling", "great", "£299.95 until 12 December."),
  ("Bose QuietComfort Ultra Earbuds (2nd gen)", "B0FDKS5NN7", "In-ear version", "good", "Same idea in earbuds."),
  ("Bose QuietComfort Headphones (2nd gen)", "B0H5RLCXG8", "Newer mid-range", "good", "Newest standard QuietComfort."),
  ("Bose QuietComfort Headphones", "B0CCZ26B5V", "Best value", "great", "The earlier standard pair.")],
 f"the Bose QuietComfort Ultra Headphones (2nd gen) are {P('B0FDKPFLFP')} on Amazon UK and the Ultra Earbuds (2nd gen) {P('B0FDKS5NN7')}. The standard QuietComfort Headphones are {P('B0CCZ26B5V')} and are the better buy if you don't need the top model.",
 [("What is the cheapest price for Bose QuietComfort Ultra Headphones?", f"{P('B0FDKPFLFP')} on Amazon today for the 2nd generation. Our daily checks have them {R('B0FDKPFLFP')}."),
  ("Are the Ultra worth it over the standard QuietComfort?", f"For frequent flyers, yes. For commuting and home, the standard pair at {P('B0CCZ26B5V')} cancels noise very well for much less."),
  ("Bose QuietComfort Ultra or Sony WH-1000XM6?", "Both are among the best at noise cancelling. Choose Bose for comfort on long flights and Sony for more sound controls in the app."),
  ("Headphones or earbuds?", "Headphones are comfier for hours at a time; the earbuds are easier to carry and better for the gym.")],
 [("Bose deals", "bose-deals-uk"), ("Bose headphones deals", "bose-headphones-deals-uk"), ("noise-cancelling headphones deals", "noise-cancelling-headphones-deals-uk"), ("Sony WH-1000XM deals", "sony-wh-1000xm-deals-uk")])

deals("dji-neo-deals-uk", "DJI Neo", "B07FTRYVT5",
 [("DJI Neo Fly More Combo", "B07FTRYVT5", "Cheapest DJI drone", "good", "£179.99 until 12 December."),
  ("DJI Neo 2 Fly More Combo (Drone Only)", "B0FJ1F5QZM", "Newer model", "great", "Flies from your palm, without a controller."),
  ("DJI Flip Fly More Combo with RC 2", "B0DJ1FKDGP", "Step up", "good", "Controller with its own screen."),
  ("DJI Mini 4K Fly More Combo", "B0CXJBF6NQ", "Traditional drone", "good", "Three batteries, under 249g.")],
 f"the DJI Neo Fly More Combo is {P('B07FTRYVT5')} on Amazon UK and the newer Neo 2 Fly More Combo {P('B0FJ1F5QZM')}. The first Neo was £179.99 until 12 December, so wait for that price to return if it isn't a present.",
 [("What is the cheapest DJI drone in the UK?", f"Of the models we track, the DJI Neo Fly More Combo at {P('B07FTRYVT5')}. Our daily checks have it {R('B07FTRYVT5')}."),
  ("DJI Neo or Neo 2?", "The Neo 2 is the newer drone and worth the extra if you want to film yourself moving. The first Neo is fine for a beginner or an older child with an adult."),
  ("Do I need to register a DJI Neo in the UK?", "Yes. It weighs 135g and has a camera, and since 1 January 2026 the Civil Aviation Authority's registration rules cover drones from 100g. Check register-drones.caa.co.uk before the first flight."),
  ("Does the Neo come with a controller?", "Not in these combos. It flies from your palm or with a phone app; a separate controller gives more range.")],
 [("DJI deals", "dji-deals-uk"), ("DJI Mini 4K vs Mini 4 Pro", "dji-mini-4k-vs-mini-4-pro-uk"), ("tech gifts under £100", "tech-gifts-under-100-uk")])

# ---------- links from parent pages ----------
PARENT = {
 "nintendo-switch-2-console-deals-uk": ("Switch 2 console deals", ["nintendo-switch-2-black-friday-deals-2026", "nintendo-switch-2-games-deals-uk", "nintendo-switch-2-accessories-uk", "nintendo-switch-2-vs-switch-oled-uk"]),
 "ray-ban-meta-deals-uk": ("Ray-Ban Meta deals", ["meta-quest-3s-deals-uk", "tech-gifts-under-100-uk"]),
 "apple-watch-series-11-deals-uk": ("Apple Watch Series 11 deals", ["apple-watch-deals-uk", "apple-watch-series-11-vs-series-12-uk", "apple-watch-se-3-vs-series-11", "smartwatch-deals-uk"]),
 "airpods-5-deals-uk": ("AirPods 5 deals", ["airpods-black-friday-deals-2026", "airpods-4-vs-airpods-5-uk", "airpods-5-vs-airpods-pro-3", "airpods-pro-deals-uk"]),
 "shark-cryoglow-deals-uk": ("Shark CryoGlow deals", ["led-face-mask-deals-uk", "shark-black-friday-deals-2026"]),
 "remarkable-tablet-deals-uk": ("reMarkable deals", ["kindle-scribe-deals-uk", "kindle-scribe-vs-scribe-colorsoft-uk"]),
 "owala-freesip-deals-uk": ("Owala FreeSip deals", ["stanley-vs-owala-uk", "stanley-cup-deals-uk"]),
 "yoto-player-deals-uk": ("Yoto Player deals", ["yoto-vs-toniebox-uk", "toniebox-2-deals-uk"]),
 "echo-dot-max-deals-uk": ("Echo Dot Max deals", ["echo-dot-deals-uk", "echo-dot-vs-echo-dot-max-uk"]),
 "suri-toothbrush-deals-uk": ("SURI toothbrush deals", ["electric-toothbrush-deals-uk", "oral-b-black-friday-deals-2026"]),
 "fitbit-charge-6-deals-uk": ("Fitbit Charge 6 deals", ["fitbit-deals-uk", "fitness-tracker-deals-uk"]),
 "bose-quietcomfort-ultra-deals-uk": ("Bose QuietComfort Ultra deals", ["bose-deals-uk", "noise-cancelling-headphones-deals-uk"]),
 "dji-neo-deals-uk": ("DJI Neo deals", ["dji-mini-4k-vs-mini-4-pro-uk"]),
}
def save(s, p): json.dump(p, open(f"content/posts/guide-{s}.json", "w"), indent=2, ensure_ascii=False)
def load(s): return json.load(open(f"content/posts/guide-{s}.json"))

# ---------- lander refreshes (slugs never change) ----------
def refresh(slug, title, seo, desc, short, after, picks, body):
    p = load(slug); p.update(updated="2026-12-17", title=title, seoTitle=seo, description=desc,
        intro=f"**Short answer (checked {{{{checked}}}}): {short}**\n\n{after}", body=body,
        deals=[{"name": n, "retailer": "Amazon", "price": price(a), "url": A(a), "verdict": v, "verdictLevel": l, "note": f"{note} {NOTE}"} for (n, a, v, l, note) in picks])
    save(slug, p)

refresh("apple-watch-deals-uk", "Apple Watch deals UK: which model to buy and today's prices",
 f"Apple Watch Deals UK Today: SE 3 {P('B0HJ9VKGVW')}, Series 11 {P('B0FQFNPWC8')}",
 f"Apple Watch deals on Amazon UK today: SE 3 {P('B0HJ9VKGVW')}, Series 11 {P('B0FQFNPWC8')}, Series 12 {P('B0HJBD17FW')} and Ultra 4, with what each has cost on our daily checks.",
 f"the best Apple Watch deal on Amazon is the Series 11 (42mm) at {P('B0FQFNPWC8')}, down from £319 on 9 December. The cheapest Apple Watch is the SE 3 (40mm) at {P('B0HJ9VKGVW')}, and the new Series 12 starts at {P('B0HJBD17FW')}.",
 "Buy the Series 11 if it's a main watch for an adult. Buy the SE 3 for a first watch, a teenager or someone who mainly wants notifications and workouts.",
 [("Apple Watch Series 11 (GPS, 42mm)", "B0FQFNPWC8", "Best deal", "great", "£319 until 9 December. ECG, sleep tracking and an always-on screen."),
  ("Apple Watch SE 3 (GPS, 40mm)", "B0HJ9VKGVW", "Cheapest", "great", "Does the basics well."),
  ("Apple Watch SE 3 (GPS, 44mm)", "B0HJBN5H87", "Cheapest large size", "good", "Same watch, bigger screen."),
  ("Apple Watch Series 11 (GPS, 46mm)", "B0FQFM22W2", "Best large watch", "great", "Often only a little more than the 42mm."),
  ("Apple Watch Series 12 (GPS, 42mm)", "B0HJBD17FW", "Newest", "good", "Little or no discount so far."),
  ("Apple Watch Series 12 (GPS, 46mm)", "B0HJBHN45P", "Newest, large", "good", "£419 at full price."),
  ("Apple Watch Ultra 4 (GPS + Cellular, 49mm)", "B0HJBB82TZ", "For outdoor sport", "good", "£749 at full price. Titanium, with the longest battery life.")],
 f"""## Which Apple Watch should you buy?

| Model | Amazon today | Best for |
|---|---|---|
| SE 3, 40mm | {P('B0HJ9VKGVW')} | First watch, teenagers, notifications and workouts |
| SE 3, 44mm | {P('B0HJBN5H87')} | The same, with bigger text |
| Series 11, 42mm | {P('B0FQFNPWC8')} | Most adults |
| Series 11, 46mm | {P('B0FQFM22W2')} | Most adults who want a bigger screen |
| Series 12, 42mm | {P('B0HJBD17FW')} | People who want the latest model |
| Series 12, 46mm | {P('B0HJBHN45P')} | The latest model in the larger size |
| Ultra 4, 49mm | {P('B0HJBB82TZ')} | Long runs, hiking, open-water swimming |

Apple brought out the Series 12 and Ultra 4 in September 2026, so the Series 11 is now last year's watch. That's why it has the best discount.

## What's a good Apple Watch price?

What each has cost on Amazon at our daily checks:

- **Series 11, 42mm:** {R('B0FQFNPWC8')}. It was £259 in October, so anything under £280 is good.
- **SE 3, 40mm:** {R('B0HJ9VKGVW')}. It has been £199 in past sales.
- **SE 3, 44mm:** {R('B0HJBN5H87')}. Under £210 is good.
- **Series 12, 42mm:** {R('B0HJBD17FW')}. Full price is £369.
- **Ultra 4:** {R('B0HJBB82TZ')}. Full price is £749.

We've left out the Ultra 3. Amazon's listing has shown about £430, which looks too low for a new one, so check the seller and condition carefully if you see it.

## GPS or cellular?

GPS models need your iPhone nearby for calls and data. Cellular ones can make calls and stream music on their own, but you pay for a separate monthly plan. Most people are fine with GPS. Go cellular if you want to leave your phone at home, or for a child using Family Setup.

## Apple Watch FAQs

### What is the cheapest Apple Watch in the UK today?

The Apple Watch SE 3 40mm GPS at {P('B0HJ9VKGVW')} on Amazon.

### Which Apple Watch is the best value right now?

The Series 11 42mm at {P('B0FQFNPWC8')}. It adds an always-on display, the ECG app and a brighter screen to what the SE 3 does.

### Should I buy the Series 11 or the Series 12?

The Series 11, unless battery life matters most to you. The Series 12 lasts longer but starts at {P('B0HJBD17FW')}.

### Will Apple Watches be cheaper on Boxing Day?

The Series 11 and SE 3 could dip again, as both have been lower in past sales. Don't expect much off the Series 12. If it's a Christmas present, buy now and check the delivery date.

### Which Apple Watch is best for a child?

The SE 3 with cellular, set up through Family Setup on a parent's iPhone. The GPS-only models need the child to have their own iPhone.

### Which size should I get?

40mm or 42mm for smaller wrists, 44mm or 46mm if you want bigger text and a little more battery.

### Does an Apple Watch work with Android?

No. You need an iPhone to set up and use it.

See also: [Apple Watch Series 11 deals](/guides/apple-watch-series-11-deals-uk/), [Apple Watch SE 3 deals](/guides/apple-watch-se-3-deals-uk/), [Series 11 vs Series 12](/guides/apple-watch-series-11-vs-series-12-uk/), [SE 3 vs Series 11](/guides/apple-watch-se-3-vs-series-11/), [Apple Watch straps](/guides/apple-watch-straps-uk/), [Boxing Day Apple prices to beat](/guides/boxing-day-apple-deals-uk/), [AirPods Pro deals](/guides/airpods-pro-deals-uk/), [Apple deals today](/guides/apple-deals-uk/).""")

refresh("oral-b-black-friday-deals-2026", "Oral-B deals UK: iO toothbrush prices today and which to buy",
 f"Oral-B Deals UK Today: iO2 {P('B0F24ZVQSL')}, iO3 {P('B0D5QV14TK')}",
 f"Oral-B deals on Amazon UK today: iO2 {P('B0F24ZVQSL')}, iO3 {P('B0D5QV14TK')}, iO6 twin pack, iO9 and kids' brushes, with the price each is worth paying.",
 f"the best Oral-B deal on Amazon is the iO2 with travel case at {P('B0F24ZVQSL')}, less than it cost last Black Friday (about £35). The iO3 is {P('B0D5QV14TK')}, and the cheapest Oral-B rechargeable brush is the Vitality Pro at {P('B0B18V92KS')}.",
 "The iO2 is enough for most people. Oral-B's 'was' prices are high and rarely charged, so we judge each deal against what it has really sold for.",
 [("Oral-B iO2 with travel case (Night Black)", "B0F24ZVQSL", "Best value", "great", "Same round head as the dearer iO models."),
  ("Oral-B iO3 with travel case (Ice Blue)", "B0D5QV14TK", "Good price", "good", "More cleaning modes than the iO2."),
  ("Oral-B Vitality Pro", "B0B18V92KS", "Cheapest", "great", "Simple rechargeable brush with a timer."),
  ("Oral-B iO6 twin pack", "B0G3QTZ5FF", "For couples", "good", "Two brushes with Bluetooth and the app."),
  ("Oral-B iO9 Christmas edition with 4 heads", "B0HH9YN7R4", "Top of the range", "good", "Colour screen, more modes."),
  ("Oral-B iO Kids Stitch (ages 6+)", "B0FND987SC", "For children", "good", "A gentler iO for ages 6 and up."),
  ("Oral-B Pro Kids Spider-Man", "B0C142MV9W", "Cheaper kids' brush", "good", "Comes with stickers.")],
 f"""## Which Oral-B should you buy?

| Brush | Amazon today | Best for |
|---|---|---|
| Vitality Pro | {P('B0B18V92KS')} | The lowest price |
| iO2 | {P('B0F24ZVQSL')} | Most people |
| iO3 | {P('B0D5QV14TK')} | More cleaning modes |
| iO6 twin pack | {P('B0G3QTZ5FF')} | Two people who want the app |
| iO9 | {P('B0HH9YN7R4')} | A bigger present |
| iO Kids | {P('B0FND987SC')} | Ages 6 and up |

- **iO2:** the same round head and magnetic motor idea as the dearer models, with a timer and a pressure sensor. No app.
- **iO3:** worth it at around £50, not at £65 or more.
- **iO5 and iO6:** add Bluetooth and an app that shows missed areas.
- **iO9 and iO10:** a colour screen and extra modes rather than a cleaner clean.

## What's a good Oral-B price?

- **iO2:** under £32. Our daily checks: {R('B0F24ZVQSL')}.
- **iO3:** £50 or less. Our daily checks: {R('B0D5QV14TK')}. The colour matters: the Matt Black version has cost far more than Ice Blue this month.
- **iO6:** £90 or less for one brush.
- **iO9:** under £170. Our daily checks: {R('B0HH9YN7R4')}.

Check the cost of heads before you choose. iO heads cost more than the older Pro and Vitality heads.

## Oral-B FAQs

### What is the cheapest Oral-B iO in the UK today?

The iO2 at {P('B0F24ZVQSL')} on Amazon.

### Is the Oral-B iO2 good enough?

Yes for most people. It has the pressure sensor and two-minute timer that help you brush well. The dearer models mainly add modes, a screen and an app.

### Is it worth paying more for the iO9?

Only as a present or if you like the screen and extra modes. It won't clean noticeably better than an iO2 used properly.

### Will Oral-B toothbrushes be cheaper on Boxing Day?

The iO2 and iO3 are already at or below last Black Friday's prices, so there's little to gain by waiting. The top models are more likely to move.

### Do old Oral-B heads fit an iO?

No. iO brushes only take iO heads.

### Oral-B or Philips Sonicare?

Oral-B uses a small round head that turns and vibrates; Sonicare uses a longer head that vibrates from side to side. Both clean well, so go by comfort and the price of heads.

See also: [electric toothbrush deals](/guides/electric-toothbrush-deals-uk/), [Oral-B vs Philips Sonicare](/guides/oral-b-vs-philips-sonicare-uk/), [best electric toothbrush for kids](/guides/best-electric-toothbrush-for-kids-uk/), [Philips Sonicare deals](/guides/philips-sonicare-deals-uk/), [Christmas gifts for him under £50](/guides/christmas-gifts-for-him-under-50/).""")

p = load("airtag-deals-uk")
p["updated"] = "2026-12-17"; p["title"] = "Apple AirTag deals UK: single and 4-pack prices today"
p["seoTitle"] = f"AirTag Deals UK Today: AirTag {P('B0GJTCB2QM')}, 4-Pack {P('B0GJTMMWRS')}"
p["intro"] = f"**Short answer (checked {{{{checked}}}}): a single Apple AirTag (2nd generation) is {P('B0GJTCB2QM')} on Amazon UK and the 4-pack is {P('B0GJTMMWRS')}. Buy the 4-pack if you need more than three; for one or two, buy singles.**\n\nAmazon prices on each card refresh every morning."
p["body"] = f"""## Which to buy

- **One or two things to track:** single AirTag ({P('B0GJTCB2QM')}).
- **Keys, bag, wallet and suitcase:** 4-pack ({P('B0GJTMMWRS')}).
- **You'll also need a holder:** an AirTag has no hole for a key ring. See [AirTag holders and accessories](/guides/airtag-accessories-uk/).

## What AirTags have cost this month

- **Single:** {R('B0GJTCB2QM')}.
- **4-pack:** {R('B0GJTMMWRS')}.

### What is the cheapest AirTag price in the UK today?

{P('B0GJTCB2QM')} for one and {P('B0GJTMMWRS')} for four on Amazon, both the 2nd-generation model.

### Is the AirTag 4-pack worth it?

Divide the 4-pack price by four and compare it with a single. The saving per tag is small at the moment, so buy the number you'll use.

### Do AirTags work with Android?

No. You need an iPhone or iPad to set up and track an AirTag. Android owners should look for a tracker made for Google's Find Hub network.

### Do AirTags need a subscription?

No. There's no monthly fee. The battery is a standard CR2032 coin cell that lasts about a year and can be changed at home.

### Will AirTags be cheaper on Boxing Day?

The price hasn't moved on our December checks. If it's a present, buy now; if it isn't, there's little risk in waiting until 26 December.

### Can you put an AirTag in checked luggage?

Yes, airlines allow them. It's one of the best uses for a spare tag.

See also: [AirTag accessories](/guides/airtag-accessories-uk/), [Apple deals today](/guides/apple-deals-uk/), [stocking fillers for men](/guides/stocking-fillers-for-men/), [tech gifts under £50](/guides/tech-gifts-under-50-uk/), [gifts for men who have everything](/guides/gifts-for-men-who-have-everything-uk/)."""
for x in p["deals"]:
    a = x["url"][-10:]; x["price"] = price(a)
    x["note"] = ("Find keys, bags and luggage with an iPhone. " if a == "B0GJTCB2QM" else "Four tags in one box. ") + NOTE
    if a == "B0GJTMMWRS": x["verdict"] = "For four or more things"
save("airtag-deals-uk", p)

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
