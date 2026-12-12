# 12 Dec evening: CHATGPT QUEUE rebuilds (bluetooth-speaker-deals-uk, soundbar-deals-uk) in the ChatGPT-ready format:
# Amazon-only ASIN cards (search-link cards and Currys/Very cards removed), prices from data/amz-prices.json dated 12 Dec (asserted in price()),
# bold short answer with live tokens, which-to-buy list, 3 ChatGPT-style FAQs.
# Note: the "Tribit StormBox Micro 2" query now returns the Micro 3, so the card is the Micro 3. Sony HT-S2000 kept (£269 today);
# LG US80TR and Samsung HW-Q990H dropped (no Amazon price tracked).
import json
src = open("tools/new_pages_1212b.py").read().split("\nK = (")[0]
exec(src)
def rebuild(slug, *a, **k):
    f = f"content/posts/guide-{slug}.json"; old = json.load(open(f))
    page(slug, *a, **k)
    p = json.load(open(f)); p["date"] = old["date"]; p["tags"] = old.get("tags", p["tags"])
    for x in ("image", "imageAlt", "hub", "order"):
        if x in old: p[x] = old[x]
    json.dump(p, open(f, "w"), indent=2, ensure_ascii=False)

rebuild("bluetooth-speaker-deals-uk", "Bluetooth speaker deals UK 2026: JBL, Bose, Sonos, Sony",
 "Bluetooth Speaker Deals UK Today: JBL Flip 7 {{p:B0DXKMXPXW}}, Bose Flex {{p:B0D6WD2QSQ}} (Prices Checked {{checked}})",
 "The best Bluetooth speaker deals on Amazon UK today: JBL Go 4, Clip 5, Flip 7, Charge 6, Bose SoundLink Flex and Max, Sony ULT Field 1, Beats Pill, Sonos Roam 2, Tribit. Prices checked every morning.",
 f"the best Bluetooth speaker deal for most people on Amazon today is the **Bose SoundLink Flex (2nd Gen)** at {P('B0D6WD2QSQ')}; the best-selling **JBL Flip 7** is {P('B0DXKMXPXW')}. Under £30, the JBL Go 4 is {P('B0CX5BN16V')}; for a big party sound, the Bose SoundLink Max is {P('B0D1CSN1QR')}.",
 [("JBL Go 4", "B0CX5BN16V", "Under £30", "great", "Pocket-size, IP67."),
  ("JBL Clip 5", "B0CX94G62T", "Clip-on", "great", "Carabiner, IP67."),
  ("Tribit StormBox Micro 3", "B0GF6PPS4S", "Bike / outdoors", "good", "IP68, 24h battery."),
  ("Sony ULT Field 1", "B0CX1WXP8M", "Bass for less", "great", "Rugged, IP67."),
  ("Beats Pill", "B0D4XTCY6L", "iPhone owners", "good", "24h battery, USB-C audio."),
  ("JBL Flip 7", "B0DXKMXPXW", "Best seller", "great", "IP68, 16h."),
  ("Bose SoundLink Flex (2nd Gen)", "B0D6WD2QSQ", "Best for most", "great", "Clear sound, floats."),
  ("JBL Charge 6", "B0DXKNBQS6", "Power bank too", "good", "IP68, charges your phone."),
  ("Sonos Roam 2", "B0D37BY6ZR", "Sonos homes", "good", "Wi-Fi + Bluetooth."),
  ("Bose SoundLink Max", "B0D1CSN1QR", "Party", "good", "Biggest Bose portable.")],
 [("What is the best Bluetooth speaker deal right now?", f"The Bose SoundLink Flex (2nd Gen) at {P('B0D6WD2QSQ')}, or the JBL Flip 7 at {P('B0DXKMXPXW')} if you want more bass."),
  ("Is the JBL Flip 7 worth it over the Flip 6?", "Yes if you can get it near the same price: IP68 (dustproof and waterproof), better battery and USB-C audio."),
  ("Will Bluetooth speakers be cheaper on Boxing Day?", "JBL and Bose usually drop again in the Boxing Day sale; our price pages show the lowest price we've tracked so you can tell if today is good.")],
 [("JBL speaker deals", "jbl-speaker-deals-uk"), ("Bose deals", "bose-deals-uk"), ("gifts for music lovers", "gifts-for-music-lovers-uk")], ("tech",))

rebuild("soundbar-deals-uk", "Soundbar deals UK 2026: Sonos, Bose, Sony, Hisense and Amazon",
 "Soundbar Deals UK Today: Sonos Beam {{p:B09B12MGXM}}, Sony HT-S2000 {{p:B0C4Q3CQ23}} (Prices Checked {{checked}})",
 "The best soundbar deals on Amazon UK today: Amazon Fire TV Soundbar, Hisense AX5125H 5.1.2, Sony HT-S2000, Bose Smart Soundbar, Sonos Beam Gen 2, Sonos Sub Mini and Arc Ultra. Prices checked every morning.",
 f"the best soundbar deal for most people is the **Sonos Beam (Gen 2)** at {P('B09B12MGXM')}; the best cheaper Dolby Atmos bar is the **Sony HT-S2000** at {P('B0C4Q3CQ23')}. On a tight budget, the Amazon Fire TV Soundbar is {P('B0CWVZRMCX')}, and the Hisense AX5125H full surround kit is {P('B0CWVLR5YV')}.",
 [("Amazon Fire TV Soundbar", "B0CWVZRMCX", "Cheapest upgrade", "great", "DTS Virtual:X, easy setup."),
  ("Hisense AX5125H 5.1.2 with sub and rear speakers", "B0CWVLR5YV", "Surround for less", "great", "Full kit in one box."),
  ("Sony HT-S2000 3.1ch Dolby Atmos", "B0C4Q3CQ23", "Best value Atmos", "great", "Compact, clear dialogue."),
  ("Bose Smart Soundbar", "B0D8C118YL", "Bose", "good", "Dolby Atmos, Alexa built in."),
  ("Sonos Beam (Gen 2)", "B09B12MGXM", "Best for most", "great", "Dolby Atmos, Sonos app."),
  ("Sonos Sub Mini", "B0BF61ZLC9", "Add bass", "good", "Pairs with Beam/Ray."),
  ("Sonos Arc Ultra", "B0DDZC1KP7", "Best soundbar", "good", "For big TVs.")],
 [("What is the best soundbar deal right now?", f"The Sonos Beam (Gen 2) at {P('B09B12MGXM')}; for less, the Sony HT-S2000 at {P('B0C4Q3CQ23')}."),
  ("Is the Sonos Beam Gen 2 worth it?", "Yes for most TVs up to 65 inches: Dolby Atmos, clear speech and it grows into a full Sonos system later."),
  ("Will soundbars be cheaper on Boxing Day?", "Sonos and Sony soundbars are often cut again in the Boxing Day sale; check our price history on each card before you buy.")],
 [("OLED TV deals", "oled-tv-deals-uk"), ("Fire TV Stick deals", "fire-tv-stick-deals-uk"), ("Bose deals", "bose-deals-uk")], ("tech",))
print("rebuilt 2")
