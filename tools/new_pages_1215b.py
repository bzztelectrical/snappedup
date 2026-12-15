# 15 Dec 2026 evening (generator copied from 1214b): 16 new pages, 15 evergreen + PS5 stock.
# Hot list: PS5 shortage (TechRadar UK stock tracker), Amazon devices sale (Echo Dot Max / Kindle Scribe cut 14 Dec), Garmin running watches, Oura/WHOOP/Fitbit Air,
# MacBook Neo, TVs by size, Dyson/Shark hair dryers, floor washers, power banks, instant cameras, shavers, sunrise alarms, Pixel, JBL.
# No browser this run: every card price is a 14-15 Dec API price from data/amz-prices.json (asserted in price()). Specs checked against TechRadar, MacRumors, Engadget, Expert Reviews, Wareable, Currys.
import json, re
D = json.load(open("data/amz-prices.json"))
BY = {}
for v in D.values():
    a = v.get("asin")
    if a and (a not in BY or v["at"] > BY[a]["at"]): BY[a] = v
def price(a):
    v = BY[a]; assert v["at"][:10] >= "2026-12-14", (a, v["at"]); assert not re.search(r"renewed|refurb|\(Re", v["title"], re.I), a
    return v["p"]
NOTE = "Amazon price refreshed every morning."
A = lambda a: f"https://www.amazon.co.uk/dp/{a}"
P = lambda a: "{{p:" + a + "}}"
NEW = []
def page(slug, title, seo, desc, short, picks, faqs, see, tags, extra=""):
    ds = [{"name": n, "retailer": "Amazon", "price": price(a), "url": A(a), "verdict": v, "verdictLevel": l, "note": f"{note} {NOTE}"} for (n, a, v, l, note) in picks]
    buy = [f"**{v}:** {n} ({P(a)})." for (n, a, v, l, note) in picks]
    body = "## Which to buy\n\n" + "\n".join(f"- {b}" for b in buy) + (f"\n\n{extra}" if extra else "") + "\n\n" + "\n\n".join(f"### {q}\n\n{a}" for q, a in faqs) + "\n\nSee also: " + ", ".join(f"[{t}](/guides/{s}/)" for t, s in see) + "."
    p = {"type": "guide", "date": "2026-12-15", "updated": "2026-12-15", "slug": slug, "tags": list(tags), "title": title, "seoTitle": seo, "description": desc,
         "intro": f"**Short answer (checked {{{{checked}}}}): {short}**\n\nAmazon prices on each card refresh every morning.", "body": body, "deals": ds}
    json.dump(p, open(f"content/posts/guide-{slug}.json", "w"), indent=2, ensure_ascii=False); NEW.append(slug)


TECH = ("tech",); HOME = ("home",); GAME = ("tech", "gaming"); FIT = ("fitness", "tech"); BEAUTY = ("beauty",)

# 1 PS5 stock (hottest UK shopping story; console itself has no clean API price, so no console card)
page("ps5-stock-uk", "PS5 stock UK: where to buy a PS5 before Christmas, and what to buy instead",
 "PS5 Stock UK: Where to Buy in December 2026",
 "PS5 stock in the UK, December 2026: which shops last had consoles, what not to pay, and in-stock gifts for a PS5 owner with today's Amazon prices.",
 f"PS5 consoles are close to sold out at every big UK shop. On 15 December the only sighting was a single PS5 Digital Edition at one Smyths store. If you can't find one, games start at {P('B0B9YQB919')}, a DualSense controller is {P('B094WRT8PD')} and the Nintendo Switch 2 is {P('B0HPFMF49X')}.",
 [("Nintendo Switch 2 console", "B0HPFMF49X", "In-stock alternative", "great", "The other big console, and far easier to find."),
  ("PlayStation DualSense controller, Cosmic Red", "B094WRT8PD", "Wrap this now", "great", "Something to open if the console arrives in January."),
  ("PlayStation Portal, Midnight Black", "B0DSPWD3RP", "Only if they have a PS5", "good", "Streams a PS5 over Wi-Fi. It does not replace the console."),
  ("EA SPORTS FC 26 (PS5)", "B0FGKC8PKQ", "Top-selling game", "great", "Boxed copy for PS5."),
  ("Hogwarts Legacy (PS5)", "B0B9YQB919", "Cheapest big game", "great", "Open-world Harry Potter game."),
  ("Call of Duty: Black Ops 7 (PS5)", "B0FN4BNPVL", "Adults only", "good", "Rated 18."),
  ("PlayStation Store gift card, £20", "B00GUXZUSS", "Arrives by email", "good", "UK PSN accounts only.")],
 [("Is the PS5 in stock in the UK right now?", "Barely. Check Argos and Smyths first because both show stock at your local store, then PlayStation Direct, Currys, EE and Amazon. TechRadar's tracker showed no regular stock at any of them on 15 December."),
  ("How much should a PS5 cost?", "Compare any price with PlayStation Direct's own before you buy. Amazon's most recent bundle, a PS5 Disc Edition with two controllers, was listed at £609.99. If a standard PS5 on its own costs more than that, it's probably a reseller. (The PS5 Pro is a dearer model.)"),
  ("Should I buy a renewed PS5?", "Not at current prices. On 14 December we saw a renewed PS5 Slim Digital on Amazon at £699.99, more than the new two-controller bundle."),
  ("Is a Switch 2 a good alternative to a PS5?", "For children and families, yes: Mario Kart World and Pokémon are only on Nintendo. For a teenager who wants PlayStation exclusives or to play with friends on PS5, wait for the PS5.")],
 [("PS5 deals", "ps5-black-friday-deals-2026"), ("PS5 vs Switch 2", "ps5-vs-nintendo-switch-2"), ("PS5 games deals", "ps5-games-deals-uk"), ("PS5 accessories", "ps5-accessories-uk")], GAME,
 "## When each UK shop last had PS5s\n\nFrom [TechRadar's stock tracker](https://www.techradar.com/live/news/ps5-stock-live-2026-dec-14), checked on the evening of 15 December 2026:\n\n- **Smyths Toys:** 11 December, plus one Digital Edition in Newtownabbey on 15 December\n- **EE:** 11 December\n- **Argos:** 10 December\n- **Amazon:** 9 December (two-controller bundle, £609.99, now out of stock)\n- **Currys:** 9 December\n- **PlayStation Direct:** 8 December\n- **Very:** 3 December\n\nTechRadar says one or two more drops are possible before Christmas but not certain. If you do find one, check the delivery date before you pay.\n\n## If the console won't arrive in time\n\nWrap a game and a controller now and buy the console when stock returns. You won't overpay a reseller, and there's still something to open.")

# 2 Echo Dot vs Echo Dot Max (Max halved 14 Dec)
page("echo-dot-vs-echo-dot-max-uk", "Echo Dot vs Echo Dot Max: which to buy? (UK 2026)",
 "Echo Dot vs Echo Dot Max UK: {{p:B0GMKJ3T9X}} vs {{p:B0DKLH4NPS}}",
 "Echo Dot vs Echo Dot Max compared: sound, smart home hub, size and today's Amazon UK prices, plus the Echo Spot and Echo Show 5.",
 f"the Echo Dot is {P('B0GMKJ3T9X')} and the Echo Dot Max {P('B0DKLH4NPS')}. While the gap is this small, buy the Max: it has a separate woofer and tweeter and a built-in smart home hub. If the Max goes back to its usual £119.99, buy the plain Dot.",
 [("Amazon Echo Dot Max (newest gen)", "B0DKLH4NPS", "Best sound, with hub", "great", "Two-way speaker; Zigbee, Thread and Matter."),
  ("Amazon Echo Dot (newest gen)", "B0GMKJ3T9X", "Simple and small", "good", "Alarms, radio, timers, smart plugs."),
  ("Amazon Echo Spot", "B0C2GGRBZR", "Bedside clock", "great", "Shows the time and the weather."),
  ("Amazon Echo Show 5", "B09B2R18PG", "Small screen", "good", "Adds video calls and camera feeds.")],
 [("Is the Echo Dot Max worth it?", "At half price, yes. Reviewers agree the sound is fuller than the Dot's, but several said it was overpriced at full price."),
  ("Does the Echo Dot Max have an aux port?", "No. The only socket is for power, so you connect other devices by Bluetooth."),
  ("Do I need a smart home hub?", "Only if you own, or plan to buy, Zigbee or Thread devices such as some bulbs and sensors. Wi-Fi plugs and bulbs work with either speaker."),
  ("Can I pair two for stereo?", "Yes, two matching Echo speakers can be set up as a stereo pair in the Alexa app.")],
 [("Echo Dot deals", "echo-dot-deals-uk"), ("Echo Dot vs Echo Show", "echo-dot-vs-echo-show-uk"), ("Echo Show deals", "echo-show-deals-uk"), ("smart home gifts", "smart-home-gifts-uk")], TECH,
 "## What's different\n\n- **Speaker:** the Dot has one driver. The Dot Max has a 2.5-inch woofer and a 0.8-inch tweeter, and Amazon claims about three times the bass.\n- **Smart home:** the Dot Max works as a Zigbee, Thread and Matter hub.\n- **Wi-Fi:** Wi-Fi 6E on the Max, dual-band on the Dot.\n- **Size:** the Max is slightly bigger but over 65% heavier.\n- **Price history:** we tracked the Dot Max at £119.99 until 13 December and at half that from 14 December. The Dot has stayed at £49.99.")

# 3 MacBook Neo vs Air
page("macbook-neo-vs-macbook-air-uk", "MacBook Neo vs MacBook Air: which to buy? (UK 2026)",
 "MacBook Neo vs MacBook Air UK: {{p:B0GR6DBM61}} vs {{p:B0F5ZMPCV4}}",
 "MacBook Neo vs MacBook Air M4 and M5 compared: memory, keyboard, battery, screens and today's Amazon UK prices. Which MacBook suits students?",
 f"the MacBook Neo is {P('B0GR6DBM61')}, the MacBook Air M4 {P('B0F5ZMPCV4')} and the MacBook Air M5 {P('B0GR19VZ4T')}. The Neo is enough for essays, browsing and streaming. If you'll keep it for five years or more, the Air M4 is the best value because it has twice the memory.",
 [("Apple MacBook Neo 13-inch", "B0GR6DBM61", "Cheapest MacBook", "great", "A18 Pro chip, 8GB memory."),
  ("Apple MacBook Air 13-inch M4, 16GB", "B0F5ZMPCV4", "Best value", "great", "16GB memory and a backlit keyboard."),
  ("Apple MacBook Air 13-inch M5", "B0GR19VZ4T", "Newest Air", "good", "Faster chip, Wi-Fi 7."),
  ("Apple MacBook Air 15-inch M4", "B0F5Z5TCCB", "Bigger screen", "good", "Same M4 chip with a 15.3-inch screen.")],
 [("Is 8GB enough on the MacBook Neo?", "For web, Office, streaming and light photo edits, yes. It can't be upgraded later, so if you code, edit video or keep dozens of tabs open, buy an Air with 16GB."),
  ("Is the MacBook Neo good for students?", "Yes for most courses. Design, engineering, film and computing students should get the Air."),
  ("Does the MacBook Neo have a backlit keyboard?", "No. The Air does. It matters if you work in the evening or in lecture theatres."),
  ("MacBook Air M4 or M5?", "The M4 for most people: it has the same 16GB of memory and costs much less. Pay for the M5 if you want the speed and the extra storage.")],
 [("laptop deals", "laptop-deals-uk"), ("iPad vs MacBook Air", "ipad-vs-macbook-air-uk"), ("Apple deals today", "apple-deals-uk"), ("Prime Student", "prime-student-uk")], TECH,
 "## MacBook Neo vs MacBook Air M5\n\n- **Memory:** 8GB on the Neo, 16GB or more on the Air\n- **Storage:** from 256GB on the Neo, from 512GB on the Air M5\n- **Screen:** 13 inches on the Neo, 13.6 inches with wider colour on the Air. Both reach 500 nits.\n- **Keyboard:** only the Air is backlit\n- **Touch ID:** only on the 512GB Neo, on every Air\n- **Battery (Apple's figures):** 16 hours on the Neo, 18 hours on the Air\n- **Ports:** two USB-C on the Neo, one of them slower. Two Thunderbolt 4 plus MagSafe on the Air.\n- **External screens:** one on the Neo, two on the Air\n- **Weight:** both 1.23kg")

# 4 Oura vs WHOOP vs Fitbit Air
page("oura-ring-vs-whoop-uk", "Oura Ring vs WHOOP vs Fitbit Air: which to buy? (UK 2026)",
 "Oura Ring 4 vs WHOOP vs Fitbit Air UK: From {{p:B0GHSNQKXX}}",
 "Oura Ring vs WHOOP vs Fitbit Air compared on cost, subscription, battery and sleep tracking, with today's Amazon UK prices.",
 f"the Oura Ring 4 is {P('B0D9WVSZ56')}, a 12-month WHOOP Life membership with the MG band is {P('B0DY2PB7RB')} and the screenless Fitbit Air is {P('B0GHSNQKXX')}. Oura is best for sleep, WHOOP for hard training, and the Fitbit Air for anyone who doesn't want to pay a subscription.",
 [("Fitbit Air screenless tracker", "B0GHSNQKXX", "No subscription needed", "great", "Band with no screen; about a week of battery."),
  ("Oura Ring 4, Silver, size 8", "B0D9WVSZ56", "Best for sleep", "great", "This price is for size 8: use a sizing kit first."),
  ("WHOOP Life, 12 months, MG device", "B0DY2PB7RB", "Best for training", "good", "Band included with the membership."),
  ("Fitbit Charge 6", "B0CHN2F11G", "If you want a screen", "good", "Built-in GPS and a small display.")],
 [("Do you have to pay monthly for Oura?", "To get most of it, yes: £5.99 a month or £69.99 a year. Without it the app shows only basic scores."),
  ("What happens if I stop paying for WHOOP?", "The band stops being useful, because the membership is the product. Budget for it every year."),
  ("Is the Oura Ring 5 worth the extra?", "It's slimmer and lighter and starts at £399. TechRadar found the sensors and app features essentially the same, so a discounted Ring 4 is the better buy for most people."),
  ("Is the Fitbit Air as good as WHOOP?", "For steps, sleep and heart rate it covers most people. WHOOP has deeper strain and recovery scores, and the MG band adds an ECG."),
  ("Can these diagnose a health problem?", "No. They show trends. If a reading worries you, speak to your GP or call 111.")],
 [("fitness tracker deals", "fitness-tracker-deals-uk"), ("Fitbit deals", "fitbit-deals-uk"), ("Fitbit vs Garmin", "fitbit-vs-garmin-uk"), ("smartwatch deals", "smartwatch-deals-uk")], FIT,
 "## What each one costs\n\n- **Oura Ring 4:** the ring, then £69.99 a year for membership.\n- **WHOOP Life:** no separate hardware price. You pay the membership again each year.\n- **Fitbit Air:** one payment. The paid health coach plan is optional.\n\nOver two years the Fitbit Air is the cheapest by a long way, and WHOOP Life costs the most.\n\n## Battery life\n\n- **Oura Ring 4:** 5 to 8 days\n- **WHOOP MG:** about 14 days claimed; one Wareable reviewer got 5 or 6\n- **Fitbit Air:** about a week")

# 5 Garmin Forerunner
page("garmin-forerunner-70-vs-165-vs-265-uk", "Garmin Forerunner 70 vs 165 vs 265: which to buy? (UK 2026)",
 "Garmin Forerunner 70 vs 165 vs 265 UK: From {{p:B0CT3SGHXL}}",
 "Garmin Forerunner 70 vs 165 vs 265 compared: battery, GPS, payments, music and today's Amazon UK prices. Which running watch suits a beginner?",
 f"the Forerunner 165 is {P('B0CT3SGHXL')}, the newer Forerunner 70 is {P('B0H1FBRQD9')} and the Forerunner 265 is {P('B0BS1T9J4Y')}. While the 165 is the cheapest of the three, it's the one to buy: it has contactless payments, which the 70 doesn't. Choose the 265 for marathon or triathlon training.",
 [("Garmin Forerunner 165, 43mm", "B0CT3SGHXL", "Best value", "great", "AMOLED, GPS, Garmin Pay."),
  ("Garmin Forerunner 70, 43mm", "B0H1FBRQD9", "Newest", "good", "Up to 13 days of battery, coached plans."),
  ("Garmin Forerunner 265, 46mm", "B0BS1T9J4Y", "Serious training", "good", "Dual-band GPS, music storage, triathlon mode."),
  ("Garmin Forerunner 970", "B0F8QWPVNK", "Top of the range", "good", "Maps and triathlon features."),
  ("Garmin HRM-200 chest strap", "B0DQ9KDKT2", "Add-on", "good", "More accurate heart rate for intervals.")],
 [("Which Garmin is best for a beginner runner?", "The Forerunner 165 if it's cheaper, otherwise the Forerunner 70. Both have a bright screen, GPS and training plans that adapt to you."),
  ("Does the Forerunner 70 have music or Garmin Pay?", "No. It controls music on your phone but doesn't store it, and it has no contactless payments."),
  ("Is the Forerunner 265 worth it over the 165?", "If you race, yes: dual-band GPS is more accurate near tall buildings and trees, and training readiness helps you plan hard days. For parkrun and 10Ks, no."),
  ("Will Garmin watches be cheaper in January?", f"Sometimes, as New Year fitness is a busy sale period. The lowest we've tracked on the Forerunner 165 is £137.99, on 9 December.")],
 [("Garmin deals", "garmin-deals-uk"), ("Garmin vs Apple Watch", "garmin-vs-apple-watch-uk"), ("gifts for runners", "gifts-for-runners-uk"), ("Fitbit vs Garmin", "fitbit-vs-garmin-uk")], FIT,
 "## The differences that matter\n\n- **Battery in watch mode:** 13 days on the 70, 11 on the 165, 13 on the 265\n- **Screen:** AMOLED touchscreen on all three\n- **Payments:** Garmin Pay on the 165 and 265, not on the 70\n- **Music storage:** on the 265 and the separate 165 Music model, not on the 70\n- **GPS:** standard on the 70 and 165, dual-band on the 265\n- **Maps:** breadcrumb trail only on all three. For full maps you need the 970.")

# 6 55-inch TV
page("55-inch-tv-deals-uk", "55-inch TV deals UK: best 55-inch TVs from budget to OLED",
 "55-Inch TV Deals UK Today: From {{p:B0GV57GHGL}} (2026)",
 "55-inch TV deals on Amazon UK today: Hisense, Samsung, TCL, Amazon Ember, Sony and LG OLED, with prices checked every morning and which to buy.",
 f"the cheapest good 55-inch TV is the Hisense E6S at {P('B0GV57GHGL')}. The TCL T6C QLED with Fire TV is {P('B0DW8PZCHX')}, the Amazon Ember Mini-LED is {P('B0C7SJFB2W')}, and the LG C6 OLED is {P('B0GT9VGFLR')}.",
 [("Hisense 55E6S 55-inch 4K", "B0GV57GHGL", "Cheapest", "great", "Dolby Vision, Freely built in."),
  ("Samsung U7000H 55-inch 4K", "B0GYYR7G9N", "Cheapest Samsung", "good", "HDR10+, Samsung's own apps."),
  ("TCL T6C 55-inch QLED", "B0DW8PZCHX", "Best cheap QLED", "great", "Fire TV, Dolby Vision and Atmos."),
  ("Amazon Ember 55-inch Mini-LED", "B0C7SJFB2W", "Best mid-range", "great", "£849.99 until 13 December."),
  ("Samsung QN70H 55-inch Neo QLED", "B0GYZV6H3Y", "Samsung Mini LED", "good", "Brighter than the U7000H."),
  ("Sony BRAVIA 3 II 55-inch", "B0HMD56MPW", "Sony picture", "good", "Google TV, XR processor."),
  ("LG C6 55-inch OLED", "B0GT9VGFLR", "Best picture", "great", "OLED blacks, great for films and gaming.")],
 [("What is the best 55-inch TV deal right now?", f"On a budget, the Hisense E6S at {P('B0GV57GHGL')}. With more to spend, the Amazon Ember Mini-LED at {P('B0C7SJFB2W')}."),
  ("How far should I sit from a 55-inch TV?", "About 1.7 to 2.3 metres for 4K. If your sofa is further back, look at 65 inches."),
  ("Is OLED worth it?", "For films in a dim room and for gaming, yes. In a bright living room with daytime TV on, a Mini-LED set is brighter and costs less."),
  ("Are TVs cheaper on Boxing Day or in January?", "Last year's models often are. New budget sets move less: the Hisense E6S has been £309 every day since 9 December.")],
 [("65-inch TV deals", "65-inch-tv-deals-uk"), ("TV deals", "tv-black-friday-deals-2026"), ("OLED TV deals", "oled-tv-deals-uk"), ("soundbar deals", "soundbar-deals-uk")], TECH,
 "## How to choose a 55-inch TV\n\n- **Under £350:** 60Hz and fine for everyday TV. Pick by the smart system: Freely and VIDAA on Hisense, Fire TV on TCL, Tizen on Samsung.\n- **£500 to £800:** Mini-LED. Much brighter, so films and sport look better in daylight.\n- **Over £1,000:** OLED. Perfect blacks and fast response for a PS5 or Xbox.\n- **No aerial?** The Hisense E6S has Freely, which streams live BBC, ITV and Channel 4 over Wi-Fi.\n- **Dolby Vision:** Hisense, TCL, Amazon, Sony and LG have it. Samsung uses HDR10+ instead.")

# 7 65-inch TV
page("65-inch-tv-deals-uk", "65-inch TV deals UK: best cheap 65-inch TVs today",
 "65-Inch TV Deals UK Today: From {{p:B0GV4T4VYK}} (2026)",
 "65-inch TV deals on Amazon UK today: Hisense, Samsung, TCL and the Amazon Ember Mini-LED, with prices checked every morning and which to buy.",
 f"the cheapest 65-inch TV worth buying is the Hisense E6S at {P('B0GV4T4VYK')}. The Samsung U7020H is {P('B0GWJ51X7T')}, the TCL T6C QLED is {P('B0DW8PXV62')}, and the Amazon Ember Mini-LED is {P('B0C7STGH6B')}.",
 [("Hisense 65E6S 65-inch 4K", "B0GV4T4VYK", "Cheapest", "great", "Freely built in, so no aerial needed."),
  ("Samsung U7020H 65-inch 4K", "B0GWJ51X7T", "Cheapest Samsung", "good", "HDR10+, slim design."),
  ("TCL T6C 65-inch QLED", "B0DW8PXV62", "Best value", "great", "QLED colour, Fire TV, Dolby Vision."),
  ("Amazon Ember 65-inch Mini-LED", "B0C7STGH6B", "Best picture here", "great", "£1,149.99 until 13 December."),
  ("Sonos Beam Gen 2 soundbar", "B09B12MGXM", "Add better sound", "good", "Big thin TVs have weak speakers.")],
 [("What is the best 65-inch TV deal right now?", f"The TCL T6C at {P('B0DW8PXV62')} for most homes, or the Hisense E6S at {P('B0GV4T4VYK')} if price matters most."),
  ("Is a 65-inch TV too big?", "Not if you sit 2 to 2.8 metres away. Measure the stand width too: a 65-inch TV is about 145cm wide."),
  ("Can I use an existing wall bracket?", "Only if it's rated for the weight and matches the VESA hole spacing in the TV's spec sheet."),
  ("How much more is 65 inches than 55?", f"On the Hisense E6S, £100: £409 against £309 on 15 December. Today's 55-inch prices are on our [55-inch TV page](/guides/55-inch-tv-deals-uk/).")],
 [("55-inch TV deals", "55-inch-tv-deals-uk"), ("TV deals", "tv-black-friday-deals-2026"), ("soundbar deals", "soundbar-deals-uk"), ("Fire TV Stick deals", "fire-tv-stick-deals-uk")], TECH,
 "## What you get for the money\n\n- **Under £450:** a 4K LED screen at 60Hz. Good for Freeview, streaming and casual gaming.\n- **Around £500:** QLED, which means richer colour. The TCL also has Dolby Vision and Fire TV.\n- **Around £800:** Mini-LED, which is far brighter and has better contrast for films.\n\n## Before you order\n\nCheck the delivery slot, as large TVs often take longer than normal Prime parcels, and measure your doorway and stairs. Keep the box for a few days in case you need to return it.")

# 8 Hair dryers
page("hair-dryer-deals-uk", "Hair dryer deals UK: Dyson Supersonic vs Shark SpeedStyle and cheaper picks",
 "Hair Dryer Deals UK: Dyson {{p:B0FK5BWGGK}}, Shark {{p:B0DD4HX69Z}}",
 "Hair dryer deals on Amazon UK today: Dyson Supersonic and Nural, Shark SpeedStyle Pro, Remington and Revlon, with prices checked every morning.",
 f"the Dyson Supersonic is {P('B0FK5BWGGK')} and the Shark SpeedStyle Pro {P('B0DD4HX69Z')}. Shark is the better value. Pay for the Dyson if you want the lightest feel in the hand and gentler heat. For a salon blow-dry on a budget, the Revlon One-Step is {P('B0D98N6SD9')}.",
 [("Dyson Supersonic hair dryer", "B0FK5BWGGK", "Best Dyson price", "great", "Fast airflow with controlled heat."),
  ("Shark SpeedStyle Pro", "B0DD4HX69Z", "Best value", "great", "For straight and wavy hair."),
  ("Shark SpeedStyle Pro Flex", "B0GP18YCDN", "Newer Shark", "good", "Lightweight."),
  ("Dyson Supersonic Nural", "B0HKY9HGSX", "Protects the scalp", "good", "Cools down as it gets close to your head."),
  ("Remington ONE Dry and Style", "B0CM6D3BCZ", "Mid-price", "good", "Four attachments."),
  ("Revlon One-Step Volumiser", "B0D98N6SD9", "Blow-dry brush", "great", "Dries and adds volume in one step.")],
 [("Is the Dyson Supersonic worth it?", "If you dry your hair most days, it's quick, light and easy on your arm. If you dry it once a week, a Shark or Remington does the job."),
  ("Is the Shark SpeedStyle as good as Dyson?", "It dries quickly and costs a lot less. The Dyson feels better balanced because its motor is in the handle."),
  ("Dyson Supersonic or Supersonic Nural?", "The Nural adds a sensor that lowers the heat near your scalp. It's worth having for a sensitive scalp; otherwise save the difference."),
  ("Dryer or multi-styler?", "Buy a dryer if you mainly want dry hair fast. If you want curls and smoothing too, compare the Airwrap and FlexStyle.")],
 [("Dyson Airwrap vs Shark FlexStyle", "dyson-airwrap-vs-shark-flexstyle-uk"), ("hair straightener deals", "hair-straightener-deals-uk"), ("Dyson deals", "dyson-black-friday-deals-2026"), ("Shark FlexStyle deals", "shark-flexstyle-deals-uk")], BEAUTY,
 "## Which hair dryer suits your hair?\n\n- **Fine or thin hair:** lower heat and a volumising brush. Revlon One-Step or the Supersonic on its cooler settings.\n- **Thick or long hair:** strong airflow saves the most time. Dyson Supersonic or Shark SpeedStyle Pro.\n- **Curly hair:** check that a diffuser is in the box, because it varies between bundles of the same dryer.\n- **Sensitive scalp:** Supersonic Nural.\n\n## What we've tracked\n\nThe Dyson Supersonic has been £199 every day we've checked it in December, so there's no rush. The Shark SpeedStyle Pro has moved between £111.59 and £128.")

# 9 Power banks
page("power-bank-deals-uk", "Best power banks UK 2026: Anker and INIU for phones, iPads and laptops",
 "Best Power Banks UK 2026: From {{p:B0D4MDHB21}} (Anker, INIU)",
 "The best power banks on Amazon UK: Anker and INIU 10,000mAh and 20,000mAh, magnetic Qi2 and laptop models, with today's prices and flight rules.",
 f"for most phones, buy the INIU 10,000mAh 45W at {P('B0DFLNL3XM')}. The cheapest Anker is {P('B0D4MDHB21')}, a 20,000mAh Anker Zolo is {P('B0CZ9LH53B')}, and to charge a laptop the Anker 737 is {P('B09VPHVT2Z')}.",
 [("INIU 10,000mAh 45W", "B0DFLNL3XM", "Best for most people", "great", "Fast charging in a small size."),
  ("Anker 10,000mAh", "B0D4MDHB21", "Cheapest Anker", "great", "Slower charging, but reliable."),
  ("Anker Zolo 20,000mAh 30W, built-in cable", "B0CZ9LH53B", "No cable to forget", "great", "Several phone charges."),
  ("INIU 20,000mAh 45W", "B0DCZ82MGG", "Big and fast", "good", "Also charges a tablet or Switch."),
  ("Anker Nano magnetic Qi2 slim", "B0F29J6H1V", "Slim for iPhone", "good", "5,000mAh, sticks to the back."),
  ("Anker MagGo 10,000mAh Qi2", "B0D7DKJ75M", "Bigger magnetic", "good", "15W wireless."),
  ("Anker 737, 24,000mAh 140W", "B09VPHVT2Z", "For laptops", "good", "Charges a MacBook over USB-C."),
  ("Anker Prime 20,100mAh 220W", "B0F66NH2ZX", "Fastest", "good", "Three ports for a laptop and phone together.")],
 [("What size power bank do I need?", "10,000mAh gives most phones about two charges and fits in a pocket. Get 20,000mAh for weekends away or an iPad."),
  ("Can I take a power bank on a plane?", "Yes, in hand luggage only. Airlines usually allow up to 100Wh without asking, and every power bank here is under that. Some airlines don't let you use one during the flight, so check before you travel."),
  ("Will a power bank charge a laptop?", "Only if it has enough output: 45W for a small laptop, 65W or more for most others."),
  ("Have any of these power banks been recalled?", "Anker and INIU have both recalled some older batches because of overheating. If you're buying second-hand or already own one, check the model and serial number on the maker's recall page."),
  ("Is a magnetic power bank worth it?", "It's handy with an iPhone 12 or later, as there's no cable. Wireless charging is slower and wastes some power, so a wired one gives more charges for the money.")],
 [("tech gifts under £50", "tech-gifts-under-50-uk"), ("iPhone 17 accessories", "iphone-17-accessories-uk"), ("Switch 2 accessories", "nintendo-switch-2-accessories-uk")], TECH,
 "## How many charges will you get?\n\nA power bank loses roughly a third of its capacity as heat and in voltage conversion. As a guide:\n\n- **5,000mAh:** just under one phone charge\n- **10,000mAh:** about one and a half to two\n- **20,000mAh:** about three to four\n- **24,000mAh:** one full charge of a small laptop\n\n## What the watts mean\n\n- **20W to 30W:** fast charging for most iPhones\n- **45W:** Samsung's fastest phones, tablets and small laptops\n- **100W and above:** larger laptops")

# 10 Wet and dry floor cleaners
page("wet-dry-vacuum-deals-uk", "Best wet and dry floor cleaners UK: Dyson vs Tineco vs Dreame",
 "Dyson vs Tineco vs Dreame Floor Cleaners UK: From {{p:B0GJTLT2LM}}",
 "Dyson PencilWash and Clean+Wash Hygiene vs Tineco Floor One S7 vs Dreame H14: hard-floor washers compared with today's Amazon UK prices.",
 f"for a small home, the Dyson PencilWash is {P('B0GJTLT2LM')}. For a whole house of hard floors, the Dyson Clean+Wash Hygiene at {P('B0GYXZ65YR')} cleans and dries its own roller. The Tineco Floor One S7 Master is {P('B0G2KT2579')} and the Dreame H14 {P('B0D3RM9PGF')}.",
 [("Dyson PencilWash", "B0GJTLT2LM", "Flats and small kitchens", "great", "2.2kg and very slim."),
  ("Dyson Clean+Wash Hygiene", "B0GYXZ65YR", "Best all-rounder", "great", "45 minutes, self-cleans and dries."),
  ("Tineco Floor One S7 Master", "B0G2KT2579", "Streak-free finish", "good", "Scraper keeps the roller clean."),
  ("Dreame H14", "B0D3RM9PGF", "Hot wash", "good", "Washes its brush at 60°C.")],
 [("Are wet and dry floor cleaners worth it?", "If most of your floors are tile, vinyl, laminate or sealed wood, yes: they vacuum and mop in one pass. If you mostly have carpet, buy a cordless vacuum."),
  ("Can I use one on carpet?", "No. The wet roller is for hard floors only."),
  ("Are they safe on wooden floors?", "On sealed wood and laminate, yes, because they use little water. Don't use one on unsealed or waxed wood."),
  ("Do they smell?", "They can if dirty water is left in the tank. Empty it after every clean and choose one that dries its roller if you'll forget.")],
 [("Dyson deals", "dyson-black-friday-deals-2026"), ("robot vacuum deals", "robot-vacuum-deals-uk"), ("Shark vs Dyson cordless", "shark-vs-dyson-cordless"), ("gifts for new homeowners", "gifts-for-new-homeowners-uk")], HOME,
 "## Dyson PencilWash vs Clean+Wash Hygiene\n\n- **Weight:** 2.2kg against 3.8kg\n- **Clean water tank:** 0.3 litres against 0.75 litres\n- **Run time:** up to 30 minutes against 45\n- **Coverage:** up to 100m² against 350m²\n- **Dock:** the PencilWash only charges. The Clean+Wash Hygiene washes its roller and dries it with hot air.\n\nThe PencilWash is the one to buy for a kitchen and bathroom. You'd be refilling it constantly in a four-bedroom house.\n\n## What we've tracked\n\nThe Clean+Wash Hygiene has dropped in steps this month, from £429 to £408.74 and then £367.87. If you aren't in a hurry, check again in the January sales.")

# 11 Instant cameras
page("instant-camera-deals-uk", "Best instant cameras UK 2026: Instax, Polaroid and Kodak compared",
 "Best Instant Cameras UK 2026: Instax Mini 12 {{p:B0BV38K45H}}",
 "The best instant cameras on Amazon UK: Instax mini 12 and mini 41, Polaroid Now and Kodak, with today's prices and what the film costs.",
 f"buy the Instax mini 12, which is {P('B0BV38K45H')} in Lilac Purple today. The Instax mini 41 bundle with film is {P('B0GTRD8PPP')}, the Polaroid Now Gen 3 with film is {P('B0DTTMYBRH')}, and the cheapest here is the Kodak Printomatic at {P('B07BB5FDS2')}.",
 [("Instax mini 12, Lilac Purple", "B0BV38K45H", "Best for most people", "great", "Point and shoot, automatic exposure."),
  ("Instax mini 12, Mint Green", "B0BV6JGPTG", "Same camera in green", "good", "Compare colours: prices differ."),
  ("Instax mini 41 bundle with 20 shots", "B0GTRD8PPP", "Ready to give", "good", "Retro look, film included."),
  ("Polaroid Now Gen 3 with 16 photos", "B0DTTMYBRH", "Classic Polaroid", "great", "Bigger prints, film included."),
  ("Kodak Printomatic", "B07BB5FDS2", "Cheapest", "good", "Prints on Zink paper, so no ink."),
  ("Kodak Smile+ 2-in-1", "B0CQMNDL59", "Camera and printer", "good", "Also prints photos from your phone."),
  ("Instax mini Link 3 printer", "B0DB8SKHM2", "Print from your phone", "good", "Not a camera. Uses Instax mini film.")],
 [("Which instant camera is best for a beginner?", "The Instax mini 12. It sets the exposure itself, the film is sold everywhere and the prints are reliable."),
  ("Instax or Polaroid?", "Instax is sharper and cheaper to run. Polaroid prints are bigger with softer, vintage colours."),
  ("Does an Instax mini 12 come with film?", "Usually not unless it's sold as a bundle. Add a twin pack, and make sure it says mini, not Square or Wide."),
  ("What age is an instant camera good for?", "About 7 and up with help loading film. For younger children, a digital kids' camera costs nothing to run.")],
 [("VTech KidiZoom deals", "vtech-kidizoom-deals-uk"), ("gifts for teenage girls", "gifts-for-teenage-girls-2026"), ("tech gifts under £50", "tech-gifts-under-50-uk")], TECH,
 "## What does instant film cost?\n\nThe camera is only part of the price. As an example, a 20-shot twin pack of Instax Square film was £16.99 on Amazon on 15 December, which is about 85p a photo. Two twin packs cost about half as much as the camera itself.\n\n- **Instax mini:** credit-card-sized prints\n- **Instax Square:** larger square prints, and needs a Square camera\n- **Polaroid:** the biggest prints here, with fewer shots in a pack\n- **Kodak Zink:** sticky-backed prints from a digital camera\n\nIf you only want the good photos on paper, the Instax mini Link 3 prints from your phone, so you don't waste film.")

# 12 Electric shavers
page("electric-shaver-deals-uk", "Electric shaver deals UK: Braun Series 7, Series 9 and Philips OneBlade",
 "Electric Shaver Deals UK: Braun Series 7 {{p:B0F6YGBS42}} Today",
 "Electric shaver deals on Amazon UK today: Braun Series 7 and Series 9 PRO+, Philips 3000, OneBlade and beard trimmers, prices checked every morning.",
 f"the best electric shaver deal is the Braun Series 7 at {P('B0F6YGBS42')}. The top-end Braun Series 9 PRO+ is {P('B08F7QSD3L')}, the Philips Series 3000 is {P('B0CHMPJB3Y')}, and for stubble the Philips OneBlade is {P('B0BY5G7Z6H')}.",
 [("Braun Series 7 electric shaver", "B0F6YGBS42", "Best deal", "great", "Foil shaver, wet and dry, up to 60 minutes cordless."),
  ("Braun Series 9 PRO+", "B08F7QSD3L", "Closest shave", "good", "Best for thick stubble and daily use."),
  ("Philips Electric Shaver Series 3000", "B0CHMPJB3Y", "Best under £50", "good", "Rotary heads, wet and dry."),
  ("Philips OneBlade", "B0BY5G7Z6H", "Cheapest OneBlade", "great", "Trims, edges and shaves stubble."),
  ("Philips OneBlade 360", "B0DXLBZF4Q", "Face and body", "good", "Blade flexes to follow your face."),
  ("Philips Beard Trimmer 7000", "B0F71NBL52", "For beards", "good", "40 length settings.")],
 [("Is the Braun Series 9 worth it over the Series 7?", "If you shave every day or have coarse hair, it needs fewer passes. For everyone else the Series 7 is close enough at a much lower price."),
  ("Foil or rotary shaver?", "Foil shavers (Braun) are usually closer and better for daily straight strokes. Rotary shavers (most Philips) suit a few days' growth and hair that grows in different directions."),
  ("Is a OneBlade as close as a razor?", "No. It leaves very short stubble, which is why it rarely irritates. For a smooth shave, buy a foil shaver."),
  ("How often do you replace shaver heads?", "About every 18 months on a Braun, every 12 to 24 months on a Philips rotary and every four months on a OneBlade. Check the price of heads before you choose.")],
 [("Christmas gifts for dad", "christmas-gifts-for-dad-2026"), ("gifts for men who have everything", "gifts-for-men-who-have-everything-uk"), ("electric toothbrush deals", "electric-toothbrush-deals-uk")], ("beauty", "home"),
 "## Which type do you need?\n\n- **Clean shave every day:** foil shaver. Braun Series 7 or 9.\n- **Shave twice a week:** rotary shaver. Philips Series 3000.\n- **Stubble or a short beard:** OneBlade.\n- **Full beard:** beard trimmer with length settings.\n- **Sensitive skin:** start with the OneBlade, or shave wet with a waterproof foil shaver.\n\n## Switching from a razor\n\nGive your skin two to three weeks to adjust. Shave with light pressure, stretch the skin and go against the direction of growth. Some redness in the first few days is normal.")

# 13 Sunrise alarm clocks
page("sunrise-alarm-clock-deals-uk", "Best sunrise alarm clocks UK 2026: Lumie vs Hatch vs Dreamegg",
 "Best Sunrise Alarm Clocks UK 2026: Lumie {{p:B07GB2MMK5}}, Hatch",
 "The best sunrise alarm clocks on Amazon UK: Lumie Sunrise Alarm, Bodyclock Glow 150, Dreamegg and Hatch Restore 3, with prices checked every morning.",
 f"the best cheap sunrise alarm is the Lumie Sunrise Alarm at {P('B07GB2MMK5')}. The Lumie Bodyclock Glow 150 is {P('B07HWGS78Y')}, the Dreamegg with white noise is {P('B0CYZNHG58')}, and the app-controlled Hatch Restore 3 is {P('B0H1QLY3RQ')}.",
 [("Lumie Sunrise Alarm", "B07GB2MMK5", "Best under £30", "great", "Sunrise, sunset and sounds."),
  ("Dreamegg sunrise alarm with white noise", "B0CYZNHG58", "For noisy streets", "good", "29 sounds."),
  ("Lumie Bodyclock Glow 150", "B07HWGS78Y", "Best Lumie step-up", "great", "10 sounds and a sleep sunset."),
  ("Hatch Restore 3", "B0H1QLY3RQ", "Best app and design", "good", "£149.99 earlier this month.")],
 [("Do sunrise alarm clocks work?", "Many people find it easier to wake up to gradual light than to a loud alarm on dark mornings. It won't make up for too little sleep."),
  ("Is a sunrise alarm the same as a SAD lamp?", "No. SAD lamps are far brighter, usually 10,000 lux, and you sit in front of one after you wake up. If low mood comes back every winter, speak to your GP."),
  ("Does the Hatch Restore 3 need a subscription?", "The alarm and basic sounds work without one. The wider sound library is part of a paid plan."),
  ("Is Lumie better than Hatch?", "Lumie is simpler and cheaper, with controls on the clock. Hatch looks better and has more to play with, but you set it up from your phone.")],
 [("Echo Dot deals", "echo-dot-deals-uk"), ("gifts for new homeowners", "gifts-for-new-homeowners-uk"), ("electric blanket deals", "electric-blanket-deals-uk")], HOME,
 "## How to choose\n\n- **Phone out of the bedroom:** Lumie. You don't need an app.\n- **Light sleeper or noisy road:** Dreamegg or Hatch, for the white noise.\n- **Sharing a bed:** choose one with adjustable brightness and put it on the side of whoever gets up first.\n- **Children:** set the same light for the same time each day. It gives them a clear signal that it's morning.\n\n## Set it up so it works\n\n- Place it at head height, within an arm's length.\n- Start the sunrise 30 minutes before you need to be up.\n- Keep the curtains closed so the light is the only change.\n- Leave the backup sound on for the first week.")

# 14 Pixel
page("google-pixel-9a-vs-pixel-10-uk", "Google Pixel 9a vs Pixel 10: which to buy? (UK 2026)",
 "Google Pixel 9a vs Pixel 10 UK: {{p:B0FXP86B4J}} vs {{p:B0FHJNDQBR}}",
 "Google Pixel 9a vs Pixel 10 compared: cameras, chip, memory, charging and today's Amazon UK SIM-free prices. Which Pixel is better value?",
 f"the Pixel 9a is {P('B0FXP86B4J')} and the Pixel 10 {P('B0FHJNDQBR')}, both SIM-free on Amazon. The 9a is the value pick and takes very good photos. Pay for the Pixel 10 if you want the 5x zoom camera, faster chip and magnetic charging.",
 [("Google Pixel 9a, SIM-free", "B0FXP86B4J", "Best value", "great", "Great main camera for the price."),
  ("Google Pixel 10, SIM-free", "B0FHJNDQBR", "Better cameras", "great", "Adds a 5x telephoto."),
  ("Google Pixel Buds 2a", "B0FJGBDM28", "Matching earbuds", "good", "Noise cancelling."),
  ("Google Pixel Buds Pro 2", "B0FJGBYK8B", "Better earbuds", "good", "Stronger noise cancelling.")],
 [("Is the Pixel 10 worth the extra?", "If you take photos of children, sport or concerts, yes: the 5x zoom is the biggest difference. For everyday snaps, messaging and maps, the 9a does it all."),
  ("How long will the Pixel 9a get updates?", "Google promises seven years of updates from launch for both phones, so the 9a is covered until 2032."),
  ("Should I buy the Pixel 10a instead?", "The 10a is newer than the 9a but very similar. Buy whichever is cheaper on the day."),
  ("SIM-free or on a contract?", "At these prices, buying the phone outright with a cheap SIM-only plan usually costs less over two years. Add up both totals before you sign.")],
 [("SIM-only deals", "sim-only-black-friday-deals-2026"), ("smartwatch deals", "smartwatch-deals-uk"), ("wireless earbuds deals", "wireless-earbuds-deals-uk"), ("power bank deals", "power-bank-deals-uk")], TECH,
 "## The differences\n\n- **Rear cameras:** two on the 9a (main and ultrawide), three on the 10 (adds a 5x telephoto)\n- **Memory:** 8GB on the 9a, 12GB on the 10\n- **Chip:** Tensor G4 on the 9a, Tensor G5 on the 10, which runs more of Google's AI features on the phone\n- **Charging:** the 10 is faster and has built-in magnets for Qi2 chargers\n- **Screen size:** 6.3 inches on both, with thinner borders on the 10\n- **Selfie camera:** fixed focus on the 9a, autofocus on the 10\n\n## Who should buy which?\n\n- **A teenager's first good phone, or a parent's upgrade:** Pixel 9a.\n- **Anyone coming from a Pixel 7 or 8:** Pixel 10. The 9a would feel like a sideways step.")

# 15 JBL Flip 7 vs Charge 6
page("jbl-flip-7-vs-charge-6-uk", "JBL Flip 7 vs Charge 6: which speaker to buy? (UK 2026)",
 "JBL Flip 7 vs Charge 6 UK: {{p:B0DXKMXPXW}} vs {{p:B0DXKNBQS6}}",
 "JBL Flip 7 vs Charge 6 compared: battery, sound, size and today's Amazon UK prices, plus the cheaper Go 4 and Bose SoundLink Flex.",
 f"the JBL Flip 7 is {P('B0DXKMXPXW')} and the Charge 6 {P('B0DXKNBQS6')}. With a gap this small, buy the Charge 6 for the garden or the beach: it's louder, lasts longer and can charge your phone. Buy the Flip 7 if you'll carry it every day.",
 [("JBL Charge 6", "B0DXKNBQS6", "Best for outdoors", "great", "More bass, charges your phone."),
  ("JBL Flip 7", "B0DXKMXPXW", "Best to carry", "great", "Up to 16 hours, fits a bottle pocket."),
  ("JBL Flip Essential 3", "B0GL3FXQ5B", "Cheaper Flip", "good", "£91.19 earlier this month."),
  ("JBL Clip 5", "B0CX94G62T", "Clips to a bag", "good", "Built-in carabiner."),
  ("JBL Go 4", "B0CX5BN16V", "Cheapest", "great", "Palm-sized for the shower or desk."),
  ("Bose SoundLink Flex (2nd Gen)", "B0D6WD2QSQ", "Not JBL", "good", "Clearer voices than most at this size.")],
 [("Is the Charge 6 louder than the Flip 7?", "Yes, and it has noticeably more bass because the cabinet is bigger. Indoors in a small room you may not need it."),
  ("Are the Flip 7 and Charge 6 waterproof?", "Both are rated IP68, so they survive dust, rain and a short dunk in fresh water. Rinse them after the sea."),
  ("Can you pair a Flip 7 with a Charge 6?", "Yes. Both support Auracast, so they can play the same music together. They don't work with older JBL speakers that only have PartyBoost."),
  ("Is the JBL Flip Essential 3 worth it?", "It's fine for a kitchen or bedroom. If the Flip 7 is only slightly more on the day, buy the Flip 7.")],
 [("JBL speaker deals", "jbl-speaker-deals-uk"), ("Bluetooth speaker deals", "bluetooth-speaker-deals-uk"), ("Bose deals", "bose-deals-uk"), ("gifts for music lovers", "gifts-for-music-lovers-uk")], TECH,
 "## The differences\n\n- **Battery:** up to 16 hours on the Flip 7, up to 28 on the Charge 6\n- **Size:** the Flip 7 is about the size of a large drinks can. The Charge 6 is bigger and weighs close to 1kg.\n- **Charge your phone:** only the Charge 6, through its USB-C port\n- **Waterproofing:** IP68 on both\n\n## Which should you buy?\n\n- **Commute, gym, hotel room:** Flip 7\n- **Garden, beach, camping:** Charge 6\n- **Shower or a child's bedroom:** Go 4\n- **Podcasts and radio:** Bose SoundLink Flex\n\n## What we've tracked\n\nThe Charge 6 has been £113 on most days this month and fell to £99 once, so a drop in the January sales is possible. The Flip 7 hasn't moved from £93.")

# 16 Kindle Scribe vs Scribe Colorsoft (both cut 14 Dec)
page("kindle-scribe-vs-scribe-colorsoft-uk", "Kindle Scribe vs Kindle Scribe Colorsoft: which to buy? (UK 2026)",
 "Kindle Scribe vs Colorsoft UK: {{p:B0FC1XB22K}} vs {{p:B0FC1ZVDRM}}",
 "Kindle Scribe vs Kindle Scribe Colorsoft compared: screen, battery, note-taking and today's Amazon UK sale prices. Is colour worth paying for?",
 f"the Kindle Scribe is {P('B0FC1XB22K')} with 32GB and {P('B0FC254WQH')} with 64GB. The Scribe Colorsoft 64GB is {P('B0FC1ZVDRM')}. Buy the standard Scribe unless you highlight and sketch in colour: it's sharper for reading, its battery lasts longer and it costs much less.",
 [("Amazon Kindle Scribe 32GB", "B0FC1XB22K", "Best for most people", "great", "11-inch screen with front light."),
  ("Amazon Kindle Scribe 64GB", "B0FC254WQH", "More storage", "good", "For lots of PDFs and audiobooks."),
  ("Amazon Kindle Scribe Colorsoft 64GB", "B0FC1ZVDRM", "Colour notes", "good", "£629.99 until 13 December."),
  ("MoKo case for 11-inch Scribe and Scribe Colorsoft", "B0H8Y9L69Y", "Case", "good", "Magnetic. Fits both models.")],
 [("Is the Kindle Scribe Colorsoft worth it?", "For colour-coded notes, diagrams and marking up documents, it can be. For comics, TechRadar's view is that a tablet is still the better buy at this price."),
  ("Can you write in books on a Kindle Scribe?", "You can add handwritten notes to most Kindle books and write directly on PDFs you send to it."),
  ("Is the Kindle Scribe good for students?", "Yes for reading PDFs and taking lecture notes without distractions. It doesn't run apps, so you'd still need a laptop."),
  ("Kindle Scribe or iPad?", "Scribe for long reading and handwriting with weeks of battery. iPad for colour, video, apps and typing.")],
 [("Kindle Scribe deals", "kindle-scribe-deals-uk"), ("Kindle deals", "kindle-black-friday-deals-2026"), ("Kindle vs Kindle Colorsoft", "kindle-vs-kindle-colorsoft-uk"), ("Kindle accessories", "kindle-accessories-uk")], TECH,
 "## The differences\n\n- **Screen:** both are 11-inch e-ink. The Scribe is 300ppi. The Colorsoft is 300ppi in black and white and 150ppi in colour.\n- **Battery when reading:** about 12 weeks on the Scribe, 8 on the Colorsoft\n- **Battery when writing:** about 3 weeks on the Scribe, 2 on the Colorsoft\n- **Front light:** on the Scribe models listed here and on every Colorsoft. A cheaper Scribe without a light also exists, so check the listing.\n- **Water:** neither is waterproof\n\n## What we've tracked\n\nAll three were cut on 14 December in Amazon's devices sale. Before that we tracked the 32GB Scribe at £449.99, the 64GB at £499.99 and the Colorsoft at £629.99.")

print(len(NEW), "pages:", " ".join(NEW))

# The stock status is a 15 Dec fact; {{checked}} rolls forward with the price bot, so give stock its own fixed date.
f = "content/posts/guide-ps5-stock-uk.json"; p = json.load(open(f))
p["intro"] = p["intro"].replace("Short answer (checked {{checked}})", "Short answer (stock checked 15 December 2026, prices checked {{checked}})")
assert "stock checked 15 December" in p["intro"]; json.dump(p, open(f, "w"), indent=2, ensure_ascii=False)
