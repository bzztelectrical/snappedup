# 29 Dec 2026 evening run: 7 hand-built "<model> deals UK" pages for models the family generator can't group, each with a
# "How they compare" table against its nearest rivals. Prices: data/amz-prices.json dated 28-29 Dec only (asserted). No browser.
# Left out: Kärcher WV 5 Plus (£46.60, below the WV 2 Plus: looks like a wrong listing), Sonos Era 300 (£718 vs £449 RRP),
# De'Longhi Dedica Arte (£291.75, above its usual price), ROG Xbox Ally (reseller-looking listings).
import json, re, os
D = json.load(open("data/amz-prices.json"))
BY = {}
for v in D.values():
    a = v.get("asin")
    if a and v.get("p") and (a not in BY or v["at"] > BY[a]["at"]): BY[a] = v
def price(a):
    v = BY[a]; assert v["at"][:10] >= "2026-12-28", (a, v["at"]); assert not re.search(r"renewed|refurb|\(Re\b", v["title"], re.I), a
    return v["p"]
TODAY = "2026-12-29"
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


page("garmin-venu-4-deals-uk", "Garmin Venu 4", "B0FRGDGRXY",
 f"the cheapest Garmin Venu 4 on Amazon UK today is the 41mm in Bone at {P('B0FRGDGRXY')}; the 45mm in Black is {P('B0FRG18TLS')}. The older Venu 3 (45mm) is {P('B0CDC6H66Y')} and the big-screen Venu X1 is {P('B0GF446459')}. Colours often differ by £20-£50, so pick by price if you don't mind the finish.",
 [("Garmin Venu 4, 41mm, Bone", "B0FRGDGRXY", "Cheapest Venu 4", g, "Smaller case; the same features as the 45mm."),
  ("Garmin Venu 4, 45mm, Black", "B0FRG18TLS", "Bigger screen", o, "Larger case and screen."),
  ("Garmin Venu 4, 41mm, Black", "B0FRG54M5R", "Other colour", o, "Same watch as the Bone 41mm; buy whichever is cheaper."),
  ("Garmin Venu 3, 45mm", "B0CDC6H66Y", "Save money", o, "Last year's model; still AMOLED with full health tracking."),
  ("Garmin Venu X1, 51mm", "B0GF446459", "Biggest screen", o, "Square 2-inch screen, thinner case, higher price.")],
 [("Garmin Venu 4 41mm (Bone)", "B0FRGDGRXY", "Most people"),
  ("Garmin Venu 4 45mm (Black)", "B0FRG18TLS", "Larger wrists, bigger screen"),
  ("Garmin Venu 3 45mm", "B0CDC6H66Y", "Lowest price for a Venu"),
  ("Garmin Venu X1", "B0GF446459", "Biggest, smartwatch-style screen")],
 [("What's the cheapest Garmin Venu 4 in the UK today?", f"On Amazon UK it's the 41mm in Bone at {P('B0FRGDGRXY')} (checked {{{{checked}}}}). Prices change by colour and size, so check every card above."),
  ("Garmin Venu 4 or Venu 3?", f"The Venu 4 is the newer model. If you mainly want health tracking, sleep and GPS for runs and walks, the Venu 3 at {P('B0CDC6H66Y')} does those well for less. Pay more for the Venu 4 if you want the latest model and longest software support."),
  ("41mm or 45mm Venu 4?", "Same features; the 45mm has a bigger screen and case. Pick the 41mm for smaller wrists, or simply whichever is cheaper today."),
  ("Garmin Venu 4 or Apple Watch?", "The Venu 4 works with iPhone and Android and its battery lasts days rather than a day. The Apple Watch has more apps and works best with an iPhone. See our Garmin vs Apple Watch guide."),
  ("Will the Garmin Venu 4 be cheaper soon?", WAIT)],
 [("Garmin Venu deals", "garmin-venu-deals-uk"), ("Venu 3 vs Venu 4", "garmin-venu-3-vs-venu-4-uk"), ("Garmin deals", "garmin-deals-uk"), ("Garmin vs Apple Watch", "garmin-vs-apple-watch-uk"), ("smartwatch deals", "smartwatch-deals-uk")], ("tech",))

page("sonos-era-100-deals-uk", "Sonos Era 100", "B0BXPFL4Y2",
 f"the Sonos Era 100 is {P('B0BXPFL4Y2')} on Amazon UK today, and the Era 100 SL, the version without a microphone or voice control, is {P('B0GK9HG28D')}. For a speaker you can carry outside, the Roam 2 is {P('B0D37BY6ZR')} and the bigger Move 2 {P('B0CHFG17Q3')}.",
 [("Sonos Era 100", "B0BXPFL4Y2", "Best all-rounder", g, "Wi-Fi and Bluetooth, voice control, stereo sound."),
  ("Sonos Era 100 SL", "B0GK9HG28D", "Cheapest", o, "Same speaker without the microphone; good for a second room."),
  ("Sonos Roam 2", "B0D37BY6ZR", "Portable", o, "Small, battery-powered and waterproof."),
  ("Sonos Move 2", "B0CHFG17Q3", "Big portable", o, "Much louder battery speaker for the garden.")],
 [("Sonos Era 100", "B0BXPFL4Y2", "A main speaker with voice control"),
  ("Sonos Era 100 SL", "B0GK9HG28D", "Extra rooms, no microphone"),
  ("Sonos Roam 2", "B0D37BY6ZR", "Carrying around the house"),
  ("Sonos Move 2", "B0CHFG17Q3", "Garden and parties")],
 [("What's the cheapest Sonos Era 100 in the UK today?", f"On Amazon UK it's {P('B0BXPFL4Y2')} for the Era 100 and {P('B0GK9HG28D')} for the Era 100 SL (checked {{{{checked}}}})."),
  ("Era 100 or Era 100 SL?", "They sound the same. The SL has no microphone, so no voice assistant and no automatic room tuning from the speaker itself. If you'll control it from the app or another speaker, the SL saves money."),
  ("Can I pair two Era 100s as stereo?", "Yes, two Era 100s (or two SLs) can be paired as a stereo pair in the Sonos app, and either can be added as rear speakers to a Sonos soundbar."),
  ("Sonos Era 100 or Roam 2?", "The Era 100 is a plug-in room speaker with fuller sound. The Roam 2 runs on a battery and goes outside. Both join the same Sonos system."),
  ("Will the Sonos Era 100 be cheaper soon?", WAIT)],
 [("Sonos deals", "sonos-deals-uk"), ("Sonos Beam deals", "sonos-beam-deals-uk"), ("smart speaker deals", "smart-speaker-deals-uk"), ("Bluetooth speaker deals", "bluetooth-speaker-deals-uk")], ("tech",))

page("sonos-beam-deals-uk", "Sonos Beam Gen 2", "B09B12MGXM",
 f"the Sonos Beam (Gen 2) is {P('B09B12MGXM')} on Amazon UK today; the lowest we've tracked is £339, so it's worth waiting for a cut if you're not in a hurry. The bigger Arc Ultra is {P('B0DDZC1KP7')} and the Sub Mini, to add bass, {P('B0BF61ZLC9')}.",
 [("Sonos Beam (Gen 2) soundbar, Dolby Atmos", "B09B12MGXM", "Best for most TVs", g, "Compact soundbar with Dolby Atmos; fits under most TVs."),
  ("Sonos Arc Ultra soundbar", "B0DDZC1KP7", "Bigger rooms", o, "Much wider and more powerful; for large TVs and rooms."),
  ("Sonos Sub Mini", "B0BF61ZLC9", "Add bass", o, "Wireless subwoofer that pairs with the Beam."),
  ("Sonos Era 100 (as rear speakers)", "B0BXPFL4Y2", "Add surround", o, "Two Era 100s work as rear speakers with the Beam.")],
 [("Sonos Beam Gen 2", "B09B12MGXM", "Most living rooms"),
  ("Sonos Arc Ultra", "B0DDZC1KP7", "Large TVs and rooms"),
  ("Sonos Sub Mini", "B0BF61ZLC9", "Deeper bass for the Beam"),
  ("Sonos Era 100", "B0BXPFL4Y2", "Rear speakers")],
 [("What's the cheapest Sonos Beam in the UK today?", f"On Amazon UK it's {P('B09B12MGXM')} (checked {{{{checked}}}}). The table shows the lowest and highest prices we've seen."),
  ("Sonos Beam or Arc Ultra?", "The Beam suits most TVs and rooms and costs much less. The Arc Ultra is for big TVs and big rooms where you want cinema-style sound without a separate subwoofer."),
  ("Does the Sonos Beam need a subwoofer?", "No. It's full-sounding on its own; the Sub Mini adds deeper bass for films if you want it later."),
  ("Is the Sonos Beam Gen 2 still worth buying?", "Yes, if the price is right: it has Dolby Atmos, HDMI eARC and works with the rest of the Sonos range. Below about £350 it's a strong deal."),
  ("Will the Sonos Beam be cheaper soon?", WAIT)],
 [("Sonos deals", "sonos-deals-uk"), ("Sonos Era 100 deals", "sonos-era-100-deals-uk"), ("soundbar deals", "soundbar-deals-uk"), ("Fire TV Soundbar deals", "fire-tv-soundbar-deals-uk")], ("tech",))

page("bissell-little-green-deals-uk", "Bissell Little Green", "B0GKGQNPW5",
 f"the cheapest Bissell spot cleaner on Amazon UK today is the Little Green Mini at {P('B0GKGQNPW5')}; the full-size Little Green is {P('B0D6RSDL6X')}. For bigger jobs the SpotClean ProHeat is {P('B0GYZGS9YJ')} and the SpotClean Pro {P('B01MSJEK7P')}. The Vax SpotWash Mini, its closest rival, is {P('B0H1DCSTJ5')}.",
 [("Bissell Little Green Mini (41493)", "B0GKGQNPW5", "Cheapest", g, "Small and light for spills on sofas, stairs and car seats."),
  ("Bissell Little Green (4098E)", "B0D6RSDL6X", "Most popular", o, "Bigger tanks than the Mini; the one most people buy."),
  ("Bissell SpotClean ProHeat SmartMix (3924E)", "B0GYZGS9YJ", "Heated", o, "Keeps the water warm for tougher stains."),
  ("Bissell SpotClean Pro (1558E)", "B01MSJEK7P", "Most powerful", o, "Big 2.8L tank for rugs and lots of stairs."),
  ("Vax SpotWash Mini", "B0H1DCSTJ5", "Main rival", o, "Vax's small handheld spot cleaner.")],
 [("Bissell Little Green Mini", "B0GKGQNPW5", "Small spills and car seats"),
  ("Bissell Little Green", "B0D6RSDL6X", "Sofas, stairs, pets"),
  ("Bissell SpotClean ProHeat", "B0GYZGS9YJ", "Older, set-in stains"),
  ("Bissell SpotClean Pro", "B01MSJEK7P", "Rugs and big jobs"),
  ("Vax SpotWash Mini", "B0H1DCSTJ5", "Cheaper alternative")],
 [("What's the cheapest Bissell Little Green in the UK today?", f"On Amazon UK the Little Green Mini is {P('B0GKGQNPW5')} and the full-size Little Green {P('B0D6RSDL6X')} (checked {{{{checked}}}})."),
  ("Little Green or Little Green Mini?", "The Mini is lighter and easier to store; the full-size one holds more water, so you refill less often. For a dog or children, the full-size is usually the better buy."),
  ("Bissell Little Green or SpotClean Pro?", "The Little Green is for spots and spills. The SpotClean Pro has a much bigger tank and stronger suction for whole rugs, stairs and car interiors."),
  ("Bissell or Vax spot cleaner?", f"Both work the same way: spray, scrub and suck up the dirty water. Bissell's range is bigger; the Vax SpotWash Mini at {P('B0H1DCSTJ5')} is the closest match to the Little Green Mini."),
  ("Will the Bissell Little Green be cheaper soon?", WAIT)],
 [("Bissell deals", "bissell-deals-uk"), ("best carpet cleaner", "best-carpet-cleaner-uk"), ("Vax deals", "vax-deals-uk"), ("vacuum cleaner deals", "vacuum-cleaner-deals-uk")], ("home",))

page("dreame-wet-dry-vacuum-deals-uk", "Dreame wet and dry vacuum", "B0F59W3K75",
 f"the cheapest Dreame wet and dry vacuum on Amazon UK today is the H12 Pro FlexReach at {P('B0F59W3K75')}; the H14 is {P('B0D3RM9PGF')} and the H15 Pro {P('B0FF9S35TP')}. The main rival, the Tineco Floor One S7 Master, is {P('B0G2KT2579')}. These vacuum and mop hard floors in one pass; they're not for carpets.",
 [("Dreame H12 Pro FlexReach", "B0F59W3K75", "Best value", g, "Lies flat to reach under furniture."),
  ("Dreame H14", "B0D3RM9PGF", "Hot-water clean", o, "Washes its brush at 60°C and dries it with hot air."),
  ("Dreame H15 Pro", "B0FF9S35TP", "Top of the range", o, "Dreame's newest model in this range."),
  ("Tineco Floor One S7 Master", "B0G2KT2579", "Main rival", o, "Tineco's popular wet and dry floor cleaner."),
  ("Tineco Floor One S5", "B09WYMYKRZ", "Rival", o, "Older Tineco model, often discounted.")],
 [("Dreame H12 Pro FlexReach", "B0F59W3K75", "Most homes, under furniture"),
  ("Dreame H14", "B0D3RM9PGF", "Self-cleaning with hot water"),
  ("Dreame H15 Pro", "B0FF9S35TP", "Newest features"),
  ("Tineco Floor One S7 Master", "B0G2KT2579", "Rival from Tineco"),
  ("Tineco Floor One S5", "B09WYMYKRZ", "Rival, older model")],
 [("What's the cheapest Dreame wet and dry vacuum in the UK today?", f"On Amazon UK it's the H12 Pro FlexReach at {P('B0F59W3K75')} (checked {{{{checked}}}})."),
  ("Is a wet and dry vacuum worth it?", "If most of your floors are hard (tiles, vinyl, wood) it replaces both the vacuum and the mop, and it picks up wet spills. If you have mostly carpet, buy a normal cordless vacuum instead."),
  ("Dreame or Tineco?", "Both make good wet and dry cleaners and the prices overlap. Compare the self-cleaning features and the price today in the table above, and buy the cheaper of two similar models."),
  ("Can I use a Dreame wet and dry vacuum on rugs?", "Not for washing them. Lift the head over rugs or use a normal vacuum; for rugs and upholstery a spot cleaner such as a Bissell Little Green is the right tool."),
  ("Will Dreame wet and dry vacuums be cheaper soon?", WAIT)],
 [("Dreame deals", "dreame-deals-uk"), ("Tineco deals", "tineco-deals-uk"), ("Dyson wet floor cleaner deals", "dyson-wet-floor-cleaner-deals-uk"), ("vacuum cleaner deals", "vacuum-cleaner-deals-uk")], ("home",))

page("braun-series-9-deals-uk", "Braun Series 9 Pro+", "B08F7SSPWF",
 f"the cheapest Braun Series 9 Pro+ on Amazon UK today is {P('B08F7SSPWF')}; the version with the cleaning centre (9665cc) is {P('B08F7R3ZRP')}. If you want Braun quality for less, the Series 7 is {P('B0F6YGBS42')}. The Philips Series 9000, its main rival, is {P('B0CN159884')}. Prices change between colours and bundles, so check each card.",
 [("Braun Series 9 PRO+ electric shaver", "B08F7SSPWF", "Cheapest Series 9", g, "Braun's best foil shaver, wet and dry."),
  ("Braun Series 9 PRO+ 9615s", "B08F7QSD3L", "Also Series 9", o, "Same shaver, different bundle."),
  ("Braun Series 9 PRO+ 9665cc with cleaning centre", "B08F7R3ZRP", "With cleaning station", o, "Cleans, dries and charges the shaver."),
  ("Braun Series 7 electric shaver", "B0F6YGBS42", "Save money", o, "Flexible head, a close shave for less."),
  ("Philips Series 9000 shaver", "B0CN159884", "Main rival", o, "Rotary rather than foil; some faces suit it better.")],
 [("Braun Series 9 PRO+", "B08F7SSPWF", "Closest foil shave"),
  ("Braun Series 9 PRO+ 9665cc", "B08F7R3ZRP", "Cleaning station included"),
  ("Braun Series 7", "B0F6YGBS42", "Value"),
  ("Philips Series 9000", "B0CN159884", "Rotary alternative")],
 [("What's the cheapest Braun Series 9 in the UK today?", f"On Amazon UK it's {P('B08F7SSPWF')} (checked {{{{checked}}}}). Listed 'was' prices on shavers are often far above what they really sell for, so compare with the range we've tracked in the table."),
  ("Is the cleaning station worth it?", "It's handy if you shave daily and don't want to rinse by hand, but the cartridges are an ongoing cost. Without it, rinsing under the tap is fine: the Series 9 is fully washable."),
  ("Braun Series 9 or Series 7?", "The Series 9 has more cutting elements and gives a closer shave in fewer strokes, especially on thick stubble. The Series 7 is a very good shaver for less."),
  ("Braun or Philips shaver?", "Braun foil shavers suit straight strokes and a very close finish; Philips rotary shavers suit circular strokes and longer stubble. If you've used one type before, stick with it."),
  ("Will the Braun Series 9 be cheaper soon?", WAIT)],
 [("Braun deals", "braun-deals-uk"), ("Braun shaver deals", "braun-shaver-deals-uk"), ("electric shaver deals", "electric-shaver-deals-uk"), ("Philips OneBlade deals", "philips-oneblade-deals-uk")], ("beauty",))

page("delonghi-dedica-deals-uk", "De'Longhi Dedica", "B06X3Z9MF3",
 f"the De'Longhi Dedica Style is {P('B06X3Z9MF3')} on Amazon UK today and the Dedica Duo {P('B0FBRQ9X5V')}. If you want the cheapest real espresso machine, the De'Longhi Stilosa is {P('B09RR1151V')}; if you want a step up, the Sage Bambino is {P('B09ZVJTNXS')}.",
 [("De'Longhi Dedica Style (EC685)", "B06X3Z9MF3", "Best value", g, "Slim 15cm-wide pump espresso machine with a steam wand."),
  ("De'Longhi Dedica Duo (EC890)", "B0FBRQ9X5V", "Newer", o, "Adds a cold brew option."),
  ("De'Longhi Stilosa", "B09RR1151V", "Cheapest", o, "Simple pump espresso machine with a steam wand."),
  ("Sage Bambino", "B09ZVJTNXS", "Step up", o, "Heats in seconds and steams milk better.")],
 [("De'Longhi Dedica Style", "B06X3Z9MF3", "Small kitchens, first espresso machine"),
  ("De'Longhi Dedica Duo", "B0FBRQ9X5V", "Hot and cold coffee"),
  ("De'Longhi Stilosa", "B09RR1151V", "Lowest price"),
  ("Sage Bambino", "B09ZVJTNXS", "Better milk, faster heat-up")],
 [("What's the cheapest De'Longhi Dedica in the UK today?", f"On Amazon UK the Dedica Style is {P('B06X3Z9MF3')} (checked {{{{checked}}}})."),
  ("De'Longhi Dedica or Stilosa?", "Both are manual pump espresso machines. The Dedica is slimmer and better built and heats faster; the Stilosa is cheaper and wider. For a small kitchen, the Dedica."),
  ("De'Longhi Dedica or Sage Bambino?", "The Bambino heats up in seconds and makes silkier milk for lattes, but costs much more. The Dedica is the better buy if you mostly drink espresso or Americano."),
  ("Do I need a grinder for the Dedica?", "No: it works with ready-ground coffee. A grinder and fresh beans make a noticeable difference to taste if you get into it."),
  ("Will the De'Longhi Dedica be cheaper soon?", WAIT)],
 [("De'Longhi coffee machine deals", "delonghi-coffee-machine-deals-uk"), ("De'Longhi Magnifica deals", "delonghi-magnifica-deals-uk"), ("Sage Bambino vs De'Longhi Dedica", "sage-bambino-vs-delonghi-dedica-uk"), ("Sage coffee machine deals", "sage-coffee-machine-deals-uk"), ("coffee machine deals", "coffee-machine-deals-uk")], ("home",))

PARENT = {"garmin-venu-4-deals-uk": ["garmin-venu-deals-uk", "garmin-venu-3-vs-venu-4-uk", "garmin-deals-uk"],
          "sonos-era-100-deals-uk": ["sonos-deals-uk"], "sonos-beam-deals-uk": ["sonos-deals-uk", "soundbar-deals-uk"],
          "bissell-little-green-deals-uk": ["bissell-deals-uk", "best-carpet-cleaner-uk"],
          "dreame-wet-dry-vacuum-deals-uk": ["dreame-deals-uk", "tineco-deals-uk"],
          "braun-series-9-deals-uk": ["braun-deals-uk", "electric-shaver-deals-uk"],
          "delonghi-dedica-deals-uk": ["delonghi-coffee-machine-deals-uk", "sage-bambino-vs-delonghi-dedica-uk"]}
NAMES = {"garmin-venu-4-deals-uk": "Garmin Venu 4 deals", "sonos-era-100-deals-uk": "Sonos Era 100 deals", "sonos-beam-deals-uk": "Sonos Beam deals",
         "bissell-little-green-deals-uk": "Bissell Little Green deals", "dreame-wet-dry-vacuum-deals-uk": "Dreame wet and dry vacuum deals",
         "braun-series-9-deals-uk": "Braun Series 9 deals", "delonghi-dedica-deals-uk": "De'Longhi Dedica deals"}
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
