# 17 Dec 2026 (owner: "its all about volume… 1,2,7 sound good"): programmatic "<product family> deals UK" pages,
# the format ChatGPT cites most (every top-10 lander, Cloudflare 7d). One page per curated product family, built only from
# Amazon prices dated yesterday/today in data/amz-prices.json, and only when the family has >= 3 distinct priced products
# after removing accessories, Renewed/refurbished items and price outliers. Re-runnable: refreshes its own pages, never
# overwrites hand-written guides (pages it owns carry "generated": "model_pages").
import json, re, os, statistics, datetime
TODAY = datetime.date.today().isoformat()
YDAY = (datetime.date.today() - datetime.timedelta(days=1)).isoformat()
d = json.load(open("data/amz-prices.json"))
BY = {}
for v in d.values():
    a = v.get("asin")
    if a and v.get("p") and v.get("at", "")[:10] >= YDAY and (a not in BY or BY[a]["at"] < v["at"]): BY[a] = v
BAD = re.compile(r"advent calendar 202[0-5]|renewed|refurb|\(Re\b|pre-owned|used -|import|compatible|replacement|\bfor (apple|dyson|samsung|ninja|shark|sony|ps5|xbox|nintendo|switch|kindle|garmin|iphone|ipad|airpods|lego)\b|case\b|cover\b|screen protector|strap|band\b|sticker|skin\b|holder|mount|stand\b|cable|adapter|filter|brush heads?|refill|spare", re.I)
# (slug, display name, include regex, extra exclude regex or None, see-also guide slugs)
F = [
 ("iphone-17-deals-uk", "iPhone 17", r"^apple iphone 17", None, ["apple-deals-uk", "iphone-17-accessories-uk"]),
 ("imac-deals-uk", "iMac", r"^apple imac", None, ["apple-deals-uk", "mac-mini-deals-uk"]),
 ("samsung-galaxy-s26-deals-uk", "Samsung Galaxy S26", r"galaxy s26", None, ["samsung-galaxy-tab-deals-uk"]),
 ("samsung-galaxy-watch-deals-uk", "Samsung Galaxy Watch", r"samsung galaxy watch", None, ["smartwatch-deals-uk"]),
 ("samsung-tv-deals-uk", "Samsung TV", r"^samsung .*\b(qled|oled|crystal|neo qled|frame|uhd)\b.*tv|^samsung \d\d.{0,4}inch", r"monitor", ["tv-black-friday-deals-2026", "55-inch-tv-deals-uk"]),
 ("lg-tv-deals-uk", "LG TV", r"^lg .*(oled|qned|nanocell|uhd|smart tv)", r"monitor", ["oled-tv-deals-uk", "tv-black-friday-deals-2026"]),
 ("hisense-tv-deals-uk", "Hisense TV", r"^hisense", r"soundbar|monitor", ["tv-black-friday-deals-2026", "55-inch-tv-deals-uk"]),
 ("tcl-tv-deals-uk", "TCL TV", r"^tcl", None, ["tv-black-friday-deals-2026", "43-inch-tv-deals-uk"]),
 ("google-pixel-deals-uk", "Google Pixel", r"^google pixel (\d|10|9a)", r"buds|watch", ["google-pixel-9a-vs-pixel-10-uk"]),
 ("google-nest-deals-uk", "Google Nest and Google Home", r"^google (nest|home)", None, ["home-security-deals-uk"]),
 ("sony-wh-1000xm-deals-uk", "Sony WH-1000XM headphones", r"sony wh-1000xm", None, ["sony-headphones-deals-uk", "noise-cancelling-headphones-deals-uk"]),
 ("sony-bravia-tv-deals-uk", "Sony Bravia TV", r"sony bravia", None, ["tv-black-friday-deals-2026"]),
 ("dualsense-controller-deals-uk", "PS5 DualSense controller", r"dualsense", r"charg|grip|thumb", ["ps5-black-friday-deals-2026", "ps5-accessories-uk"]),
 ("xbox-controller-deals-uk", "Xbox controller", r"xbox (wireless|elite).*controller", r"charg|grip", ["gifts-for-gamers-uk"]),
 ("nintendo-switch-2-console-deals-uk", "Nintendo Switch 2 console", r"^nintendo switch 2 (console|\+|bundle)|^nintendo switch 2$", None, ["nintendo-switch-2-black-friday-deals-2026", "nintendo-switch-2-games-deals-uk"]),
 ("dyson-v8-deals-uk", "Dyson V8", r"^dyson v8", None, ["dyson-v15-vs-v12-vs-v8-uk", "dyson-black-friday-deals-2026"]),
 ("dyson-supersonic-deals-uk", "Dyson Supersonic", r"dyson supersonic", None, ["hair-dryer-deals-uk", "dyson-airwrap-deals-uk"]),
 ("dyson-purifier-deals-uk", "Dyson purifier fan", r"^dyson (purifier|pure|hot\+cool|cool|big\+quiet)", None, ["air-purifier-deals-uk"]),
 ("shark-cordless-vacuum-deals-uk", "Shark cordless vacuum", r"^shark .*(cordless|stick|stratos|detect|powerdetect)", r"robot|steam|air fryer|flexstyle|hair|fan\b", ["shark-black-friday-deals-2026", "shark-vs-dyson-cordless"]),
 ("shark-robot-vacuum-deals-uk", "Shark robot vacuum", r"^shark .*robot", None, ["robot-vacuum-deals-uk"]),
 ("ninja-air-fryer-deals-uk", "Ninja air fryer", r"^ninja .*(air fryer|airfryer|foodi max|dual zone|crispi)", r"liner|rack|accessor", ["air-fryer-deals-uk", "ninja-vs-cosori-air-fryer-uk"]),
 ("ninja-blender-deals-uk", "Ninja blender", r"^ninja .*(blender|blast|nutri)", None, ["nutribullet-vs-ninja-blender-uk"]),
 ("ninja-coffee-machine-deals-uk", "Ninja coffee machine", r"^ninja .*(coffee|espresso|\bluxe\b)", r"creami", ["bean-to-cup-coffee-machine-deals-uk"]),
 ("delonghi-coffee-machine-deals-uk", "De'Longhi coffee machine", r"^de'?longhi", r"descal|jug|cup|radiator|heater|fan\b|dehumid|kettle|toaster", ["bean-to-cup-coffee-machine-deals-uk", "sage-bambino-vs-delonghi-dedica-uk"]),
 ("nespresso-machine-deals-uk", "Nespresso machine", r"nespresso.*(vertuo|essenza|citiz|inissia|creatista|lattissima|pixie|machine)", r"pods|capsul", ["nespresso-deals-uk", "nespresso-vertuo-pop-vs-next-uk"]),
 ("philips-airfryer-deals-uk", "Philips Airfryer", r"^philips .*air ?fryer", None, ["air-fryer-deals-uk"]),
 ("philips-oneblade-deals-uk", "Philips OneBlade", r"oneblade", r"blade(s)? pack", ["electric-shaver-deals-uk"]),
 ("philips-sonicare-deals-uk", "Philips Sonicare", r"sonicare", r"heads", ["electric-toothbrush-deals-uk", "oral-b-vs-philips-sonicare-uk"]),
 ("philips-hue-deals-uk", "Philips Hue", r"philips hue", None, ["smart-home-gifts-uk"]),
 ("oral-b-io-deals-uk", "Oral-B iO", r"oral-b io", r"heads|handle only", ["oral-b-black-friday-deals-2026", "electric-toothbrush-deals-uk"]),
 ("garmin-forerunner-deals-uk", "Garmin Forerunner", r"garmin forerunner", None, ["garmin-deals-uk", "garmin-forerunner-70-vs-165-vs-265-uk"]),
 ("garmin-venu-deals-uk", "Garmin Venu", r"garmin venu", None, ["garmin-deals-uk", "garmin-venu-3-vs-venu-4-uk"]),
 ("garmin-fenix-deals-uk", "Garmin fēnix and Instinct", r"garmin (f[eē]nix|instinct|epix)", None, ["garmin-deals-uk"]),
 ("ring-camera-deals-uk", "Ring cameras and doorbells", r"^ring ", r"chime|solar panel", ["ring-doorbell-black-friday-deals-2026", "home-security-deals-uk"]),
 ("blink-camera-deals-uk", "Blink camera", r"^blink ", None, ["home-security-deals-uk"]),
 ("eufy-deals-uk", "eufy", r"^eufy", None, ["robot-vacuum-deals-uk", "home-security-deals-uk"]),
 ("kindle-colorsoft-deals-uk", "Kindle Colorsoft", r"kindle colorsoft", None, ["kindle-paperwhite-deals-uk", "kindle-vs-kindle-colorsoft-uk"]),
 ("amazon-kids-tablet-deals-uk", "Amazon Fire Kids tablet", r"^amazon .*(kids tablet|kids pro|fire .*kids)", None, ["best-tablet-for-kids-uk", "ipad-for-kids-uk"]),
 ("sonos-deals-uk", "Sonos", r"^sonos", None, ["soundbar-deals-uk", "bluetooth-speaker-deals-uk"]),
 ("edifier-speaker-deals-uk", "Edifier speakers and headphones", r"^edifier", None, ["bluetooth-speaker-deals-uk"]),
 ("soundcore-deals-uk", "Soundcore (Anker) earbuds and speakers", r"soundcore", None, ["wireless-earbuds-deals-uk"]),
 ("anker-charger-deals-uk", "Anker chargers and power banks", r"^anker .*(charger|power bank|maggo|nano|prime)", None, ["power-bank-deals-uk"]),
 ("logitech-mouse-deals-uk", "Logitech mouse", r"^logitech .*mouse", None, ["tech-gifts-under-100-uk"]),
 ("logitech-keyboard-deals-uk", "Logitech keyboard", r"^logitech .*keyboard", None, ["tech-gifts-under-100-uk"]),
 ("dji-deals-uk", "DJI drones and cameras", r"^dji", None, ["dji-mini-4k-vs-mini-4-pro-uk"]),
 ("gopro-deals-uk", "GoPro", r"^gopro", None, ["instant-camera-deals-uk"]),
 ("remington-deals-uk", "Remington", r"^remington", r"shaving head|foil|haargl|cutter", ["hair-straightener-deals-uk", "electric-shaver-deals-uk"]),
 ("babyliss-deals-uk", "BaByliss", r"^babyliss", None, ["hair-dryer-deals-uk", "hair-straightener-deals-uk"]),
 ("braun-deals-uk", "Braun shavers and IPL", r"^braun", None, ["electric-shaver-deals-uk", "braun-vs-philips-lumea-ipl-uk"]),
 ("ghd-deals-uk", "ghd", r"^ghd", None, ["ghd-black-friday-deals-2026", "hair-straightener-deals-uk"]),
 ("lumie-deals-uk", "Lumie light", r"^lumie", None, ["sad-lamp-deals-uk", "sunrise-alarm-clock-deals-uk"]),
 ("sandisk-deals-uk", "SanDisk memory and SSDs", r"^sandisk", None, ["tech-gifts-under-30-uk"]),
 ("amazfit-deals-uk", "Amazfit smartwatch", r"^amazfit", None, ["smartwatch-deals-uk", "fitness-tracker-deals-uk"]),
 ("lego-icons-deals-uk", "LEGO Icons", r"^lego icons", None, ["lego-black-friday-deals-2026", "lego-botanicals-deals-uk"]),
 ("lego-city-deals-uk", "LEGO City", r"^lego city", None, ["lego-black-friday-deals-2026"]),
 ("lego-friends-deals-uk", "LEGO Friends", r"^lego friends", None, ["lego-black-friday-deals-2026"]),
 ("lego-ninjago-deals-uk", "LEGO Ninjago", r"^lego ninjago", None, ["lego-black-friday-deals-2026"]),
 ("lego-marvel-deals-uk", "LEGO Marvel", r"^lego (marvel|super heroes)", None, ["lego-black-friday-deals-2026"]),
 ("lego-disney-deals-uk", "LEGO Disney", r"^lego (\| )?disney", None, ["lego-black-friday-deals-2026"]),
 ("lego-speed-champions-deals-uk", "LEGO Speed Champions", r"^lego speed champions", None, ["lego-black-friday-deals-2026"]),
 ("lego-duplo-deals-uk", "LEGO DUPLO", r"^lego duplo", None, ["lego-black-friday-deals-2026"]),
 ("cadbury-deals-uk", "Cadbury", r"^cadbury", None, ["christmas-chocolate-deals-uk"]),
 ("vtech-deals-uk", "VTech toys", r"^vtech", r"kidizoom", ["vtech-kidizoom-deals-uk"]),
 ("hasbro-games-deals-uk", "Hasbro games", r"^hasbro", None, ["board-games-deals-uk"]),
 ("disney-toys-deals-uk", "Disney toys and gifts", r"^disney", r"gift card", ["christmas-gifts-for-kids-uk"]),
]
existing = {f[6:-5] for f in os.listdir("content/posts") if f.startswith("guide-")}
fmt = lambda x: f"£{x:,.2f}".replace(".00", "") if x >= 100 else f"£{x:.2f}"
P = lambda a: "{{p:" + a + "}}"
def short_name(t):
    t = re.split(r"\s[–|—-]\s|, |\| |: ", t)[0].strip()
    t = re.sub(r"\s+", " ", t.replace("\u200b", ""))
    return t[:72].rstrip(" ,-(")
made, skipped = [], []
for slug, name, inc, exc, see in F:
    owned = False
    if slug in existing:
        try: owned = json.load(open(f"content/posts/guide-{slug}.json")).get("generated") == "model_pages"
        except Exception: pass
        if not owned: skipped.append((slug, "exists")); continue
    rows = [v for v in BY.values() if re.search(inc, v["title"], re.I) and not BAD.search(v["title"]) and not (exc and re.search(exc, v["title"], re.I))]
    if len(rows) >= 3:  # drop price outliers (accessory leaks or resellers): keep 0.2x..5x of the median
        med = statistics.median(r["p"] for r in rows); rows = [r for r in rows if med * 0.2 <= r["p"] <= med * 5]
    seen, uniq = set(), []
    for r in sorted(rows, key=lambda r: r["p"]):
        k = short_name(r["title"]).lower()
        if k in seen: continue
        seen.add(k); uniq.append(r)
    if len(uniq) < 3: skipped.append((slug, f"{len(uniq)} products")); continue
    picks = uniq[:10]
    lo, hi = picks[0], picks[-1]
    deals = [{"name": short_name(r["title"]), "retailer": "Amazon", "price": r["p"], "url": f"https://www.amazon.co.uk/dp/{r['asin']}",
              "verdict": ("Cheapest today" if i == 0 else "Top-priced pick" if i == len(picks) - 1 else "Also on Amazon"),
              "verdictLevel": "great" if i == 0 else "good", "note": "Amazon price refreshed every morning."} for i, r in enumerate(picks)]
    short = (f"the cheapest {name} on Amazon UK today is the {short_name(lo['title'])} at {P(lo['asin'])}. "
             f"We compare {len(picks)} {name} products below, from {P(lo['asin'])} to {P(hi['asin'])}, and re-check every price each morning.")
    lines = "\n".join(f"- **{short_name(r['title'])}:** {P(r['asin'])} on Amazon." for r in picks)
    faqs = [(f"What's the cheapest {name} in the UK today?", f"On Amazon UK it's the {short_name(lo['title'])} at {P(lo['asin'])} (checked {{{{checked}}}}). Prices change daily; every card on this page refreshes each morning."),
            (f"When are {name} prices lowest?", f"Amazon's biggest cuts usually land in Prime Day (July), Black Friday (late November), Boxing Day and the January sales. Each product's price page shows the lowest price we've tracked, so you can tell whether today's price is a genuine deal."),
            (f"Is it safe to buy {name} on Amazon?", "Buy items sold or dispatched by Amazon for the easiest returns and warranty claims, and avoid unusually cheap listings from unknown sellers. We only list new products and skip refurbished and imported stock."),
            ("How do you check these prices?", "We read each product's Amazon UK price every morning and only show prices dated today or yesterday. If a price looks out of line with the rest of the range, we leave it out.")]
    body = f"## {name} prices on Amazon UK today\n\n{lines}\n\n" + "\n\n".join(f"### {q}\n\n{a}" for q, a in faqs) + \
           "\n\nSee also: " + ", ".join(f"[{s.replace('-uk','').replace('-',' ').replace(' 2026','')}](/guides/{s}/)" for s in see if s in existing) + ", [all product deals pages](/guides/product-deals-uk/)."
    p = {"type": "guide", "generated": "model_pages", "date": TODAY, "updated": TODAY, "slug": slug, "tags": ["deals"],
         "title": f"{name} deals UK: today's cheapest prices",
         "seoTitle": f"{name} Deals UK: Cheapest Price Today {P(lo['asin'])}",
         "description": f"{name} deals in the UK: today's Amazon prices for {len(picks)} {name} products, from cheapest up, checked every morning.",
         "intro": f"**Short answer (checked {{{{checked}}}}): {short}**\n\nAmazon prices on each card refresh every morning.", "body": body, "deals": deals}
    json.dump(p, open(f"content/posts/guide-{slug}.json", "w"), indent=2, ensure_ascii=False); made.append((slug, len(picks), fmt(lo["p"])))
# Index page of every product deals page (generated + hand-written "-deals-uk")
allp = sorted({f[6:-5] for f in os.listdir("content/posts") if f.startswith("guide-") and f.endswith("-deals-uk.json")})
titles = {s: json.load(open(f"content/posts/guide-{s}.json"))["title"].split(":")[0].replace(" deals UK", "").replace(" Deals UK", "") for s in allp}
idx = {"type": "guide", "generated": "model_pages", "date": TODAY, "updated": TODAY, "slug": "product-deals-uk", "tags": ["deals"],
       "title": "Product deals UK: today's Amazon prices, product by product",
       "seoTitle": "Product Deals UK: Today's Amazon Prices A–Z (Checked Daily)",
       "description": f"Every Snapped Up product deals page in one place: {len(allp)} products and ranges with Amazon UK prices checked every morning.",
       "intro": f"**Short answer: pick a product below to see today's Amazon UK prices for every model, cheapest first. {len(allp)} pages, re-checked every morning.**",
       "body": "## All product deals pages\n\n" + "\n".join(f"- [{titles[s]}](/guides/{s}/)" for s in allp) + "\n\n### How often are prices checked?\n\nEvery morning. Each card shows Amazon's price from today or yesterday.\n\n### Why don't you list other shops?\n\nOn these pages we compare Amazon models against each other; our gift and deals guides compare other UK shops too.\n\n### How do I find the lowest price you've tracked?\n\nOpen the product's price page from its card: it shows the lowest and highest prices we've recorded.\n\nSee also: [Apple deals](/guides/apple-deals-uk/), [deals by brand](/brands/).",
       "deals": []}
json.dump(idx, open("content/posts/guide-product-deals-uk.json", "w"), indent=2, ensure_ascii=False)
print("MADE", len(made)); [print(" ", m) for m in made]
print("SKIPPED", len(skipped)); print(" ", skipped)
