"""1 Jan 2027 20:13 evening run: price-history wording still in page sources
(some reached the live site through meta descriptions and FAQs the build filter misses)."""
import json, re
def edit(slug, field, old, new, deal=None):
    f = f"content/posts/guide-{slug}.json"
    g = json.load(open(f))
    if deal is not None:
        d = next(x for x in g["deals"] if x["name"] == deal)
        assert old in d[field], (slug, deal, old); d[field] = d[field].replace(old, new)
    else:
        assert g[field].count(old) == 1, (slug, field, old); g[field] = g[field].replace(old, new)
    g["updated"] = "2027-01-01"
    json.dump(g, open(f, "w"), ensure_ascii=False, indent=2); open(f, "a").write("\n")

def jan_faq(thing):
    return (f"Amazon doesn't announce its cuts in advance, so nobody can promise the {thing} will drop. "
            "Each card shows today's Amazon price and, where Amazon lists one, its own \"was\" price, so you can see whether it's on sale now.")

# AirPods (winner): opening claimed a December price and a rise on 30 December. The live build
# dropped the whole sentence, so the Pro 3 line was missing; restore it without history.
edit("airpods-black-friday-deals-2026", "intro",
     "against Apple's £219{{below:B0FQF32239:180|, back near their December price of £179.|; they were £179 for most of December and went up on 30 December, so if you can wait, wait for that price to return.}}**",
     "against Apple's £219.**")
# AirPods 4: "moved between £95 and £169" was live in the meta description and on related cards.
edit("airpods-4-deals-uk", "intro", " Amazon's AirPods 4 price has moved between £95 and £169 in the last two days, so check it before you pay.", "")
edit("airpods-4-deals-uk", "description",
     "today's Amazon prices for every model, the lowest price we've tracked, and whether to buy now or wait. Checked every morning.",
     "today's Amazon prices for every model against the AirPods 5, and which to buy. Checked every morning.")
edit("ipad-air-deals-uk", "description",
     "today's Amazon prices for every model, the lowest price we've tracked, and whether to buy now or wait. Checked every morning.",
     "today's Amazon prices for the 11-inch and 13-inch, 128GB and 256GB, and which to buy. Checked every morning.")
edit("ipad-air-deals-uk", "body", " Our price page shows the lowest price we've tracked.", " Each card shows Amazon's own \"was\" price when it lists one.")
# The old Black Friday price-study FAQ on the last three pages that had it.
for slug, thing in [("airpods-4-deals-uk", "AirPods 4"), ("lego-black-friday-deals-2026", "LEGO"), ("samsung-galaxy-tab-deals-uk", "Galaxy Tab")]:
    g = json.load(open(f"content/posts/guide-{slug}.json"))
    b = g["body"]; i = b.find("Probably not by much. When we compared 33"); k = b.find("\n\n", i)
    edit(slug, "body", b[i:k], jan_faq(thing))
# Card notes and FAQs with price ranges over time.
edit("apple-watch-series-12-deals-uk", "note", "Moved between £409.99 and £419 this week. ", "The larger 46mm case. ", deal="Apple Watch Series 12 GPS 46mm")
edit("shark-vs-dyson-cordless", "note", "Our favourite light Dyson, but far above its November price.", "Our favourite light Dyson; compare it with the Shark on price today.", deal="Dyson V12 Detect Slim Absolute")
edit("playstation-portal-deals-uk", "body",
     "It could be. Amazon's price for the white one has moved between £182.57 and £219 this December, so a dip is normal. Our price page shows each daily check.",
     jan_faq("PlayStation Portal"))
edit("hair-dryer-deals-uk", "body",
     "## What we've tracked\n\nThe Dyson Supersonic has been £199 every day we've checked it in December, so there's no rush. The Shark SpeedStyle Pro has moved between £111.59 and £128.",
     "## Is it on sale?\n\nEach card shows today's Amazon price and Amazon's own \"was\" price where it lists one. Amazon doesn't announce cuts in advance.")
edit("kindle-vs-kindle-paperwhite", "intro",
     "None of the Kindles are discounted right now: Amazon's December devices sale cut Fire TV and Ring, not Kindles, and the Black Friday prices (£139.99 for the Signature in November) have gone.",
     "Each card shows today's Amazon price, with Amazon's own \"was\" price when a Kindle is on sale.")
edit("heated-throw-deals-uk", "body",
     "Some will drop in the January sales, but the brand-name throws above have held steady all week and are close to their November prices. If it's cold now, or it's a Christmas present, there's little reason to wait.",
     "Amazon doesn't announce its cuts in advance. If it's cold now, there's little reason to wait; each card shows Amazon's own \"was\" price when a throw is on sale.")
# Openings under test: remove only the history the build already hides, so the live text is unchanged.
edit("robot-vacuum-deals-uk", "intro", " (it was £549 earlier in December)", "")
edit("robot-vacuum-deals-uk", "intro", " (it was £429.99)", "")
edit("robot-vacuum-deals-uk", "intro", " (it was £414.99)", "")
edit("air-fryer-deals-uk", "intro", " The AF300UK was £119.99 on Black Friday, so it can go lower, but it was £190 to £200 for most of December.", "")
print("ok")

# ---- Part 2: fuller ranges, comparison tables and buyer questions on 6 pages (openings untouched) ----
def load(slug): return json.load(open(f"content/posts/guide-{slug}.json"))
def save(slug, g):
    g["updated"] = "2027-01-01"; g.pop("generated", None)
    f = f"content/posts/guide-{slug}.json"; json.dump(g, open(f, "w"), ensure_ascii=False, indent=2); open(f, "a").write("\n")
def card(name, asin, price, verdict, note, level="good"):
    return {"name": name, "retailer": "Amazon", "price": price, "url": f"https://www.amazon.co.uk/dp/{asin}",
            "verdict": verdict, "verdictLevel": level, "note": note + " Amazon price refreshed every morning."}
def relabel(g, name, verdict):
    next(d for d in g["deals"] if d["name"] == name)["verdict"] = verdict
def sub(g, old, new, field="body"):
    assert g[field].count(old) == 1, (g["slug"], old); g[field] = g[field].replace(old, new)

# Coffee machines: 6 cards, all but one over £129. Add pods, a cheap manual, cheaper bean to cup, LatteGo, Ninja.
g = load("coffee-machine-deals-uk")
g["deals"] += [
    card("Nescafé Dolce Gusto Piccolo XS", "B0DK7NVBM8", 29, "Cheapest here", "Dolce Gusto pods, hot and cold drinks, 0.8L tank and 15-bar pump, per the maker's listing.", "great"),
    card("De'Longhi Stilosa", "B09RQZW5F2", 89.1, "Cheapest espresso machine here", "Manual espresso with a steam wand, 15 bar, 1L tank; also takes ESE paper pods."),
    card("De'Longhi Magnifica ECAM222.20.B", "B0BWSDQ9WT", 299.99, "Cheapest bean to cup here", "Grinds beans for each cup; four one-touch drinks and a manual milk frother.", "great"),
    card("Philips 3300 LatteGo (EP3347)", "B0CDCLC3KJ", 349.99, "Easiest milky coffee", "Bean to cup with the LatteGo milk jug, which froths automatically and has no tubes; six hot and iced drinks."),
    card("Ninja Luxe Premier (ES601UK)", "B0DFCRHTNM", 479, "Espresso, filter and cold brew", "Built-in grinder, scales and a froth wand that steams and whisks by itself, per Ninja's listing."),
]
relabel(g, "Tassimo My Way 2", "Cheap pod machine")
relabel(g, "De'Longhi Magnifica S", "Simple bean to cup")
sub(g, "- **Best bean to cup for most people:** De'Longhi Magnifica S ({{p:B00400OMU0}}).\n- **Cheapest here:** Tassimo My Way 2 ({{p:B0812552CW}}).",
    "- **Cheapest here:** Dolce Gusto Piccolo XS ({{p:B0DK7NVBM8}}).\n- **Cheapest bean to cup:** De'Longhi Magnifica ECAM222.20.B ({{p:B0BWSDQ9WT}}).\n- **Simple bean to cup:** De'Longhi Magnifica S ({{p:B00400OMU0}}).\n- **Easiest lattes from beans:** Philips 3300 LatteGo ({{p:B0CDCLC3KJ}}).\n- **Cheap pod machine:** Tassimo My Way 2 ({{p:B0812552CW}}).\n- **Cheapest espresso machine:** De'Longhi Stilosa ({{p:B09RQZW5F2}}).")
sub(g, "### Which type of coffee machine should I buy?",
    "## Coffee machines compared\n\n| Machine | Type | Milk | Amazon today |\n|---|---|---|---|\n"
    "| Dolce Gusto Piccolo XS | Pods | Milk pods | {{p:B0DK7NVBM8}} |\n| Tassimo My Way 2 | Pods | Milk pods | {{p:B0812552CW}} |\n"
    "| De'Longhi Stilosa | Manual espresso | Steam wand | {{p:B09RQZW5F2}} |\n| De'Longhi Dedica Style | Manual espresso | Steam wand | {{p:B06X3Z9MF3}} |\n"
    "| De'Longhi Magnifica ECAM222 | Bean to cup | Manual frother | {{p:B0BWSDQ9WT}} |\n| Sage Bambino Plus | Manual espresso | Automatic steam wand | {{p:B07Q2LS4XK}} |\n"
    "| Philips 3300 LatteGo | Bean to cup | Automatic jug | {{p:B0CDCLC3KJ}} |\n| De'Longhi Magnifica Start | Bean to cup | Automatic frother | {{p:B0GPDP94CJ}} |\n"
    "| De'Longhi Magnifica S | Bean to cup | Manual frother | {{p:B00400OMU0}} |\n| Sage Barista Express | Manual espresso with grinder | Steam wand | {{p:B077YZXR1W}} |\n"
    "| Ninja Luxe Premier | Espresso with grinder | Automatic wand | {{p:B0DFCRHTNM}} |\n\n"
    "Milk and drink details are from each maker's Amazon listing.\n\n### Which type of coffee machine should I buy?")
sub(g, "### When are coffee machines cheapest?",
    "### Pods or beans: which costs less per cup?\n\nBeans, by a long way. Today a 1kg bag of Lavazza Crema e Aroma beans is {{p:B000FWHWGS}}, enough for about 70 cups at 14g each. Tassimo Kenco Americano Grande pods are {{p:B016DEGFWI}} for 80 drinks. Pods win on speed, tidiness and a cheap machine; beans win if you drink two or more cups a day.\n\n"
    "### Which machine makes a latte with no practice?\n\nOne with an automatic milk system: the Philips 3300 LatteGo ({{p:B0CDCLC3KJ}}) or the De'Longhi Magnifica Start ({{p:B0GPDP94CJ}}). A steam wand, as on the Dedica or Stilosa, makes better foam once you've learned it, but takes a few goes.\n\n"
    "### Do I need a separate grinder?\n\nNot for bean to cup machines or the Sage Barista Express and Ninja Luxe, which grind for you. For the Dedica, Stilosa or Bambino Plus, buy ready-ground espresso coffee or add a grinder.\n\n"
    "### When are coffee machines cheapest?")
save("coffee-machine-deals-uk", g)

# Blenders: 6 cards and no comparison. Add jug, soup and personal models, keep the opening.
g = load("blender-deals-uk")
g["deals"] += [
    card("Philips 3000 Series jug blender", "B09DLCDML9", 22.99, "Cheapest here", "450W with a 1.9L jar (1L usable, says Philips), one speed plus pulse.", "great"),
    card("nutribullet Power Core 1200W", "B0H1R8NX9J", 89.99, "Big jug for less", "1200W with a 2.1L jug, 3 speeds, pulse and a smoothie setting; crushes ice, per the listing."),
    card("Ninja 2-in-1 Blender (BN750UK)", "B088TT4KTT", 134, "Jug and cup in one", "1200W, 2.1L jug plus a 700ml cup, three auto programmes; parts dishwasher safe."),
    card("Ninja Foodi Blender & Soup Maker (HB150UK)", "B07YF8YP5G", 149, "Best for hot soup", "1.7L glass jug with a built-in heater: cooks and blends soup in about 20 minutes, says Ninja."),
    card("Salter Kuro Soup Maker", "B0D6WCRZGB", 49.99, "Cheap soup maker", "1.6L, 900W, smooth and chunky settings and keep-warm."),
    card("Ninja BlendBoss with tumbler", "B0G599TG9N", 89, "Personal blender", "1100W; you blend in the tumbler and take it with you."),
]
relabel(g, "Bosch ErgoMixx hand blender", "Best hand blender")
sub(g, "- **Cheapest here:** Bosch ErgoMixx hand blender ({{p:B09BDCQMWQ}}).",
    "- **Cheapest here:** Philips 3000 Series jug ({{p:B09DLCDML9}}).\n- **Best hand blender:** Bosch ErgoMixx ({{p:B09BDCQMWQ}}).\n- **Big jug for less:** nutribullet Power Core 1200W ({{p:B0H1R8NX9J}}).\n- **Jug and cup:** Ninja 2-in-1 BN750UK ({{p:B088TT4KTT}}).\n- **Hot soup in the jug:** Ninja Foodi Blender & Soup Maker ({{p:B07YF8YP5G}}).")
sub(g, "### nutribullet or Ninja?",
    "## Blenders compared\n\n| Blender | Type | Size | Power | Amazon today |\n|---|---|---|---|---|\n"
    "| Philips 3000 Series | Jug | 1.9L jar | 450W | {{p:B09DLCDML9}} |\n| Bosch ErgoMixx | Hand blender | Beaker and chopper | - | {{p:B09BDCQMWQ}} |\n"
    "| Ninja Blast | Portable | 530ml | Rechargeable | {{p:B0CNH4G2TV}} |\n| nutribullet 600 | Personal | Cups | 600W | {{p:B01N27W15O}} |\n"
    "| nutribullet 900 | Personal | Cups | 900W | {{p:B01N39HGLD}} |\n| Ninja BlendBoss | Personal | Tumbler | 1100W | {{p:B0G599TG9N}} |\n"
    "| nutribullet Power Core | Jug | 2.1L | 1200W | {{p:B0H1R8NX9J}} |\n| Ninja Foodi Power Nutri 2-in-1 | Jug and cups | - | 1100W | {{p:B08RJVDD69}} |\n"
    "| Ninja 2-in-1 BN750UK | Jug and cup | 2.1L + 700ml | 1200W | {{p:B088TT4KTT}} |\n| Salter Kuro | Soup maker | 1.6L | 900W | {{p:B0D6WCRZGB}} |\n"
    "| Tower Soup & Smoothie | Soup maker | 1.6L | - | {{p:B077QG7L67}} |\n| Ninja Foodi Blender & Soup Maker | Heated jug | 1.7L glass | - | {{p:B07YF8YP5G}} |\n\n"
    "Sizes and power are from each maker's Amazon listing.\n\n### Jug, personal or hand blender?\n\n"
    "A personal blender (nutribullet, Ninja BlendBoss) blends straight into the cup you drink from, so it's best for one person's smoothies. A jug makes several servings and copes with sauces and crushed ice. A hand blender is cheapest, stores in a drawer and blends soup in the pan.\n\n### nutribullet or Ninja?")
sub(g, "Not usually. Sealed cups can build up pressure with hot liquid, so use a hand blender or a soup maker.",
    "Not usually. Sealed cups can build up pressure with hot liquid, so use a hand blender in the pan, or a soup maker that heats as it blends: the Salter Kuro ({{p:B0D6WCRZGB}}) or the Ninja Foodi Blender & Soup Maker ({{p:B07YF8YP5G}}), which has a glass jug.\n\n"
    "### Which blender crushes ice?\n\nLook for ice in the maker's description: the nutribullet 900 ({{p:B01N39HGLD}}) and the nutribullet Power Core ({{p:B0H1R8NX9J}}) both list it. Small 450W jugs like the Philips 3000 are better for soft fruit.")
save("blender-deals-uk", g)

# Monitors: 6 cards, no 4K, no OLED, no USB-C answer.
g = load("monitor-deals-uk")
g["deals"] += [
    card("Dell SE2426HS, 24-inch", "B0GVG3GHS8", 95.19, "Cheapest here", "24-inch Full HD IPS at 144Hz, height-adjustable stand, three-year warranty.", "great"),
    card("Dell SE2726D, 27-inch QHD", "B0GW8PLMZM", 123.28, "Cheapest QHD here", "27-inch QHD (2560x1440) IPS at 144Hz with FreeSync.", "great"),
    card("BenQ GW2790CE, 27-inch USB-C", "B0FQTCCJP1", 123.91, "One cable to a laptop", "27-inch Full HD at 144Hz with a USB-C input."),
    card("Samsung ViewFinity S71H, 32-inch 4K", "B0HG2JNFXF", 189, "Cheapest 4K here", "32-inch 4K IPS, 60Hz, HDR10; DisplayPort and HDMI."),
    card("LG 34U601B-B, 34-inch ultrawide", "B0GXKPHCHR", 199.99, "Ultrawide for work", "34-inch curved UWQHD at 120Hz with FreeSync Premium."),
    card("Dell UltraSharp U2724D, 27-inch", "B0CMXGDK5S", 299.99, "For photo and colour work", "27-inch QHD IPS Black, 120Hz, 98% DCI-P3, two USB-C ports."),
    card("Samsung Odyssey OLED G5, 27-inch", "B0FRMLFX47", 401.21, "Cheapest OLED here", "27-inch QD-OLED QHD at 180Hz, 0.03ms, glare-free coating; sold by a marketplace seller today."),
]
relabel(g, "Dell 27 Gaming Monitor", "Cheap 27-inch at 240Hz")
relabel(g, "MSI MAG 275QF, 27-inch", "QHD at 180Hz")
sub(g, "- **Cheapest here:** Dell 27 Gaming Monitor ({{p:B0GGRHTZQ5}}).", "- **Cheapest here:** Dell SE2426HS, 24-inch ({{p:B0GVG3GHS8}}).\n- **Cheapest QHD:** Dell SE2726D, 27-inch ({{p:B0GW8PLMZM}}).\n- **Cheap 27-inch at 240Hz:** Dell SE2726HG ({{p:B0GGRHTZQ5}}).")
sub(g, "- **Best value QHD:** MSI MAG 275QF, 27-inch ({{p:B0D1R9TMX7}}).", "- **QHD at 180Hz:** MSI MAG 275QF, 27-inch ({{p:B0D1R9TMX7}}).\n- **Cheapest 4K:** Samsung ViewFinity S71H, 32-inch ({{p:B0HG2JNFXF}}).\n- **Cheapest OLED:** Samsung Odyssey OLED G5, 27-inch ({{p:B0FRMLFX47}}).")
sub(g, "### What size monitor should I buy?",
    "## Monitors compared\n\n| Monitor | Size | Resolution | Refresh | USB-C | Amazon today |\n|---|---|---|---|---|---|\n"
    "| Dell SE2426HS | 24\" | Full HD | 144Hz | No | {{p:B0GVG3GHS8}} |\n| Dell P2425H | 24\" | Full HD | 100Hz | Yes | {{p:B0CZ7N3RH8}} |\n"
    "| Dell SE2726HG | 27\" | Full HD | 240Hz | No | {{p:B0GGRHTZQ5}} |\n| Dell SE2726D | 27\" | QHD | 144Hz | No | {{p:B0GW8PLMZM}} |\n"
    "| BenQ GW2790CE | 27\" | Full HD | 144Hz | Yes | {{p:B0FQTCCJP1}} |\n| MSI MAG 275QF | 27\" | QHD | 180Hz | No | {{p:B0D1R9TMX7}} |\n"
    "| LG UltraGear 27G610A | 27\" | QHD | 200Hz | No | {{p:B0FWQ8GJP6}} |\n| Samsung ViewFinity S71H | 32\" | 4K | 60Hz | No | {{p:B0HG2JNFXF}} |\n"
    "| LG 34U601B-B | 34\" curved | UWQHD | 120Hz | No | {{p:B0GXKPHCHR}} |\n| AOC CU34G4AD | 34\" curved | UWQHD | 180Hz | No | {{p:B0GWDZGT4T}} |\n"
    "| Samsung Odyssey G55H | 32\" curved | QHD | 180Hz | No | {{p:B0HG2R7DX3}} |\n| Dell UltraSharp U2724D | 27\" | QHD | 120Hz | Yes | {{p:B0CMXGDK5S}} |\n"
    "| Samsung Odyssey OLED G5 | 27\" | QHD | 180Hz | No | {{p:B0FRMLFX47}} |\n\n"
    "Specs are from each maker's Amazon listing.\n\n### What size monitor should I buy?")
sub(g, "### When are monitors cheapest?",
    "### Full HD, QHD or 4K?\n\nFull HD is fine at 24 inches. At 27 inches QHD looks noticeably sharper, and today it starts at {{p:B0GW8PLMZM}} with the Dell SE2726D. 4K suits 32 inches, films and photo work; the cheapest here is {{p:B0HG2JNFXF}}.\n\n"
    "### Can I plug a laptop in with one cable?\n\nOnly if both have USB-C with video. The Dell P2425H ({{p:B0CZ7N3RH8}}), the BenQ GW2790CE ({{p:B0FQTCCJP1}}) and the Dell UltraSharp U2724D ({{p:B0CMXGDK5S}}) list USB-C. Check your laptop's port supports DisplayPort over USB-C; most MacBooks and many Windows laptops do.\n\n"
    "### Is an OLED monitor worth it?\n\nFor games and films, it gives deeper blacks and far faster response than IPS: Samsung lists 0.03ms for the Odyssey OLED G5 ({{p:B0FRMLFX47}}). For spreadsheets and all-day static windows, a QHD IPS screen at a third of the price does the job, and avoids any worry about burn-in from taskbars and toolbars.\n\n"
    "### What monitor suits a PS5?\n\nThe PS5 sends up to 120Hz, in 1080p, 1440p or 4K ([PlayStation support](https://www.playstation.com/en-gb/support/hardware/ps5-display-video-output/)). A QHD screen at 144Hz or more, such as the Dell SE2726D, covers it. For 4K at 120Hz you need a 4K monitor with HDMI 2.1; the 60Hz ViewFinity won't do that.\n\n"
    "### When are monitors cheapest?")
save("monitor-deals-uk", g)

# Video doorbells: 14 cards but no comparison and stock questions ("Is it safe to buy Video doorbell on Amazon?").
g = load("video-doorbell-deals-uk")
i = g["body"].index("### When are Video doorbell prices lowest?"); k = g["body"].index("**On a budget?**")
g["body"] = g["body"][:i] + (
    "## Which to buy\n\n| Doorbell | Power | Video | Needs a subscription to save clips? | Amazon today |\n|---|---|---|---|---|\n"
    "| Tapo TD21 | Battery | 2K | No, microSD or Tapo Care | {{p:B0DGLVB89G}} |\n| Ring Wired 2K | Wired | 2K | Yes, Ring Home | {{p:B0FJJM9R3Z}} |\n"
    "| Blink Video Doorbell | AA batteries | HD | No with a Sync Module and USB stick, or Blink plan | {{p:B0DJDT13SC}} |\n"
    "| Ring Battery 2K | Battery | 2K | Yes, Ring Home | {{p:B0FHJ91JY5}} |\n| Tapo D235 | Battery | 2K 5MP | No, microSD or Tapo Care | {{p:B0DK5ZPSHH}} |\n"
    "| eufy E340 | Battery or wired | 2K, two cameras | No, 8GB built in | {{p:B0CF8RPX5M}} |\n| Google Nest Doorbell (battery) | Battery | 960p | For history, Google Home Premium | {{p:B09TBCTQ59}} |\n"
    "| Ring Battery 2K Plus | Battery | 2K | Yes, Ring Home | {{p:B0F6436L5P}} |\n| Ring Battery 4K Pro | Battery | 4K | Yes, Ring Home | {{p:B0FPPNS1K6}} |\n\n"
    "Power and video are from each maker's listing. Without a plan, Ring and Nest still show live video and ring your phone; recordings need the plan.\n\n"
    "### Which video doorbell works without a subscription?\n\nThe eufy E340 ({{p:B0CF8RPX5M}}) stores clips on 8GB of built-in memory, and the Tapo TD21 ({{p:B0DGLVB89G}}) and D235 ({{p:B0DK5ZPSHH}}) record to a microSD card. See [video doorbells without a subscription](/guides/best-video-doorbell-without-subscription-uk/).\n\n"
    "### Battery or wired?\n\nWired doorbells run off your old doorbell's wiring, so they never need charging. Battery ones fit any door in minutes; the Blink runs on three AA lithium batteries that Blink rates at up to two years.\n\n"
    "### Will a video doorbell work with my old chime?\n\nWired Ring doorbells can ring an existing mechanical chime. Battery ones ring your phone, and the Tapo TD21 and D235 come with a plug-in chime in the box.\n\n"
) + g["body"][k:]
sub(g, "### Is it safe to buy Video doorbell on Amazon?\n\n", "### Is it safe to buy a video doorbell on Amazon?\n\n") if "### Is it safe to buy Video doorbell on Amazon?" in g["body"] else None
save("video-doorbell-deals-uk", g)

# AirTag (winner): 3 cards. The page tells people they need a holder but sold none.
g = load("airtag-deals-uk")
g["deals"] += [
    card("Belkin AirTag holder with key ring", "B093333693", 9.99, "Cheap key ring holder", "Twist-and-lock case with a key ring; fits 1st and 2nd generation AirTags."),
    card("Apple AirTag FineWoven Key Ring", "B0HJ9VG878", 35, "Apple's own holder", "Apple's woven key ring with a magnetic loop. Dark Olive."),
    card("citymore AirTag wallet card, 2-pack", "B0BY816XLR", 7.99, "For a wallet", "Thin card-shaped holder that slips into a wallet or bag."),
    card("citymore AirTag dog collar holder, 2-pack", "B0F9FGVMMH", 7.59, "For a pet's collar", "Silicone holder that threads onto collars up to 1.2 inches wide."),
]
sub(g, "- **You'll also need a holder:** an AirTag has no hole for a key ring. See [AirTag holders and accessories](/guides/airtag-accessories-uk/).",
    "- **You'll also need a holder:** an AirTag has no hole for a key ring. The Belkin key ring holder is {{p:B093333693}}, Apple's FineWoven Key Ring {{p:B0HJ9VG878}}. For a wallet there are card-shaped holders ({{p:B0BY816XLR}} for two). More in [AirTag holders and accessories](/guides/airtag-accessories-uk/).")
sub(g, "The Galaxy SmartTag2 ({{p:B0CG76P1K7}}, or {{p:B0CG77NW4M}} for four) works", "The Galaxy SmartTag2 ({{p:B0CG76P1K7}}) works")
sub(g, "and amazon doesn't announce", "and Amazon doesn't announce")
sub(g, "### Can you put an AirTag in checked luggage?",
    "### Which battery does an AirTag use?\n\nA CR2032 coin cell, which you can change yourself on both generations ([Apple: AirTag 2nd generation specs](https://support.apple.com/en-gb/126203)). Apple warns that some CR2032 cells with a bitter coating, sold as child-safe, might not work ([Apple support](https://support.apple.com/en-gb/HT211670)), so pick a cell without one.\n\n"
    "### Can I put an AirTag on my dog or cat?\n\nYes, in a collar holder ({{p:B0F9FGVMMH}} for two). It only shows where the pet was last near an Apple device, so it's not a live GPS tracker.\n\n"
    "### Can you put an AirTag in checked luggage?")
save("airtag-deals-uk", g)

# Garmin (winner): 8 cards, 5 questions, one unlinked "See Fitbit vs Garmin".
g = load("garmin-deals-uk")
g["deals"] += [
    card("Garmin Forerunner 70 (43mm)", "B0H1FBRQD9", 165, "Newer first running watch", "AMOLED screen, HRV status and Garmin Coach plans; up to 13 days in smartwatch mode and 23 hours of GPS, says Garmin."),
    card("Garmin Forerunner 570 (47mm)", "B0F8QYXTXH", 369, "Newest race-training pick", "Garmin's brightest AMOLED with buttons; up to 11 days smartwatch, 18 hours GPS; running and triathlon plans."),
    card("Garmin Venu 3S (41mm)", "B0CDC6Y617", 257, "Venu 3 for smaller wrists", "The 41mm Venu 3: AMOLED, sleep coaching and Body Battery; up to 10 days."),
    card("Garmin Forerunner 265S (42mm)", "B0C2QG2D3Y", 279, "Forerunner 265 for smaller wrists", "42mm version with music; up to 15 days smartwatch and 20 hours GPS."),
    card("Garmin Instinct 3 Solar (45mm)", "B0DSG9VCRH", 221, "Longest battery", "Solar charging lens; Garmin lists unlimited smartwatch battery with enough sun, plus a torch and 10ATM water rating."),
    card("Garmin Venu X1 (51mm)", "B0FCYJ9ZLF", 489.74, "Biggest screen", "2-inch AMOLED in an 8mm case; up to 8 days smartwatch, 16 hours GPS."),
]
sub(g, "- **Tough, long battery:** Instinct E ({{p:B0DSC72873}}).", "- **Smaller wrists:** Venu 3S ({{p:B0CDC6Y617}}) or Forerunner 265S ({{p:B0C2QG2D3Y}}).\n- **Tough, long battery:** Instinct E ({{p:B0DSC72873}}), or Instinct 3 Solar ({{p:B0DSG9VCRH}}) for solar charging.")
sub(g, "For running, GPS accuracy and battery, yes. See Fitbit vs Garmin.", "For running, GPS and battery life, yes: most Garmins here last 10 days or more between charges. See [Fitbit vs Garmin](/guides/fitbit-vs-garmin-uk/).")
sub(g, "### Which is the best Garmin watch to buy now?",
    "## Garmin watches compared\n\n| Watch | Case | Smartwatch battery | GPS battery | Amazon today |\n|---|---|---|---|---|\n"
    "| Forerunner 70 | 43mm | 13 days | 23 hours | {{p:B0H1FBRQD9}} |\n| Forerunner 265S | 42mm | 15 days | 20 hours | {{p:B0C2QG2D3Y}} |\n"
    "| Forerunner 570 | 47mm | 11 days | 18 hours | {{p:B0F8QYXTXH}} |\n| Venu 3S | 41mm | 10 days | - | {{p:B0CDC6Y617}} |\n"
    "| Instinct 3 Solar | 45mm | Unlimited with sun | - | {{p:B0DSG9VCRH}} |\n| Venu X1 | 51mm | 8 days | 16 hours | {{p:B0FCYJ9ZLF}} |\n\n"
    "Battery figures are Garmin's own, from its Amazon listings; real use with music or the screen always on is shorter.\n\n"
    "### Forerunner 70, 165 or 265?\n\nAll three have an AMOLED screen and GPS. The 70 ({{p:B0H1FBRQD9}}) and 165 ({{p:B0CT3SGHXL}}) suit a first running watch; the 265 ({{p:B0BS1T9J4Y}}) adds more detail on recovery and training load. See [Forerunner 70 vs 165 vs 265](/guides/garmin-forerunner-70-vs-165-vs-265-uk/).\n\n"
    "### Which Garmin is best for small wrists?\n\nThe Venu 3S at 41mm ({{p:B0CDC6Y617}}) and the Forerunner 265S at 42mm ({{p:B0C2QG2D3Y}}). The Forerunner 165 is 43mm.\n\n"
    "### Which Garmin has the longest battery?\n\nThe Instinct 3 Solar ({{p:B0DSG9VCRH}}): Garmin lists unlimited smartwatch battery if it gets enough sunlight. Without solar, the Forerunner 265S lists up to 15 days.\n\n"
    "### Which is the best Garmin watch to buy now?")
save("garmin-deals-uk", g)

# Oral-B (winner): the iO6 row in the table has had no Amazon price for days and showed an empty cell.
g = load("oral-b-black-friday-deals-2026")
sub(g, "| iO6 | {{p:B094VJN482}} | App and more modes |\n", "")
save("oral-b-black-friday-deals-2026", g)
print("part 2 ok")

# ---- Part 3: tighten claims to what the sources say ----
g = load("monitor-deals-uk")
sub(g, "The PS5 sends up to 120Hz, in 1080p, 1440p or 4K ([PlayStation support](https://www.playstation.com/en-gb/support/hardware/ps5-display-video-output/)). A QHD screen at 144Hz or more, such as the Dell SE2726D, covers it. For 4K at 120Hz you need a 4K monitor with HDMI 2.1; the 60Hz ViewFinity won't do that.",
    "Sony says the PS5 can output 1440p and 4K, and 120Hz in games that support it, over HDMI 2.1 ([PlayStation support](https://www.playstation.com/en-ie/support/hardware/ps5-4k-resolution-guide/)). A QHD screen at 120Hz or more with HDMI, such as the Dell SE2726D, covers most of that. For 4K at 120Hz you need a 4K monitor with HDMI 2.1; the 60Hz ViewFinity won't do it.")
sub(g, "| Monitor | Size | Resolution | Refresh | USB-C | Amazon today |", "| Monitor | Size | Resolution | Refresh | USB-C listed | Amazon today |")
g["body"] = re.sub(r"(\| [^|\n]+ \| [^|\n]+ \| [^|\n]+ \| [^|\n]+ \| )No( \| \{\{p:)", r"\1-\2", g["body"])
next(d for d in g["deals"] if d["name"].startswith("Samsung Odyssey OLED G5"))["note"] = "27-inch QD-OLED QHD at 180Hz, 0.03ms, glare-free coating. Amazon price refreshed every morning."
save("monitor-deals-uk", g)

g = load("video-doorbell-deals-uk")
for a, b in [("| No, microSD or Tapo Care |", "| No for microSD recording; Tapo Care for cloud |"),
             ("| Yes, Ring Home |", "| Yes, a Ring plan |"),
             ("| No with a Sync Module and USB stick, or Blink plan |", "| Blink plan, or a Sync Module 2 with a USB stick |"),
             ("| For history, Google Home Premium |", "| Some free event history; more with Google's paid plan |")]:
    g["body"] = g["body"].replace(a, b)
sub(g, "Without a plan, Ring and Nest still show live video and ring your phone; recordings need the plan.",
    "Without a plan, Ring still shows live video and rings your phone; saved recordings need the plan.")
sub(g, "The eufy E340 ({{p:B0CF8RPX5M}}) stores clips on 8GB of built-in memory, and the Tapo TD21 ({{p:B0DGLVB89G}}) and D235 ({{p:B0DK5ZPSHH}}) record to a microSD card.",
    "The eufy E340 ({{p:B0CF8RPX5M}}) stores clips on 8GB of built-in memory with no monthly fee, as its listing says. Tapo doorbells can record to a microSD card; check the listing for the model you pick.")
sub(g, "Wired Ring doorbells can ring an existing mechanical chime. Battery ones ring your phone, and the Tapo TD21 and D235 come with a plug-in chime in the box.",
    "Check the maker's page before you buy, as it depends on your chime. Battery doorbells ring your phone; to hear them indoors you need a plug-in chime, and the Tapo TD21 and D235 listings include one.")
save("video-doorbell-deals-uk", g)

g = load("airtag-deals-uk")
next(d for d in g["deals"] if d["name"] == "Apple AirTag FineWoven Key Ring")["note"] = "Apple's own woven key ring holder, in Dark Olive. Amazon price refreshed every morning."
save("airtag-deals-uk", g)
print("part 3 ok")

# ---- Part 4: Dedica Style in black went out of stock at 15:27; the red one is in stock. Missing full stops. ----
g = load("coffee-machine-deals-uk")
i = next(n for n, d in enumerate(g["deals"]) if d["name"] == "De'Longhi Dedica Style")
g["deals"].insert(i + 1, card("De'Longhi Dedica Style, red", "B06WD7Z8GD", 174.55, "Dedica in another colour", "The same slim manual espresso machine and milk frother in red."))
sub(g, "| De'Longhi Dedica Style | Manual espresso | Steam wand | {{p:B06X3Z9MF3}} |", "| De'Longhi Dedica Style | Manual espresso | Steam wand | black {{p:B06X3Z9MF3}}, red {{p:B06WD7Z8GD}} |")
sub(g, "the Tassimo My Way 2 is {{p:B0812552CW}}**", "the Tassimo My Way 2 is {{p:B0812552CW}}.**", "intro")
save("coffee-machine-deals-uk", g)
g = load("monitor-deals-uk")
sub(g, "curved ultrawide is {{p:B0GWDZGT4T}}**", "curved ultrawide is {{p:B0GWDZGT4T}}.**", "intro")
save("monitor-deals-uk", g)
print("part 4 ok")

# ---- Part 5: two more card notes with price ranges over time; a renewed watch not named as renewed ----
g = load("apple-watch-series-12-deals-uk")
d = next(x for x in g["deals"] if x["name"] == "Apple Watch Series 11 GPS 46mm, Space Grey")
d["name"] = "Apple Watch Series 11 GPS 46mm, Space Grey (Renewed)"
d["note"] = d["note"].replace("Last year's model; this listing has moved between £245 and £294.99 this week.", "Last year's model, renewed (not new).")
save("apple-watch-series-12-deals-uk", g)
g = load("christmas-gifts-for-men-2026")
d = next(x for x in g["deals"] if x["name"] == "MEATER Pro wireless meat thermometer")
d["note"] = "For the man who does the roast or the barbecue: the app tells him exactly when the meat is done."
g["updated"] = "2027-01-01"; f = "content/posts/guide-christmas-gifts-for-men-2026.json"
json.dump(g, open(f, "w"), ensure_ascii=False, indent=2); open(f, "a").write("\n")
print("part 5 ok")
