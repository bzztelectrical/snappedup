# 14 Dec 2026 evening: CHATGPT QUEUE rebuilds (gaming-monitor-deals-uk, bean-to-cup-coffee-machine-deals-uk) in the ChatGPT-ready format:
# Amazon-only ASIN cards (all /s?k= search-link cards replaced), prices from data/amz-prices.json dated 13–14 Dec (asserted in price()),
# bold short answer with live tokens, which-to-buy list, 3 ChatGPT-style FAQs. Black Friday copy removed.
# Monitors: AOC Agon Pro AG276QZD2AM dropped (last priced 10 Dec). Coffee: Ninja AutoBarista and De'Longhi Eletta Ultra dropped (not priced 13–14 Dec).
import json
src = open("tools/new_pages_1214b.py").read().split("\nTECH = (")[0]
exec(src)
def rebuild(slug, *a, **k):
    f = f"content/posts/guide-{slug}.json"; old = json.load(open(f))
    page(slug, *a, **k)
    p = json.load(open(f)); p["date"] = old["date"]; p["tags"] = [t for t in old.get("tags", p["tags"]) if t != "black-friday"]
    for x in ("image", "imageAlt", "hub", "order"):
        if x in old: p[x] = old[x]
    json.dump(p, open(f, "w"), indent=2, ensure_ascii=False)

rebuild("gaming-monitor-deals-uk", "Gaming monitor deals UK 2026: best 1080p, 1440p and ultrawide",
 "Gaming Monitor Deals UK Today: 240Hz From {{p:B0GGRHTZQ5}}, 32\" 1440p {{p:B0DCCCR2NG}} (Prices Checked {{checked}})",
 "The best gaming monitor deals on Amazon UK today: Dell 27-inch 240Hz, Samsung G35H and Odyssey G55H, LG UltraGear 32GS60QC, MSI and Philips 34-inch ultrawides and the LG UltraGear 45-inch OLED. Prices checked every morning.",
 f"the best cheap gaming monitor is the **Dell SE2726HG (27-inch, 240Hz)** at {P('B0GGRHTZQ5')}. For 1440p, the **LG UltraGear 32GS60QC (32-inch, 180Hz)** is {P('B0DCCCR2NG')}; for ultrawide, the MSI MPG 346CQRF is {P('B096Z8B117')}.",
 [("Dell SE2726HG 27-inch 1080p 240Hz", "B0GGRHTZQ5", "Best under £100", "great", "Fast IPS, 240Hz."),
  ("Samsung G35H 27-inch 1080p 144Hz curved", "B0HG2NHDJH", "Curved budget", "good", "1ms, FreeSync."),
  ("LG UltraGear 32GS60QC 32-inch 1440p 180Hz", "B0DCCCR2NG", "Best 1440p value", "great", "Curved VA."),
  ("Samsung Odyssey G55H 32-inch 1440p 180Hz", "B0HG2R7DX3", "Samsung 1440p", "good", "Curved, 1ms."),
  ("MSI MPG 346CQRF X24 34-inch ultrawide 240Hz", "B096Z8B117", "Best ultrawide", "great", "3440x1440, 1500R."),
  ("Philips Evnia 34M2C5691QA 34-inch ultrawide", "B0GYZLYK3R", "Ultrawide alternative", "good", "200Hz, curved VA."),
  ("LG UltraGear OLED 45GX900A 45-inch", "B0FJNGZ1JG", "Best splurge", "good", "Curved OLED ultrawide.")],
 [("What is the best gaming monitor deal right now?", f"Under £100 the Dell SE2726HG (240Hz) at {P('B0GGRHTZQ5')}; for 1440p the LG UltraGear 32GS60QC at {P('B0DCCCR2NG')}."),
  ("Is 1440p worth it over 1080p?", "At 27 inches and above, yes: sharper text and games, and a PS5 or mid-range PC can drive it at 120Hz+."),
  ("What monitor is best for PS5?", "A 1440p or 4K monitor with HDMI 2.0+ and 120Hz; the PS5 outputs 1440p at up to 120Hz. A 1080p 240Hz monitor runs at 120Hz on PS5.")],
 [("laptop deals", "laptop-deals-uk"), ("gaming headset deals", "gaming-headset-deals-uk"), ("gifts for gamers", "gifts-for-gamers-uk"), ("PS5 accessories", "ps5-accessories-uk")], ("tech",))

rebuild("bean-to-cup-coffee-machine-deals-uk", "Bean to cup coffee machine deals UK 2026: De'Longhi, Sage, Ninja",
 "Bean to Cup Coffee Machine Deals UK Today: De'Longhi From {{p:B00400OMU0}} (Prices Checked {{checked}})",
 "The best bean to cup and built-in-grinder coffee machine deals on Amazon UK today: De'Longhi Magnifica S, Start, Evo Next, Rivelia and Eletta Explore, Sage Barista Express and Pro, Ninja Luxe Café Mini. Prices checked every morning.",
 f"the cheapest proper bean to cup is the **De'Longhi Magnifica S** at {P('B00400OMU0')}; with an automatic milk system, the **Magnifica Evo Next** is {P('B0FBRSF4JC')}. If you want to make espresso by hand with a built-in grinder, the De'Longhi La Specialista Arte is {P('B09J8L46FP')} and the Sage Barista Express {P('B077YZXR1W')}.",
 [("De'Longhi Magnifica S (bean to cup)", "B00400OMU0", "Cheapest bean to cup", "great", "Manual steam wand."),
  ("De'Longhi Magnifica Start (bean to cup)", "B0GPDP94CJ", "Easy one-touch", "good", "4 drinks."),
  ("De'Longhi La Specialista Arte (built-in grinder)", "B09J8L46FP", "Best manual espresso value", "great", "Grinder, tamper, steam wand."),
  ("Ninja Luxe Café Mini", "B0H3VVMC1G", "Espresso and filter", "good", "Built-in grinder, assisted tamping."),
  ("De'Longhi Magnifica Evo Next (bean to cup)", "B0FBRSF4JC", "Best for lattes", "great", "13 one-touch drinks with milk."),
  ("De'Longhi Magnifica Duo (bean to cup)", "B0H2ND8B13", "More drinks", "good", "20 drinks."),
  ("De'Longhi Rivelia (bean to cup)", "B0CDCL53KW", "Two bean hoppers", "good", "Swap beans in seconds."),
  ("Sage Barista Express (built-in grinder)", "B077YZXR1W", "The classic", "good", "Hands-on espresso."),
  ("Sage Barista Pro (built-in grinder)", "B07Q84SRQ8", "Faster heat-up", "good", "3-second ThermoJet."),
  ("De'Longhi Eletta Explore (bean to cup)", "B0BTZ9BPPL", "Hot and cold drinks", "good", "50+ drinks, cold brew."),
  ("Sage Barista Touch Impress with Cold Brew", "B0DZ2YSZ7M", "Best splurge", "good", "Touchscreen, auto milk.")],
 [("What is the best bean to cup coffee machine deal right now?", f"The De'Longhi Magnifica S at {P('B00400OMU0')} for black coffee and manual milk; the Magnifica Evo Next at {P('B0FBRSF4JC')} if you want lattes at one touch."),
  ("Bean to cup or espresso machine with a grinder?", "Bean to cup does everything at a button press; a Sage Barista or La Specialista makes better coffee but you tamp and steam yourself."),
  ("Will coffee machines be cheaper in the January sales?", "De'Longhi and Sage machines are often cut in the Boxing Day and January sales; our price pages show today's price against the lowest we've tracked.")],
 [("Sage Bambino vs De'Longhi Dedica", "sage-bambino-vs-delonghi-dedica-uk"), ("Nespresso Vertuo Pop vs Next", "nespresso-vertuo-pop-vs-next-uk"), ("gifts for coffee lovers", "gifts-for-coffee-lovers-uk")], ("home",))
print("rebuilt 2")
