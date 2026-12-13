# 13 Dec 2026 evening (generator copied from 1207/1212b): 13 new pages, 10 evergreen + 3 Christmas (STRATEGY risk 1: 2+ evergreen per Christmas page from 14 Dec).
# Hot list: winner cloning around the top ChatGPT landers (PS5, Apple Watch, iPad/iPhone, Echo, Switch 2): accessories and "which to buy" pages;
# Apple Watch Series 12 (launched at £369; Series 11 now cheaper on Amazon); Garmin vs Apple Watch; kids' smartwatches (Royal Mail / Which? lists);
# STRATEGY next ideas (Crocs, North Face, Jo Malone, gaming headsets); digital gifts you can still send at the last minute; teaching-assistant gifts (schools break up Fri 18 Dec).
# No browser this run: every card price is today's (12–13 Dec) API price from data/amz-prices.json, asserted below. Text uses live {{p:ASIN}} tokens.
import json, re, glob
D = json.load(open("data/amz-prices.json"))
BY = {}
for v in D.values():
    a = v.get("asin")
    if a and (a not in BY or v["at"] > BY[a]["at"]): BY[a] = v
def price(a):
    v = BY[a]; assert v["at"][:10] >= "2026-12-12", (a, v["at"]); assert not re.search(r"renewed|refurb|\(Re", v["title"], re.I), a
    return v["p"]
NOTE = "Amazon price refreshed every morning."
A = lambda a: f"https://www.amazon.co.uk/dp/{a}"
P = lambda a: "{{p:" + a + "}}"
NEW = []
def page(slug, title, seo, desc, short, picks, faqs, see, tags, extra=""):
    ds = [{"name": n, "retailer": "Amazon", "price": price(a), "url": A(a), "verdict": v, "verdictLevel": l, "note": f"{note} {NOTE}"} for (n, a, v, l, note) in picks]
    buy = [f"**{v}:** {n} ({P(a)})." for (n, a, v, l, note) in picks]
    body = "## Which to buy\n\n" + "\n".join(f"- {b}" for b in buy) + "\n\n" + "\n\n".join(f"### {q}\n\n{a}" for q, a in faqs) + (f"\n\n{extra}" if extra else "") + "\n\nSee also: " + ", ".join(f"[{t}](/guides/{s}/)" for t, s in see) + "."
    p = {"type": "guide", "date": "2026-12-13", "updated": "2026-12-13", "slug": slug, "tags": list(tags), "title": title, "seoTitle": seo, "description": desc,
         "intro": f"**Short answer (checked {{{{checked}}}}): {short}**\n\nAmazon prices on each card refresh every morning.", "body": body, "deals": ds}
    json.dump(p, open(f"content/posts/guide-{slug}.json", "w"), indent=2, ensure_ascii=False); NEW.append(slug)

TECH = ("tech",); GAME = ("tech", "gaming")

# 1 PS5 accessories (winner clone: PS5 is a top ChatGPT lander)
s = [("OIVO PS5 controller charging station", "B08S3FMVV7", "Under £15", "great", "Charges two DualSense pads in about 2 hours."),
     ("PowerA Twin Charging Station for DualSense", "B09C6D1C7C", "Officially licensed", "good", "Drop-in charging for two pads."),
     ("SteelSeries Arctis Nova 1 gaming headset", "B0B7X7PK9S", "Headset under £40", "great", "Light, comfortable, 3.5mm."),
     ("HyperX Cloud III wired headset", "B0C3BV19Q3", "Best wired headset", "great", "Big 53mm drivers, great mic."),
     ("PlayStation DualSense wireless controller, Midnight Black", "B094WLFGD3", "Second controller", "great", "Official Sony pad."),
     ("Turtle Beach Stealth 600 wireless (PS5 / PC)", "B0CZX7MB48", "Wireless", "good", "Low-latency 2.4GHz dongle."),
     ("PlayStation Plus Essential 12 months", "B0B27N737Y", "Online play", "good", "Online multiplayer plus monthly games."),
     ("PlayStation Portal remote player, Midnight Black", "B0DSPWD3RP", "Play in bed", "good", "Streams your PS5 to an 8-inch screen."),
     ("PlayStation DualSense Edge pro controller", "B0HL8TWPPR", "Serious players", "good", "Back buttons, swappable sticks.")]
page("ps5-accessories-uk", "Best PS5 accessories UK 2026: controllers, chargers, headsets",
 "Best PS5 Accessories UK: DualSense {{p:B094WLFGD3}}, Chargers From {{p:B08S3FMVV7}} (Prices Checked {{checked}})",
 "The best PS5 accessories on Amazon UK today: DualSense and DualSense Edge controllers, charging stations, SteelSeries, HyperX and Turtle Beach headsets, PS Plus and PlayStation Portal. Prices checked every morning.",
 f"the PS5 accessory most people need first is a second **DualSense controller** ({P('B094WLFGD3')}) and a charging station ({P('B08S3FMVV7')}); the best-value headset is the SteelSeries Arctis Nova 1 at {P('B0B7X7PK9S')}.",
 s, [("What accessories do you need for a PS5?", "A second controller for two-player games, a charging dock so pads are always ready, and a headset for online chat. PS Plus is needed for most online multiplayer."),
     ("Do PS4 controllers work on PS5?", "Only for PS4 games played on the PS5; PS5 games need a DualSense."),
     ("Will PS5 accessories be cheaper on Boxing Day?", "DualSense controllers and headsets are often cut again in the Boxing Day sale; check the price history on each card before you buy.")],
 [("PS5 deals", "ps5-black-friday-deals-2026"), ("PS5 games deals", "ps5-games-deals-uk"), ("PlayStation Portal deals", "playstation-portal-deals-uk")], GAME)

# 2 Switch 2 accessories
s = [("Nintendo Switch 2 carrying case and screen protector", "B0F3JT1NT8", "Protect it first", "great", "Official-style case plus protector."),
     ("Nintendo eShop card £25 (download code)", "B07VGTDH4G", "Digital, arrives by email", "great", "UK accounts only."),
     ("Nintendo Switch 2 Camera", "B0F3JNJXQ5", "GameChat", "good", "Video chat and camera games."),
     ("SanDisk microSD Express 256GB (Switch 2)", "B0DFQGVLYF", "More storage", "great", "Switch 2 needs microSD Express cards."),
     ("Nintendo Switch 2 Joy-Con pair, Blue/Red", "B0F3JM95S4", "Extra players", "good", "Second pair for multiplayer."),
     ("Nintendo Switch 2 Pro Controller", "B0F3JR79YY", "Best controller", "great", "Long battery, rear buttons.")]
page("nintendo-switch-2-accessories-uk", "Best Nintendo Switch 2 accessories UK 2026",
 "Best Switch 2 Accessories UK: Pro Controller {{p:B0F3JR79YY}}, microSD Express {{p:B0DFQGVLYF}} (Checked {{checked}})",
 "The best Nintendo Switch 2 accessories on Amazon UK today: carrying case and screen protector, microSD Express card, Pro Controller, Joy-Con pair, Switch 2 Camera and eShop cards. Prices checked every morning.",
 f"buy a **case and screen protector** first ({P('B0F3JT1NT8')}), then a **microSD Express card** ({P('B0DFQGVLYF')} for 256GB) because Switch 2 games are big; the best controller is the Switch 2 Pro Controller at {P('B0F3JR79YY')}.",
 s, [("Do old microSD cards work in the Switch 2?", "Only for screenshots and videos copied over; to store and play Switch 2 games from a card it must be a microSD Express card."),
     ("Do Switch 1 controllers work on Switch 2?", "Yes, original Joy-Con and Pro Controllers work, but the Switch 2 Joy-Con add mouse controls and the C button for GameChat."),
     ("What is the best Switch 2 accessory for Christmas?", "The Pro Controller for gamers, or an eShop card if you're not sure which game they want: it arrives by email.")],
 [("Switch 2 deals", "nintendo-switch-2-black-friday-deals-2026"), ("Switch 2 games deals", "nintendo-switch-2-games-deals-uk"), ("PS5 vs Switch 2", "ps5-vs-nintendo-switch-2")], GAME)

# 3 iPhone 17 accessories (winner clone: Apple pages land ChatGPT traffic)
s = [("Anker USB-C to USB-C 60W cable, 2-pack", "B088NRLMPV", "Under £10", "great", "Braided, 1.8m."),
     ("TOCOL iPhone 17 MagSafe case", "B0FDKXNZCQ", "Case under £10", "good", "Raised camera lip."),
     ("Anker Nano 30W USB-C charger", "B0CD75QL17", "Fast charger", "great", "Small GaN plug; fast-charges any iPhone."),
     ("Anker Zolo magnetic power bank 10,000mAh", "B0DCNKDS5B", "MagSafe power bank", "great", "Snaps on the back."),
     ("Apple MagSafe Charger (1m)", "B0DGHXKNVD", "Official", "good", "Apple's own puck."),
     ("Belkin BoostCharge 3-in-1 Qi2 magnetic charger", "B0F8NSVFSN", "iPhone + Watch + AirPods", "great", "Folds flat for travel."),
     ("Anker MagGo 10,000mAh Qi2 power bank", "B0D7DKJ75M", "Fastest wireless", "good", "15W Qi2, slim.")]
page("iphone-17-accessories-uk", "Best iPhone 17 accessories UK 2026: chargers, cases, MagSafe",
 "Best iPhone 17 Accessories UK: Chargers From {{p:B0CD75QL17}}, MagSafe Power Banks (Prices Checked {{checked}})",
 "The best iPhone 17 accessories on Amazon UK today: fast USB-C chargers, Anker cables, MagSafe cases, Apple MagSafe Charger, Belkin 3-in-1 Qi2 stand and MagSafe power banks. Prices checked every morning.",
 f"an iPhone 17 doesn't come with a plug, so start with the **Anker Nano 30W charger** ({P('B0CD75QL17')}); the best MagSafe power bank is the Anker Zolo at {P('B0DCNKDS5B')}, and the Belkin 3-in-1 Qi2 stand charges iPhone, Watch and AirPods at once for {P('B0F8NSVFSN')}.",
 s, [("Does the iPhone 17 come with a charger?", "No, only a USB-C cable. Any 20W+ USB-C plug fast-charges it; 30W is a sensible buy."),
     ("Is Qi2 the same as MagSafe?", "Qi2 uses the same magnets and works with every MagSafe iPhone; Qi2 chargers like the Belkin and Anker MagGo charge at up to 15W."),
     ("What is the best iPhone accessory gift under £30?", f"The Anker Zolo magnetic power bank ({P('B0DCNKDS5B')}) or Apple's own MagSafe Charger ({P('B0DGHXKNVD')}).")],
 [("Apple deals UK", "apple-deals-uk"), ("AirPods Pro deals", "airpods-pro-deals-uk"), ("tech gifts under £50", "tech-gifts-under-50-uk")], ("tech", "apple"))

# 4 Which Echo Show
s = [("Echo Show 5 (newest gen)", "B09B2R18PG", "Bedside / alarm clock", "great", "5.5-inch screen, sunrise alarm."),
     ("Echo Show 5 Kids", "B09KJ4ZDD3", "Kids' rooms", "good", "Includes a year of Amazon Kids+."),
     ("Echo Show 8 (3rd gen, 2023)", "B0BLS36M5R", "Best value", "great", "8-inch HD, spatial audio, smart home hub."),
     ("Amazon Echo Show 11 (newest gen)", "B0DTQM7MHB", "Kitchen", "great", "11-inch Full HD, best for recipes and video calls."),
     ("Echo Show 8 (newest gen)", "B0DTQFN969", "Newest 8-inch", "good", "8.7-inch, better speakers."),
     ("Amazon Echo Show 15 (newest gen)", "B0C7XNR559", "Wall / family hub", "good", "15.6-inch, built-in Fire TV.")]
page("which-echo-show-to-buy-uk", "Echo Show 5 vs 8 vs 11 vs 15: which Echo Show to buy (UK 2026)",
 "Echo Show 5 vs 8 vs 11 vs 15 UK: Which to Buy? Show 5 {{p:B09B2R18PG}}, Show 8 {{p:B0BLS36M5R}} (Checked {{checked}})",
 "Which Echo Show should you buy? Echo Show 5, 8 (2023 and newest), 11 and 15 compared with today's Amazon UK prices: best for bedside, kitchen, video calls and family hubs. Prices checked every morning.",
 f"for most homes the **Echo Show 8 (3rd gen)** at {P('B0BLS36M5R')} is the best value; the Echo Show 5 ({P('B09B2R18PG')}) is the bedside alarm clock pick, and the **Echo Show 11** ({P('B0DTQM7MHB')}) is the one for the kitchen.",
 s, [("What is the difference between the Echo Show 5 and 8?", "The 8 has a bigger, sharper screen, much better sound and a smart home hub; the 5 is a compact alarm clock with a screen."),
     ("Is the newest Echo Show 8 worth paying more for?", "Only if sound matters most: the 2023 Echo Show 8 does the same things for less today."),
     ("Which Echo Show is best for video calls?", "The Echo Show 11 or 15: bigger screens and wide cameras that follow you around the room.")],
 [("Echo Show deals", "echo-show-deals-uk"), ("Echo Dot vs Echo Show", "echo-dot-vs-echo-show-uk"), ("smart home gifts", "smart-home-gifts-uk")], ("tech", "amazon-devices"))

# 5 Apple Watch Series 11 vs Series 12
s = [("Apple Watch SE 3 GPS 40mm", "B0HJ9VKGVW", "Cheapest", "great", "Always-on screen, S10 chip."),
     ("Apple Watch Series 11 GPS 46mm", "B0GDP7PK9N", "Best value", "great", "Last year's model, now discounted."),
     ("Apple Watch Series 12 GPS 42mm", "B0HJBD17FW", "Newest", "good", "Launched at £369; 50-hour battery mode."),
     ("Apple Watch Ultra 3 GPS + Cellular 49mm", "B0FTXSJW18", "Outdoors", "good", "Titanium, biggest battery."),
     ("Dirrelo silicone sport band (44–49mm)", "B0DT9JNP3P", "Spare strap", "good", "Cheap second band.")]
page("apple-watch-series-11-vs-series-12-uk", "Apple Watch Series 11 vs Series 12: which to buy in the UK",
 "Apple Watch Series 11 vs 12 UK: Series 11 {{p:B0GDP7PK9N}} vs Series 12 {{p:B0HJBD17FW}} (Checked {{checked}})",
 "Apple Watch Series 11 vs Series 12 with today's Amazon UK prices: is the Series 12 worth the extra, or is the discounted Series 11 the better buy? Plus SE 3 and Ultra 3. Prices checked every morning.",
 f"the **Series 11** is the better buy for most people at {P('B0GDP7PK9N')} (46mm) against {P('B0HJBD17FW')} for the 42mm **Series 12**; the Series 12's longer battery is the main reason to pay more. On a budget, the SE 3 is {P('B0HJ9VKGVW')}.",
 s, [("Is the Apple Watch Series 12 worth it over the Series 11?", "If battery life matters most, yes; otherwise the Series 11 does nearly everything for much less while it's discounted."),
     ("Note on sizes", "The Series 11 card is the larger 46mm and the Series 12 card is the 42mm; check the size on Amazon before buying."),
     ("Will the Series 12 be cheaper on Boxing Day?", "New Apple Watches rarely drop much in their first Christmas; the Series 11 is where the discounts are.")],
 [("Apple Watch deals", "apple-watch-deals-uk"), ("Apple Watch SE 3 vs Series 11", "apple-watch-se-3-vs-series-11"), ("Apple deals UK", "apple-deals-uk")], ("tech", "apple"))

# 6 Garmin vs Apple Watch
s = [("Apple Watch SE 3 GPS 40mm", "B0HJ9VKGVW", "Cheapest Apple", "great", "Best for iPhone users on a budget."),
     ("Garmin Forerunner 165", "B0CT3SGHXL", "Cheapest Garmin runner", "great", "AMOLED, up to 11 days' battery."),
     ("Garmin Vivoactive 6", "B0FHBYJCS9", "All-rounder", "great", "Works with iPhone and Android."),
     ("Apple Watch Series 11 GPS 46mm", "B0GDP7PK9N", "Best smartwatch", "great", "Apps, Apple Pay, calls."),
     ("Garmin Venu 4 41mm", "B0FRGDGRXY", "Garmin's Apple Watch rival", "good", "Health focus, long battery."),
     ("Garmin fēnix 8 47mm", "B0DC6ZD31R", "Adventure", "good", "Multi-week battery, maps.")]
page("garmin-vs-apple-watch-uk", "Garmin vs Apple Watch: which should you buy? (UK 2026)",
 "Garmin vs Apple Watch UK 2026: Forerunner 165 {{p:B0CT3SGHXL}} vs Apple Watch SE 3 {{p:B0HJ9VKGVW}} (Checked {{checked}})",
 "Garmin vs Apple Watch with today's Amazon UK prices: battery life, running and fitness, smart features and which suits iPhone or Android users. Forerunner, Vivoactive, Venu and fēnix vs SE 3 and Series 11.",
 f"buy an **Apple Watch** if you want the best smartwatch for an iPhone (SE 3 {P('B0HJ9VKGVW')}, Series 11 {P('B0GDP7PK9N')}); buy a **Garmin** if you want a week or more of battery and serious running data (Forerunner 165 {P('B0CT3SGHXL')}, Vivoactive 6 {P('B0FHBYJCS9')}).",
 s, [("Is Garmin better than Apple Watch for running?", "Yes for most runners: better GPS training metrics, recovery advice and days rather than hours of battery."),
     ("Does a Garmin work with an iPhone?", "Yes, all of these Garmins work with iPhone and Android; Apple Watch only works with iPhone."),
     ("Which has better battery life?", "Garmin by a long way: about 10–14 days for the Forerunner 165 and Vivoactive 6 against 1–2 days for an Apple Watch.")],
 [("Garmin deals", "garmin-deals-uk"), ("Apple Watch deals", "apple-watch-deals-uk"), ("Fitbit vs Garmin", "fitbit-vs-garmin-uk")], ("tech", "smartwatches"))

# 7 kids' smartwatches
s = [("VTech KidiZoom Smart Watch MAX", "B0C6Q8CV8V", "Ages 4–9", "great", "Camera, games, no SIM needed."),
     ("VTech KidiZoom Smartwatch DX4", "B0CSD1FZXN", "Newest KidiZoom", "good", "Dual camera, step counter."),
     ("4G kids' smartwatch with GPS tracker", "B0HMR7NWFJ", "GPS on a budget", "good", "Video call, SOS; needs a nano SIM."),
     ("Kids' 4G GPS smartwatch with video calling", "B0HHMVGV22", "Calls and tracking", "good", "Needs a nano SIM."),
     ("Garmin Bounce 2 LTE kids' smartwatch", "B0FRG6MXMM", "Best overall", "great", "Garmin build, LTE calls and location.")]
page("kids-smartwatch-uk", "Best kids' smartwatches UK 2026: GPS, calling and KidiZoom",
 "Best Kids' Smartwatch UK 2026: KidiZoom {{p:B0C6Q8CV8V}}, Garmin Bounce 2 (Prices Checked {{checked}})",
 "The best kids' smartwatches on Amazon UK today: VTech KidiZoom for younger children (no SIM), 4G GPS watches with calling and SOS, and the Garmin Bounce 2 LTE. Prices checked every morning.",
 f"for under-8s the **VTech KidiZoom Smart Watch MAX** ({P('B0C6Q8CV8V')}) is the easy pick: camera and games, no SIM or contract. For calling and live location, the **Garmin Bounce 2** ({P('B0FRG6MXMM')}) is the best-built; budget 4G GPS watches start at {P('B0HMR7NWFJ')}.",
 s, [("Do kids' GPS watches need a SIM card?", "Yes, the 4G calling and tracking watches need a nano SIM with data (a cheap SIM-only plan); the KidiZoom watches don't."),
     ("What age is a smartwatch suitable for?", "KidiZoom from about 4; GPS calling watches from about 6, often instead of a first phone."),
     ("Can I limit who calls my child's watch?", "Yes, calling watches let parents set an approved contact list in the app.")],
 [("VTech KidiZoom deals", "vtech-kidizoom-deals-uk"), ("best tablet for kids", "best-tablet-for-kids-uk"), ("gifts for 8 year old girls", "gifts-for-8-year-old-girls-uk")], ("tech", "kids"))

# 8 gaming headsets
s = [("Razer Kraken X Lite", "B07XC936P8", "Under £20", "great", "Light, 7.1 surround on PC."),
     ("HyperX Cloud Stinger 2", "B0B8PGDMWK", "Under £30", "great", "Comfortable, swivel-to-mute mic."),
     ("Razer BlackShark V2 X", "B086PKMZ21", "Esports pick", "great", "Great mic for the price."),
     ("SteelSeries Arctis Nova 1", "B0B7X7PK9S", "All consoles", "great", "PC, PS5, Xbox, Switch."),
     ("Logitech G Pro X SE wired", "B0CYJF4KG7", "Pro feel", "good", "Detachable mic."),
     ("HyperX Cloud III wired", "B0C3BV19Q3", "Best wired", "great", "53mm drivers."),
     ("Turtle Beach Stealth 500 wireless (Xbox)", "B0DVZ9ZDMD", "Wireless for Xbox", "good", "Long battery."),
     ("Turtle Beach Stealth 600 wireless (PS5 / PC)", "B0CZX7MB48", "Wireless for PS5", "good", "Low-latency dongle."),
     ("SteelSeries Arctis Nova 7 Wireless Gen 2", "B0FS7JXWJG", "Best wireless", "good", "2.4GHz + Bluetooth together.")]
page("gaming-headset-deals-uk", "Gaming headset deals UK 2026: PS5, Xbox and PC",
 "Gaming Headset Deals UK Today: From {{p:B07XC936P8}}, HyperX Cloud III {{p:B0C3BV19Q3}} (Prices Checked {{checked}})",
 "The best gaming headset deals on Amazon UK today for PS5, Xbox, Switch and PC: Razer Kraken X Lite and BlackShark V2 X, HyperX Cloud Stinger 2 and Cloud III, SteelSeries Arctis Nova 1 and 7, Turtle Beach Stealth. Prices checked every morning.",
 f"the best cheap gaming headset is the **Razer Kraken X Lite** at {P('B07XC936P8')}; the best all-round wired headset is the **HyperX Cloud III** at {P('B0C3BV19Q3')}, and for wireless on PS5 the Turtle Beach Stealth 600 is {P('B0CZX7MB48')}.",
 s, [("Which gaming headset works on PS5 and Xbox?", "Any wired 3.5mm headset (Arctis Nova 1, Cloud III, BlackShark V2 X) works on both through the controller; wireless headsets are usually made for one console, so check the version."),
     ("Is a wireless gaming headset worth it?", "Yes if you sit away from the console; wired is cheaper and never needs charging."),
     ("What is the best gaming headset for a child?", "The HyperX Cloud Stinger 2 or Razer Kraken X Lite: light, cheap and easy to replace.")],
 [("PS5 accessories", "ps5-accessories-uk"), ("gifts for gamers", "gifts-for-gamers-uk"), ("gaming gifts under £25", "gaming-gifts-under-25-uk")], GAME)

# 9 Crocs
s = [("Crocs Classic Clog, kids", "B09642KTF3", "Kids", "great", "Light, washable."),
     ("Crocs Classic Lined Clog, adult", "B078VXHVMM", "Winter (fleece-lined)", "great", "The cosy one for December."),
     ("Crocs Classic Clog, adult, Black", "B0014C5S7S", "The original", "great", "Unisex sizing."),
     ("Crocs Echo Clog, adult", "B0C4J1R6PX", "Chunky style", "good", "Price varies by size and colour.")]
page("crocs-deals-uk", "Crocs deals UK 2026: Classic, Lined and kids' clogs",
 "Crocs Deals UK Today: Lined Clog {{p:B078VXHVMM}}, Kids' Classic {{p:B09642KTF3}} (Prices Checked {{checked}})",
 "Crocs deals on Amazon UK today: Classic Clog for adults and kids, the fleece-lined Classic Lined Clog for winter and the Echo Clog. Prices change by size and colour, so check yours. Checked every morning.",
 f"the best Crocs deal for winter is the **Classic Lined Clog** at {P('B078VXHVMM')}; kids' Classic Clogs are {P('B09642KTF3')} and the adult Classic is {P('B0014C5S7S')}. Amazon's price changes by size and colour, so pick yours on the page.",
 s, [("Do Crocs come up big or small?", "Classic Clogs are a roomy fit; if you're between sizes, most people size down. Adult sizes are unisex (men's size first)."),
     ("Are lined Crocs warm enough for winter?", "Yes for indoors and short trips out: the fleece liner makes them a slipper-style shoe."),
     ("Are Crocs cheaper on Amazon?", "Often, but only in some sizes and colours; the price on each card is for the listed size.")],
 [("Ugg slippers deals", "ugg-slippers-deals-uk"), ("stocking fillers for kids", "stocking-fillers-for-kids"), ("dressing gown deals", "dressing-gown-deals-uk")], ("fashion",))

# 10 North Face
s = [("The North Face Kids Court Jester backpack", "B0CYTGJBXM", "School bag", "great", "24.6L."),
     ("The North Face Men's Antora waterproof jacket", "B0CNBPT6DG", "Rain jacket", "great", "Waterproof and windproof."),
     ("The North Face Men's Retro Denali fleece", "B0CNBGZP15", "Fleece", "good", "The classic 90s fleece."),
     ("The North Face Teen 1996 Retro Nuptse", "B0CM84V9JF", "Teens", "good", "Puffer teens ask for."),
     ("The North Face Women's Nuptse Short Jacket", "B0BM7GTXRJ", "The icon", "good", "Women's cropped Nuptse.")]
page("north-face-deals-uk", "The North Face deals UK 2026: Nuptse, Denali, Antora",
 "North Face Deals UK Today: Antora Jacket {{p:B0CNBPT6DG}}, Nuptse, Denali (Prices Checked {{checked}})",
 "The North Face deals on Amazon UK today: Antora waterproof jacket, Retro Denali fleece, 1996 Retro Nuptse for teens, women's Nuptse and kids' backpacks. Prices vary by size and colour. Checked every morning.",
 f"the best North Face deal today is the men's **Antora waterproof jacket** at {P('B0CNBPT6DG')}; the teen **1996 Retro Nuptse** is {P('B0CM84V9JF')} and the Retro Denali fleece is {P('B0CNBGZP15')}. Prices change by size and colour.",
 s, [("Is the North Face Nuptse warm?", "Very: it's a 700-fill down puffer made for cold, dry days; it isn't waterproof, so pair it with a rain jacket for wet weather."),
     ("Does the North Face go on sale after Christmas?", "Yes, Boxing Day and January usually bring discounts on last season's colours; core black sizes sell out first."),
     ("Is it real North Face on Amazon?", "Buy where the seller is Amazon or The North Face's own store, and check the seller on the product page.")],
 [("gifts for teenage boys", "gifts-for-teenage-boys-2026"), ("Christmas gifts for men", "christmas-gifts-for-men-2026"), ("dressing gown deals", "dressing-gown-deals-uk")], ("fashion", "winter"))

# 11 Jo Malone
s = [("Jo Malone London Cologne Discovery Collection", "B0BT866B4R", "Best gift under £30", "great", "Five mini colognes to try."),
     ("Jo Malone Peony & Blush Suede cologne 30ml", "B00EFQMDTQ", "Bestseller", "great", "Floral, soft."),
     ("Jo Malone Myrrh & Tonka scented candle", "B0CSHGTJVQ", "Candle", "good", "Warm winter scent."),
     ("Jo Malone Cream Cracker gift set", "B0H9N9S55Q", "Christmas cracker", "good", "English Pear & Freesia cologne and more."),
     ("Jo Malone English Pear & Freesia cologne 100ml", "B0849B9DXR", "Their signature", "great", "Big bottle."),
     ("Jo Malone Wood Sage & Sea Salt cologne 100ml", "B00VL1H4KQ", "Unisex", "good", "Fresh, works for him too.")]
page("jo-malone-deals-uk", "Jo Malone deals UK 2026: colognes, candles and gift sets",
 "Jo Malone Deals UK Today: Discovery Set {{p:B0BT866B4R}}, English Pear & Freesia {{p:B0849B9DXR}} (Checked {{checked}})",
 "Jo Malone London deals on Amazon UK today: the Cologne Discovery Collection, English Pear & Freesia, Wood Sage & Sea Salt, Peony & Blush Suede, Myrrh & Tonka candle and the Christmas Cream Cracker. Prices checked every morning.",
 f"the best Jo Malone gift for the money is the **Cologne Discovery Collection** at {P('B0BT866B4R')}; for a full bottle, **English Pear & Freesia 100ml** is {P('B0849B9DXR')}, and Wood Sage & Sea Salt (the unisex favourite) is {P('B00VL1H4KQ')}.",
 s, [("What is the most popular Jo Malone scent?", "English Pear & Freesia, followed by Wood Sage & Sea Salt and Peony & Blush Suede."),
     ("Is Jo Malone on Amazon genuine?", "Check the seller on each product page and buy from well-rated sellers or Amazon itself."),
     ("What's a good Jo Malone gift under £30?", f"The Cologne Discovery Collection ({P('B0BT866B4R')}): five minis so they can find their favourite.")],
 [("perfume deals", "perfume-deals-uk"), ("beauty gift sets", "beauty-gift-sets-uk"), ("Christmas gifts for women", "christmas-gifts-for-women-2026")], ("beauty", "gifts"))

# 12 digital gifts (last minute)
s = [("Roblox digital gift card, 1,000 Robux", "B081KHS89M", "Kids", "great", "Code by email."),
     ("Fortnite eGift card", "B0FFSNTC33", "Fortnite players", "great", "Delivered by email or SMS."),
     ("PlayStation Store £20 (download code)", "B00GUXZUSS", "PS5 / PS4", "great", "UK accounts only."),
     ("Nintendo eShop £25 (download code)", "B07VGTDH4G", "Switch / Switch 2", "great", "UK accounts only."),
     ("Xbox gift card £70 (digital code)", "B07VDGW9TW", "Discounted", "great", "£70 of credit for less."),
     ("Uber eGift card", "B0FPFCCFJ6", "Rides and Uber Eats", "good", "Delivered by email or SMS.")]
page("digital-christmas-gifts-uk", "Digital Christmas gifts UK 2026: codes you can send by email",
 "Digital Christmas Gifts UK 2026: Robux, Fortnite, PlayStation, Xbox Codes by Email (Checked {{checked}})",
 "Digital Christmas gifts you can buy on Amazon UK and send by email, even on Christmas Eve: Roblox, Fortnite, PlayStation Store, Nintendo eShop and discounted Xbox codes, and Uber eGift cards. Checked every morning.",
 f"the gifts that still arrive when delivery has stopped are **digital codes sent by email**: Roblox 1,000 Robux is {P('B081KHS89M')}, a PlayStation Store £20 code is {P('B00GUXZUSS')}, and today's best deal is the £70 Xbox code at {P('B07VDGW9TW')}.",
 s, [("Can I buy a gift card on Christmas Day?", "Yes for digital codes: they're emailed in minutes, so you can print or forward them on the day."),
     ("Do console gift cards work on any account?", "PlayStation, Nintendo and Xbox codes from Amazon UK are for UK accounts."),
     ("How do I give a digital code as a present?", "Write the code in a card or print the email; the person redeems it in their console's store or the Roblox/Fortnite app.")],
 [("Christmas gift cards", "gift-cards-christmas-uk"), ("last-minute Christmas gifts", "last-minute-christmas-gifts-uk"), ("gaming gifts under £25", "gaming-gifts-under-25-uk")], ("christmas", "gifts"))

# 13 teaching assistants
s = [("Cadbury Roses tub", "B07TW3ZQMK", "Share with the class team", "great", "Classic thank-you tub."),
     ("Cath Kidston hand cream trio, 3 x 30ml", "B0GMHJ6N5G", "Under £10", "great", "Shea butter hand creams."),
     ("Thermos ThermoCafé 420ml travel mug", "B00K1BBSCM", "Playground duty", "great", "Hot drinks outside."),
     ("Lindt Lindor milk Christmas selection box", "B08FS8BK56", "Chocolate", "good", "Christmas box."),
     ("NEOM Happiness travel candle", "B00LC6KR8Q", "Treat", "good", "Mini luxury candle."),
     ("Yankee Candle Christmas mini votive set, 4 pack", "B0FH63DNM8", "Festive", "good", "Four Christmas scents.")]
page("gifts-for-teaching-assistants-uk", "Christmas gifts for teaching assistants and nursery staff UK 2026",
 "Christmas Gifts for Teaching Assistants & Nursery Staff UK 2026: From {{p:B0GMHJ6N5G}} (Checked {{checked}})",
 "Christmas gifts for teaching assistants, nursery staff and childminders on Amazon UK, mostly under £15: Cadbury Roses, Lindt, Cath Kidston hand creams, Thermos travel mug, NEOM and Yankee candles. Order by 15 Dec for the last day of term.",
 f"a teaching assistant gift doesn't need to cost more than £5–£15: a **Cath Kidston hand cream trio** ({P('B0GMHJ6N5G')}), a **Thermos travel mug** for playground duty ({P('B00K1BBSCM')}) or a **Cadbury Roses tub** to share ({P('B07TW3ZQMK')}). Most schools break up on Friday 18 December.",
 s, [("How much should I spend on a teaching assistant's gift?", "£5–£10 is normal; many parents give the class teacher and TA the same thing, or chip in for a joint gift."),
     ("What do nursery staff actually like?", "Consumables: chocolates, hand cream, a candle or a coffee shop card. A handwritten card from the child matters most."),
     ("When should I order to arrive before school breaks up?", "With Prime, order by about Tuesday 15 December for delivery before the last day of term.")],
 [("Christmas gifts for teachers", "christmas-gifts-for-teachers-uk"), ("Christmas gifts for your team at work", "christmas-gifts-for-team-at-work-uk"), ("Secret Santa under £10", "secret-santa-gifts-under-10")], ("christmas", "gifts"))

print("new pages:", len(NEW), NEW)
