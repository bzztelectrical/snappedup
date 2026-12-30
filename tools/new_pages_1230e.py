# 30 Dec 2026 evening run: 7 hand-built "<model> deals UK" pages for models the family generator can't group, each with a
# "How they compare" table against its nearest rivals. Prices: data/amz-prices.json dated 29-30 Dec only (asserted). No browser.
import json, re, os
D = json.load(open("data/amz-prices.json"))
BY = {}
for v in D.values():
    a = v.get("asin")
    if a and v.get("p") and (a not in BY or v["at"] > BY[a]["at"]): BY[a] = v
def price(a):
    v = BY[a]; assert v["at"][:10] >= "2026-12-29", (a, v["at"]); assert not re.search(r"renewed|refurb|\(Re\b", v["title"], re.I), a
    return v["p"]
TODAY = "2026-12-30"
NOTE = "Amazon price refreshed every morning."
A = lambda a: f"https://www.amazon.co.uk/dp/{a}"
P = lambda a: "{{p:" + a + "}}"
R = lambda a: "{{range:" + a + "}}"
NEW = []
def page(slug, model, lead, short, picks, table, faqs, see, tags):
    assert not os.path.exists(f"content/posts/guide-{slug}.json"), slug
    ds = [{"name": n, "retailer": "Amazon", "price": price(a), "url": A(a), "verdict": v, "verdictLevel": l, "note": f"{note} {NOTE}"} for (n, a, v, l, note) in picks]
    buy = "\n".join(f"- **{v}:** {n} ({P(a)}). {note}" for (n, a, v, l, note) in picks)
    tab = "| Model | Today on Amazon | Our daily checks | Best for |\n|---|---|---|---|\n" + "\n".join(f"| {n} | {P(a)} | {R(a)} | {b} |" for n, a, b in table)
    body = (f"## Which {model} to buy\n\n{buy}\n\n## How they compare\n\n{tab}\n\n" + "\n\n".join(f"### {q}\n\n{x}" for q, x in faqs)
            + "\n\nSee also: " + ", ".join(f"[{t}](/guides/{s}/)" for t, s in see if os.path.exists(f"content/posts/guide-{s}.json")) + ".")
    p = {"type": "guide", "date": TODAY, "updated": TODAY, "slug": slug, "tags": list(tags),
         "title": f"{model} deals UK: today's cheapest prices",
         "seoTitle": f"{model} Deals UK: Cheapest Price Today {P(lead)} (Checked {{{{checked}}}})",
         "description": f"{model} deals in the UK: today's Amazon price for every version, how it compares with its nearest rivals, and whether to buy now or wait. Checked every morning.",
         "intro": f"**Short answer (checked {{{{checked}}}}): {short}**\n\nAmazon prices on each card refresh every morning.", "body": body, "deals": ds}
    json.dump(p, open(f"content/posts/guide-{slug}.json", "w"), indent=2, ensure_ascii=False); NEW.append(slug)
g, o = "great", "good"
WAIT = "Amazon's biggest cuts usually come in the January sales, Prime Day (July) and Black Friday. The table above shows the lowest and highest prices we've recorded for each model, so you can see whether today is a good day."


# Picked from Amazon best-seller ranks in today's feed (#1 in their category on 30 Dec): Roborock Qrevo S5V/S Pro, Jackery Explorer 240 v2,
# Yamaha P-145, Galaxy A17 5G, eero 6+, Ninja Blast, Fitbit Air. Left out: a £319.99 Qrevo S Pro and a £159 Galaxy A17 listing with no named
# seller (the official/Amazon listings are £549.99 and £195), Renewed S8 MaxV Ultra, Amazon Global imports.

page("roborock-qrevo-deals-uk", "Roborock Qrevo", "B0FJRR6P4L",
 f"the cheapest Roborock Qrevo on Amazon UK today is the Qrevo S5V at {P('B0FJRR6P4L')}, Amazon's best-selling robot vacuum this week. The Qrevo S Pro is {P('B0GHJVJWDH')}, the Qrevo Curv 2 Pro {P('B0G2SDJML8')} and the Qrevo 2 Pro {P('B0GZZTR2H1')}. If you don't need a self-emptying, mop-washing dock, the Roborock Q7 M5 is {P('B0HN76YSJQ')}.",
 [("Roborock Qrevo S5V", "B0FJRR6P4L", "Cheapest Qrevo", g, "12,000Pa suction, edge-mopping arm and an all-in-one dock."),
  ("Roborock Qrevo S Pro", "B0GHJVJWDH", "More suction", o, "18,500Pa suction; sold by Roborock's official store."),
  ("Roborock Qrevo Curv 2 Pro", "B0G2SDJML8", "Best for pet hair", o, "25,000Pa and a tangle-free brush; curved dock."),
  ("Roborock Qrevo 2 Pro", "B0GZZTR2H1", "Top of the Qrevo range", o, "25,000Pa HyperSuction with FlexiArm mopping."),
  ("Roborock Q7 M5", "B0HN76YSJQ", "Budget Roborock", o, "Vacuum and mop without the washing dock.")],
 [("Qrevo S5V", "B0FJRR6P4L", "Most homes, best value"),
  ("Qrevo S Pro", "B0GHJVJWDH", "Thicker carpets"),
  ("Qrevo Curv 2 Pro", "B0G2SDJML8", "Pets and long hair"),
  ("Qrevo 2 Pro", "B0GZZTR2H1", "Strongest suction"),
  ("Q7 M5", "B0HN76YSJQ", "Lowest price")],
 [("What's the cheapest Roborock Qrevo in the UK today?", f"On Amazon UK it's the Qrevo S5V at {P('B0FJRR6P4L')} (checked {{{{checked}}}}). Every card above refreshes each morning."),
  ("Which Roborock Qrevo should I buy?", "For most homes the Qrevo S5V does the job: strong enough for carpets and hard floors, with a dock that empties the bin and washes and dries the mop. Pay more for the Curv 2 Pro or Qrevo 2 Pro if you have pets, thick carpets or long hair."),
  ("Is the Roborock Qrevo worth it over a cheaper robot vacuum?", f"The dock is the difference: a Qrevo empties itself and washes its mop, so you touch it every few weeks rather than every day. If you only need vacuuming, the Q7 M5 at {P('B0HN76YSJQ')} costs much less."),
  ("Roborock or Dreame?", "Both make strong mop-and-vacuum robots at similar prices. See our Roborock vs Dreame guide for how the current models compare."),
  ("Will the Roborock Qrevo be cheaper soon?", WAIT)],
 [("Roborock deals", "roborock-deals-uk"), ("Roborock vs Dreame", "roborock-vs-dreame-uk"), ("robot vacuum deals", "robot-vacuum-deals-uk"), ("Dreame deals", "dreame-deals-uk")], ("home",))

page("jackery-explorer-240-deals-uk", "Jackery Explorer 240 v2", "B0CYPKY7NQ",
 f"the Jackery Explorer 240 v2 is {P('B0CYPKY7NQ')} on Amazon UK today, sold by Jackery UK, and it's Amazon's best-selling portable power station. The nearest rival, the Anker SOLIX C300X, is {P('B0FLJH3ZZY')}; for four times the capacity, the EcoFlow DELTA 3 Classic is {P('B0GMCHYHQR')}.",
 [("Jackery Explorer 240 v2 (256Wh)", "B0CYPKY7NQ", "Best seller", g, "256Wh LiFePO4 battery, 3.5kg; runs a phone, laptop, lights or a small fan."),
  ("Anker SOLIX C300X (288Wh)", "B0FLJH3ZZY", "Closest rival", o, "Slightly more capacity and a carry strap."),
  ("EcoFlow DELTA 3 Classic (1024Wh)", "B0GMCHYHQR", "Much bigger", o, "1,800W output: enough for a kettle or microwave for short spells.")],
 [("Jackery Explorer 240 v2", "B0CYPKY7NQ", "Camping, festivals, power cuts (phones, laptops, lights)"),
  ("Anker SOLIX C300X", "B0FLJH3ZZY", "The same jobs, a little more capacity"),
  ("EcoFlow DELTA 3 Classic", "B0GMCHYHQR", "Running appliances, longer power cuts")],
 [("What's the cheapest Jackery Explorer 240 v2 in the UK today?", f"On Amazon UK it's {P('B0CYPKY7NQ')} (checked {{{{checked}}}}), sold by Jackery UK."),
  ("What will a Jackery Explorer 240 v2 run?", "Its 256Wh battery charges a phone about 12-15 times or a laptop 3-4 times, and runs LED lights, a router or a small fan for hours. Its 300W output won't run a kettle, hair dryer or microwave: for those you need something like the DELTA 3 Classic."),
  ("Jackery 240 v2 or Anker SOLIX C300X?", "They're close. The Anker holds a little more (288Wh vs 256Wh); the Jackery is the better seller and lighter at about 3.5kg. Buy whichever is cheaper today."),
  ("Is a power station worth it for power cuts in the UK?", "For keeping phones, a router and lights going through a few hours without power, yes. To keep a fridge or heating running you need 1,000Wh or more."),
  ("Will the Jackery Explorer 240 v2 be cheaper soon?", WAIT)],
 [("generator and power station guide", "best-generator-power-station-uk"), ("power bank deals", "power-bank-deals-uk"), ("camping gear", "best-camping-gear-uk")], ("tech",))

page("yamaha-p-145-deals-uk", "Yamaha P-145", "B0F44GBD56",
 f"the Yamaha P-145BT digital piano is {P('B0F44GBD56')} on Amazon UK today, sold by Amazon, and it's the best-selling digital piano there. The cheaper Casio CDP-S110 is {P('B091G1HSH2')}; a step up, the Roland FP-40 is {P('B0H99N832L')}.",
 [("Yamaha P-145BT, Black", "B0F44GBD56", "Best seller", g, "88 weighted keys, Bluetooth audio and app support; sold by Amazon."),
  ("Casio CDP-S110", "B091G1HSH2", "Cheaper", o, "88 weighted keys for less; fewer sounds and no Bluetooth."),
  ("Roland FP-40", "B0H99N832L", "Step up", o, "Better key action and speakers; Piano Every Day app."),
  ("Donner 88-key with stand", "B08CV95PBX", "Comes with a stand", o, "Includes a stand; a lesser-known brand.")],
 [("Yamaha P-145BT", "B0F44GBD56", "Beginners and returning players"),
  ("Casio CDP-S110", "B091G1HSH2", "Lowest price for 88 weighted keys"),
  ("Roland FP-40", "B0H99N832L", "Better feel and sound"),
  ("Donner 88-key", "B08CV95PBX", "An all-in-one set with stand")],
 [("What's the cheapest Yamaha P-145 in the UK today?", f"On Amazon UK the P-145BT is {P('B0F44GBD56')} (checked {{{{checked}}}})."),
  ("Is the Yamaha P-145 good for beginners?", "Yes. It has 88 full-size weighted keys, so skills carry over to an acoustic piano, and it is light enough to move. The BT version plays audio over Bluetooth and works with Yamaha's learning apps."),
  ("Yamaha P-145 or Casio CDP-S110?", f"Both have 88 weighted keys. The Yamaha has the better-known key action and Bluetooth; the Casio is cheaper at {P('B091G1HSH2')} and lighter. For a child who may give up, the Casio is a safe start."),
  ("Does the Yamaha P-145 come with a stand?", "No. The piano comes with a sustain pedal and power adaptor; the stand and bench are sold separately."),
  ("Will the Yamaha P-145 be cheaper soon?", WAIT)],
 [("digital piano guide", "best-digital-piano-uk"), ("keyboard deals", "keyboard-deals-uk")], ("home",))

page("samsung-galaxy-a17-deals-uk", "Samsung Galaxy A17 5G", "B0FJ8PB39S",
 f"the Samsung Galaxy A17 5G is {P('B0FJ8PB39S')} on Amazon UK, sold by Amazon, and it's Amazon's best-selling SIM-free phone. For a better screen and camera, the Galaxy A37 5G (128GB) is {P('B0GNMSSPJ8')} and the A57 5G {P('B0GR614ZGG')}.",
 [("Samsung Galaxy A17 5G", "B0FJ8PB39S", "Best seller", g, "Large screen, 50MP camera, 5G; sold by Amazon."),
  ("Samsung Galaxy A37 5G, 128GB", "B0GNMSSPJ8", "Step up", o, "Brighter AMOLED screen and faster chip; sold by Amazon."),
  ("Samsung Galaxy A57 5G, 128GB", "B0GR614ZGG", "Best A-series", o, "Slimmest A-series with the best camera; sold by Amazon.")],
 [("Galaxy A17 5G", "B0FJ8PB39S", "Basics on a budget, a first phone"),
  ("Galaxy A37 5G 128GB", "B0GNMSSPJ8", "Better screen and speed"),
  ("Galaxy A57 5G 128GB", "B0GR614ZGG", "Near-flagship feel for less")],
 [("What's the cheapest Samsung Galaxy A17 in the UK today?", f"On Amazon UK, sold by Amazon, it's {P('B0FJ8PB39S')} (checked {{{{checked}}}}). Cheaper listings from unnamed sellers can be imports without a UK warranty."),
  ("Is the Galaxy A17 5G a good phone?", "For calls, messages, WhatsApp, maps and photos in good light, yes, and Samsung promises years of updates. It's slower than the A37 and A57 for games and has a weaker screen."),
  ("Galaxy A17 or A37?", f"The A37 at {P('B0GNMSSPJ8')} has a sharper AMOLED screen, a quicker chip and better build. If the phone will last you three years or more, the extra is worth it."),
  ("Is the Galaxy A17 unlocked?", "The SIM-free version on Amazon works on any UK network."),
  ("Will the Galaxy A17 be cheaper soon?", WAIT)],
 [("Samsung Galaxy A deals", "samsung-galaxy-a-deals-uk"), ("Samsung deals", "samsung-deals-uk"), ("Galaxy S26 deals", "samsung-galaxy-s26-deals-uk")], ("tech",))

page("amazon-eero-deals-uk", "Amazon eero", "B08ZK15LWW",
 f"the Amazon eero 6+ 3-pack is {P('B08ZK15LWW')} on Amazon UK today and it's Amazon's best-selling router. The faster eero Pro 6E 3-pack is {P('B091G3SLBM')}. For less, TP-Link's Deco X50 3-pack mesh system is {P('B09MFWNYC3')}.",
 [("Amazon eero 6+, 3-pack", "B08ZK15LWW", "Best seller", g, "Wi-Fi 6 mesh for a whole house; simple app set-up."),
  ("Amazon eero Pro 6E, 3-pack", "B091G3SLBM", "Faster", o, "Wi-Fi 6E and 2.5Gbps Ethernet, for gigabit-plus broadband. It was £349.99 until 28 December, so wait if you can."),
  ("TP-Link Deco X50, 3-pack", "B09MFWNYC3", "Cheaper mesh", o, "Wi-Fi 6 mesh from TP-Link; sold by Amazon."),
  ("TP-Link Deco X55, 3-pack", "B0B8F146PQ", "Alternative", o, "Similar to the X50 with extra Ethernet ports.")],
 [("eero 6+ 3-pack", "B08ZK15LWW", "Most homes up to 1Gbps broadband"),
  ("eero Pro 6E 3-pack", "B091G3SLBM", "Full-fibre over 1Gbps, busy homes"),
  ("Deco X50 3-pack", "B09MFWNYC3", "Mesh on a tighter budget"),
  ("Deco X55 3-pack", "B0B8F146PQ", "Wired devices in several rooms")],
 [("What's the cheapest Amazon eero in the UK today?", f"The eero 6+ 3-pack is {P('B08ZK15LWW')} on Amazon UK (checked {{{{checked}}}})."),
  ("Does eero work with BT, Sky or Virgin Media?", "Yes. eero plugs into your provider's router (or replaces it where allowed) and creates one mesh Wi-Fi network around the home. On Virgin Media, put the Hub into modem mode first."),
  ("eero 6+ or eero Pro 6E?", "The eero 6+ is enough for broadband up to about 1Gbps. The Pro 6E adds Wi-Fi 6E and 2.5Gbps Ethernet, which only matters on faster full-fibre plans or with many Wi-Fi 6E devices."),
  ("eero or TP-Link Deco?", f"Both are reliable mesh systems. eero's app is simpler and it works as an Alexa smart-home hub; the Deco X50 3-pack at {P('B09MFWNYC3')} costs less."),
  ("Will the eero be cheaper soon?", "Amazon's own devices usually get their biggest cuts on Prime Day (July) and Black Friday. " + WAIT.split(". ", 1)[1])],
 [("Wi-Fi router deals", "wifi-router-deals-uk"), ("Amazon Echo deals", "amazon-echo-deals-uk"), ("smart plug deals", "smart-plug-deals-uk")], ("tech",))

page("ninja-blast-deals-uk", "Ninja Blast", "B0CNH4G2TV",
 f"the Ninja Blast portable blender is {P('B0CNH4G2TV')} on Amazon UK today, in Black or Denim Blue ({P('B0CJ39H6GG')}), and it's Amazon's best-selling mini blender. The bigger Ninja Blast Max is {P('B0DM6DJC7Y')}. The nutribullet Portable is {P('B0D265KTK9')}.",
 [("Ninja Blast 530ml, Black", "B0CNH4G2TV", "Best seller", g, "Rechargeable, cordless, blends in the cup you drink from."),
  ("Ninja Blast 530ml, Denim Blue", "B0CJ39H6GG", "Other colour", o, "Same blender; buy whichever colour is cheaper."),
  ("Ninja Blast Max 570ml", "B0DM6DJC7Y", "Bigger and stronger", o, "Crushes ice better and has 3 functions."),
  ("nutribullet Portable 475ml", "B0D265KTK9", "Cheaper rival", o, "Smaller cup, lower price.")],
 [("Ninja Blast", "B0CNH4G2TV", "Smoothies and shakes on the go"),
  ("Ninja Blast Max", "B0DM6DJC7Y", "Frozen fruit and ice"),
  ("nutribullet Portable", "B0D265KTK9", "Lowest price"),
  ("nutribullet 600", "B01N27W15O", "A plug-in personal blender for home")],
 [("What's the cheapest Ninja Blast in the UK today?", f"On Amazon UK it's {P('B0CNH4G2TV')} (checked {{{{checked}}}}). Colours are often priced differently."),
  ("Can the Ninja Blast crush ice?", "It handles frozen fruit and a few ice cubes with enough liquid. For lots of ice, the Blast Max or a plug-in blender like the nutribullet 600 does better."),
  ("Ninja Blast or Blast Max?", f"The Max has a bigger 570ml cup, more power and three modes. If you mainly make protein shakes and soft-fruit smoothies, the standard Blast at {P('B0CNH4G2TV')} is enough."),
  ("How do you clean a Ninja Blast?", "Add warm water and a drop of washing-up liquid and run it for a few seconds. The lid and cup are dishwasher safe; the motor base isn't."),
  ("Will the Ninja Blast be cheaper soon?", WAIT)],
 [("blender deals", "blender-deals-uk"), ("Ninja deals", "ninja-deals-uk"), ("protein deals", "protein-deals-uk")], ("home",))

page("fitbit-air-deals-uk", "Fitbit Air", "B0GHSNQKXX",
 f"the Fitbit Air, Google's screenless activity tracker, is {P('B0GHSNQKXX')} on Amazon UK today, sold by Amazon, and it's Amazon's best-selling activity tracker. Rivals without a screen: the Amazfit Helio Strap is {P('B0F8HJCB47')} and WHOOP One with a 12-month membership {P('B0DY2VVZWZ')}. For a cheap band with a screen, the Xiaomi Smart Band 10 is {P('B0DYF82545')}.",
 [("Fitbit Air", "B0GHSNQKXX", "Best seller", g, "Screenless band: steps, heart rate and sleep in the Fitbit app; sold by Amazon."),
  ("Amazfit Helio Strap", "B0F8HJCB47", "No subscription", o, "Screenless strap; all data free in the Zepp app."),
  ("WHOOP One, 12-month membership", "B0DY2VVZWZ", "Recovery tracking", o, "Price includes a year's membership, which WHOOP needs to work."),
  ("Xiaomi Smart Band 10", "B0DYF82545", "Cheapest, with a screen", o, "Shows the time and notifications; 21-day battery.")],
 [("Fitbit Air", "B0GHSNQKXX", "Simple tracking, Android or iPhone"),
  ("Amazfit Helio Strap", "B0F8HJCB47", "Screenless, no monthly fee"),
  ("WHOOP One (12 months)", "B0DY2VVZWZ", "Training and recovery scores"),
  ("Xiaomi Smart Band 10", "B0DYF82545", "Lowest price, with a screen")],
 [("What's the cheapest Fitbit Air in the UK today?", f"On Amazon UK it's {P('B0GHSNQKXX')} (checked {{{{checked}}}})."),
  ("What is the Fitbit Air?", "A thin band without a screen that tracks steps, heart rate and sleep and shows everything in the Fitbit app on your phone. It's for people who want tracking without another screen on their wrist."),
  ("Fitbit Air or WHOOP?", f"Both are screenless. WHOOP needs a paid membership to work (the {P('B0DY2VVZWZ')} listing includes 12 months); the Fitbit Air works out of the box, with extra features in the optional Fitbit Premium."),
  ("Does the Fitbit Air work with iPhone?", "Yes, through the Fitbit app on iPhone and Android."),
  ("Will the Fitbit Air be cheaper soon?", WAIT)],
 [("Fitbit deals", "fitbit-deals-uk"), ("Fitbit vs Garmin", "fitbit-vs-garmin-uk"), ("smartwatch deals", "smartwatch-deals-uk"), ("Fitbit Charge 6 deals", "fitbit-charge-6-deals-uk")], ("tech",))

PARENT = {"roborock-qrevo-deals-uk": ["roborock-deals-uk", "roborock-vs-dreame-uk", "robot-vacuum-deals-uk"],
          "jackery-explorer-240-deals-uk": ["best-generator-power-station-uk", "power-bank-deals-uk"],
          "yamaha-p-145-deals-uk": ["best-digital-piano-uk", "keyboard-deals-uk"],
          "samsung-galaxy-a17-deals-uk": ["samsung-galaxy-a-deals-uk", "samsung-deals-uk"],
          "amazon-eero-deals-uk": ["wifi-router-deals-uk", "amazon-echo-deals-uk"],
          "ninja-blast-deals-uk": ["blender-deals-uk", "ninja-deals-uk"],
          "fitbit-air-deals-uk": ["fitbit-deals-uk", "fitbit-vs-garmin-uk", "smartwatch-deals-uk"]}
NAMES = {"roborock-qrevo-deals-uk": "Roborock Qrevo deals", "jackery-explorer-240-deals-uk": "Jackery Explorer 240 v2 deals",
         "yamaha-p-145-deals-uk": "Yamaha P-145 deals", "samsung-galaxy-a17-deals-uk": "Galaxy A17 deals", "amazon-eero-deals-uk": "Amazon eero deals",
         "ninja-blast-deals-uk": "Ninja Blast deals", "fitbit-air-deals-uk": "Fitbit Air deals"}
n = 0
for s, parents in PARENT.items():
    for h in parents:
        f = f"content/posts/guide-{h}.json"
        if not os.path.exists(f): continue
        p = json.load(open(f))
        if p.get("generated") == "model_pages" or f"/guides/{s}/" in p.get("body", ""): continue
        b = p["body"]; link = f"[{NAMES[s]}](/guides/{s}/)"
        m = list(re.finditer(r"See also: (.*)$", b, re.M))
        if m:
            x = m[-1]; line = x.group(1).rstrip()
            b = b[:x.start(1)] + (line[:-1] if line.endswith(".") else line) + f", {link}." + b[x.end(1):]
        else: b = b.rstrip() + f"\n\nSee also: {link}."
        p["body"] = b; json.dump(p, open(f, "w"), indent=2, ensure_ascii=False); n += 1
print(len(NEW), "pages:", " ".join(NEW), "| parent links:", n)
