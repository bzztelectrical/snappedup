# 19 Dec 2026 evening growth run: 5 model-level "<model> deals UK" pages the family generator can't group,
# plus refreshes of 2 ChatGPT landers (airpods, fire-tv-stick). Prices: data/amz-prices.json dated 18-19 Dec only.
import json, re
D = json.load(open("data/amz-prices.json"))
BY = {}
for v in D.values():
    a = v.get("asin")
    if a and (a not in BY or v["at"] > BY[a]["at"]): BY[a] = v
def price(a):
    v = BY[a]; assert v["at"][:10] >= "2026-12-18", (a, v["at"]); assert not re.search(r"renewed|refurb|\(Re", v["title"], re.I), a
    return v["p"]
NOTE = "Amazon price refreshed every morning."
A = lambda a: f"https://www.amazon.co.uk/dp/{a}"
P = lambda a: "{{p:" + a + "}}"
NEW = []
def page(slug, title, seo, desc, short, picks, faqs, see, tags, extra=""):
    ds = [{"name": n, "retailer": "Amazon", "price": price(a), "url": A(a), "verdict": v, "verdictLevel": l, "note": f"{note} {NOTE}"} for (n, a, v, l, note) in picks]
    buy = [f"**{v}:** {n} ({P(a)})." for (n, a, v, l, note) in picks]
    body = "## Which to buy\n\n" + "\n".join(f"- {b}" for b in buy) + "\n\n" + "\n\n".join(f"### {q}\n\n{a}" for q, a in faqs) + (f"\n\n{extra}" if extra else "") + "\n\nSee also: " + ", ".join(f"[{t}](/guides/{s}/)" for t, s in see) + "."
    p = {"type": "guide", "date": "2026-12-19", "updated": "2026-12-19", "slug": slug, "tags": list(tags), "title": title, "seoTitle": seo, "description": desc,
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
def save(s, p): json.dump(p, open(f"content/posts/guide-{s}.json", "w"), indent=2, ensure_ascii=False)
def load(s): return json.load(open(f"content/posts/guide-{s}.json"))
LINKS = 0
def link(parent, slug, text):
    """Append [text](/guides/slug/) to the parent's last 'See also' line (or add one)."""
    global LINKS
    p = load(parent); b = p["body"]
    if f"/guides/{slug}/" in b: return
    m = list(re.finditer(r"See also: (.*)$", b, re.M)); l = f"[{text}](/guides/{slug}/)"
    if m:
        x = m[-1]; line = x.group(1).rstrip()
        b = b[:x.start(1)] + (line[:-1] if line.endswith(".") else line) + f", {l}." + b[x.end(1):]
    else: b = b.rstrip() + f"\n\nSee also: {l}."
    p["body"] = b; save(parent, p); LINKS += 1

# ---------- 1. Nintendo Switch Online (Christmas Day: new Switch 2 owners need it for online play) ----------
deals("nintendo-switch-online-deals-uk", "Nintendo Switch Online", "B07BB8L9LT",
 [("Nintendo Switch Online 12 months (individual, download code)", "B07BB8L9LT", "One player", "great", "Code is emailed and appears in Your Games & Software Library, so it works as a last-minute gift."),
  ("Nintendo Switch Online 12 months Family (download code)", "B07LB8G11Q", "Best value for a household", "great", "One membership for up to 8 Nintendo Accounts.")],
 f"a 12-month Nintendo Switch Online individual membership is {P('B07BB8L9LT')} on Amazon UK and the 12-month Family membership (up to 8 Nintendo Accounts) is {P('B07LB8G11Q')}. Both are download codes, so they arrive by email and can be redeemed on Christmas Day.",
 [("How much is Nintendo Switch Online in the UK?", f"On Amazon UK today: {P('B07BB8L9LT')} for 12 months (one account) and {P('B07LB8G11Q')} for the 12-month Family plan (checked {{{{checked}}}}). Our checks have them {R('B07BB8L9LT')} and {R('B07LB8G11Q')}."),
  ("Do I need Nintendo Switch Online for a Switch 2?", "Only for online play (Mario Kart World online, Splatoon, Fortnite needs no membership), cloud saves and the classic NES, SNES and Game Boy library. Offline and local multiplayer work without it."),
  ("Is the Family membership worth it?", f"Yes if two or more people in your home have their own Nintendo Account: {P('B07LB8G11Q')} covers up to 8 accounts, across different consoles too."),
  ("Can I give Nintendo Switch Online as a Christmas present?", "Yes. Amazon sends the download code by email shortly after you order and it also appears in Your Games & Software Library. Redeem it in the Nintendo eShop on the console or on Nintendo's website."),
  ("Does this include the Expansion Pack?", "No. These are the standard memberships. The Expansion Pack (N64, Mega Drive, Game Boy Advance and GameCube on Switch 2, plus some DLC) is a separate, dearer membership.")],
 [("Nintendo Switch 2 accessories", "nintendo-switch-2-accessories-uk"), ("Switch 2 controller deals", "nintendo-switch-2-controller-deals-uk"), ("Nintendo Switch 2 games deals", "nintendo-switch-2-games-deals-uk"), ("Nintendo Switch 2 console deals", "nintendo-switch-2-console-deals-uk")], tags=("gaming",))

# ---------- 2. Switch 2 controllers ----------
deals("nintendo-switch-2-controller-deals-uk", "Nintendo Switch 2 controller", "B0F3JR79YY",
 [("Nintendo Switch 2 Pro Controller", "B0F3JR79YY", "Best controller", "great", "Was £63 on 13 December; £54.99 since 14 December."),
  ("Nintendo Switch 2 Joy-Con 2 pair (Blue/Red)", "B0F3JM95S4", "Second player", "great", "A spare pair for two-player games; also works as a mouse in supported games."),
  ("Nintendo Switch Pro Controller (original)", "B01N4ND1T2", "Works on Switch 2 too", "good", "Has bounced between £63 and £73 this month, so the Switch 2 Pro is now cheaper."),
  ("Nintendo Switch 2 Carrying Case and Screen Protector", "B0F3JT1NT8", "Protect the console", "good", "Official case with a screen protector.")],
 f"the Nintendo Switch 2 Pro Controller is {P('B0F3JR79YY')} on Amazon UK and a pair of Joy-Con 2 is {P('B0F3JM95S4')}. The original Switch Pro Controller works on Switch 2 but costs more today ({P('B01N4ND1T2')}), so buy the Switch 2 version.",
 [("What is the cheapest Switch 2 controller in the UK today?", f"The Switch 2 Pro Controller and the Joy-Con 2 pair are both {P('B0F3JR79YY')} on Amazon UK (checked {{{{checked}}}}). Our daily checks have the Pro at {R('B0F3JR79YY')}."),
  ("Pro Controller or Joy-Con 2 for a second player?", "Joy-Con 2 if you want two extra players or mouse controls; the Pro Controller if one person plays long sessions on the TV. The Pro has bigger grips and longer battery life."),
  ("Do old Switch controllers work on Switch 2?", f"Yes: the original Pro Controller and original Joy-Con work on Switch 2 (original Joy-Con can't attach to the Switch 2 console). Today the original Pro is {P('B01N4ND1T2')}, more than the Switch 2 Pro."),
  ("Will Switch 2 controllers be cheaper on Boxing Day?", f"Possibly by a few pounds, but both dropped to {P('B0F3JR79YY')} on 14 December and have held there, so it's a fair price now."),
  ("Is a third-party controller worth it?", "Cheaper third-party pads exist, but many lack HD Rumble, amiibo support or wake-from-sleep. For the main controller, buy Nintendo's.")],
 [("Nintendo Switch 2 accessories", "nintendo-switch-2-accessories-uk"), ("Nintendo Switch Online deals", "nintendo-switch-online-deals-uk"), ("Nintendo Switch 2 games deals", "nintendo-switch-2-games-deals-uk"), ("gifts for gamers", "gifts-for-gamers-uk")], tags=("gaming",))

# ---------- 3. JBL Flip 7 ----------
deals("jbl-flip-7-deals-uk", "JBL Flip 7", "B0DXKMYW24",
 [("JBL Flip 7 (cheapest colour today)", "B0DXKMYW24", "Cheapest Flip 7", "great", "Colour varies by listing: check before you pay."),
  ("JBL Flip 7 (other colour listing)", "B0DXKMXPXW", "Other colour", "good", "£93 on every check since 13 December."),
  ("JBL Flip Essential 3", "B0GL3FXQ5B", "Cheaper JBL Flip", "good", "Cheaper JBL portable speaker; check the listing for its features.")],
 f"the JBL Flip 7 is {P('B0DXKMYW24')} on Amazon UK today for the cheapest colour; another listing is {P('B0DXKMXPXW')}. The cheaper JBL Flip Essential 3 is {P('B0GL3FXQ5B')}.",
 [("What is the cheapest JBL Flip 7 in the UK today?", f"{P('B0DXKMYW24')} on Amazon UK (checked {{{{checked}}}}). Prices differ by colour, so check the other listing ({P('B0DXKMXPXW')}) if you want a particular one."),
  ("JBL Flip 7 or Flip Essential 3?", f"The Flip 7 ({P('B0DXKMYW24')}) is JBL's current main Flip: IP68 dust and water-proof, with JBL's app and Auracast pairing. The Flip Essential 3 ({P('B0GL3FXQ5B')}) is the cheaper option if you just want a rugged Bluetooth speaker; check its listing for app support."),
  ("JBL Flip 7 or Charge 6?", "The Charge 6 is bigger, louder and works as a power bank; the Flip 7 is smaller and easier to carry. See our [Flip 7 vs Charge 6](/guides/jbl-flip-7-vs-charge-6-uk/) comparison."),
  ("Is the JBL Flip 7 waterproof?", "Yes, it's rated IP68 and JBL says it survives a drop onto concrete from about 1.5 metres."),
  ("Will the Flip 7 be cheaper in the Boxing Day sales?", "JBL speakers are often cut in the Boxing Day and January sales; open the price page from the card to see the lowest price we've tracked before you buy.")],
 [("JBL speaker deals", "jbl-speaker-deals-uk"), ("JBL Flip 7 vs Charge 6", "jbl-flip-7-vs-charge-6-uk"), ("Bluetooth speaker deals", "bluetooth-speaker-deals-uk"), ("JBL headphone deals", "jbl-headphones-deals-uk")], tags=("audio",))

# ---------- 4. Pokémon Mega Moonlit Tin (Amazon top toys 2026) ----------
deals("pokemon-mega-moonlit-tin-deals-uk", "Pokémon Mega Moonlit Tin", "B0GWK631XY",
 [("Pokémon TCG Mega Moonlit Tin: Mega Gengar ex", "B0GWK631XY", "Most wanted tin", "great", "4 booster packs and a foil promo card; on Amazon's top toys list for Christmas 2026."),
  ("Pokémon TCG Mega Moonlit Tin: Mega Clefable ex", "B0GWKCLH6G", "Same tin, different promo", "great", "Same contents, Mega Clefable ex promo.")],
 f"the Pokémon Mega Moonlit Tin is {P('B0GWK631XY')} on Amazon UK for Mega Gengar ex and {P('B0GWKCLH6G')} for Mega Clefable ex. Each has 4 booster packs and a foil promo card. Avoid marketplace listings at about £40 for the same tin.",
 [("How much is the Mega Moonlit Tin in the UK?", f"{P('B0GWK631XY')} on Amazon UK (checked {{{{checked}}}}). Our checks have the Gengar tin {R('B0GWK631XY')}."),
  ("What's in a Mega Moonlit Tin?", "Four Pokémon TCG booster packs and one foil promo card (Mega Gengar ex or Mega Clefable ex), in a collectable tin."),
  ("Why is the Gengar tin £40 on some listings?", "Those are marketplace sellers charging double. Amazon's own listing is about £20; if you see £40, look for the one sold or dispatched by Amazon."),
  ("Gengar or Clefable?", "Same contents and price. Gengar is the more popular Pokémon and is on Amazon's 2026 top toys list, so it tends to sell out first."),
  ("Is a tin better value than a booster bundle?", "A tin costs a little more per pack but you get the promo card and the tin. For the most packs per pound, see our [best Pokémon packs to buy](/guides/best-pokemon-packs-to-buy-uk/).")],
 [("Pokémon TCG deals", "pokemon-tcg-black-friday-deals-2026"), ("best Pokémon packs to buy", "best-pokemon-packs-to-buy-uk"), ("Pokémon Elite Trainer Box deals", "pokemon-elite-trainer-box-deals-uk"), ("Pokémon gifts", "pokemon-gifts-uk")], tags=("toys",))

# ---------- 5. Amazon Kids Tablet 8 (Amazon top toys 2026) ----------
deals("amazon-kids-tablet-8-deals-uk", "Amazon Kids Tablet 8", "B0FLB5ZSS2",
 [("Amazon Kids Tablet 8 (newest gen), ages 3+, PAW Patrol case", "B0FLB5ZSS2", "For ages 3 to 7", "great", "Kid-proof case with a stand; on Amazon's top toys list for Christmas 2026."),
  ("Amazon Kids Tablet 8 (newest gen), ages 6+, slim case", "B0FL9S3163", "For ages 6 and up", "great", "Slimmer case, older-looking design."),
  ("Amazon Kids Tablet 11 (newest gen), ages 6+", "B0F5FB22YS", "Bigger 11-inch screen", "good", "2.5K screen; better for films and reading.")],
 f"the Amazon Kids Tablet 8 (newest gen) is {P('B0FLB5ZSS2')} on Amazon UK in both the ages 3+ and ages 6+ versions; the bigger Kids Tablet 11 is {P('B0F5FB22YS')}. Each comes with a kid-proof case, a 2-year worry-free guarantee and a year of Amazon Kids+.",
 [("How much is the Amazon Kids Tablet 8 in the UK?", f"{P('B0FLB5ZSS2')} on Amazon UK (checked {{{{checked}}}}). Our checks have it {R('B0FLB5ZSS2')}."),
  ("Ages 3+ or ages 6+ version?", "Same tablet; the difference is the case and the default content. The 3+ case is chunkier with a handle-stand; the 6+ case is slimmer and less babyish."),
  ("Kids Tablet 8 or Kids Tablet 11?", f"The 11-inch ({P('B0F5FB22YS')}) has a sharper, bigger screen for films and reading. The 8-inch is lighter and cheaper, and plenty for games and apps."),
  ("Does the Amazon Kids Tablet come with a warranty?", "Yes: a 2-year worry-free guarantee, so if it breaks Amazon replaces it, plus 1 year of Amazon Kids+ content and parental controls."),
  ("Is the Kids Tablet cheaper than an iPad for kids?", "Yes, much cheaper, with a case and guarantee included. An iPad lasts longer and has more apps; see [iPad for kids](/guides/ipad-for-kids-uk/).")],
 [("Amazon kids tablet deals", "amazon-kids-tablet-deals-uk"), ("best tablet for kids", "best-tablet-for-kids-uk"), ("Amazon Alexa Tablet deals", "amazon-alexa-tablet-deals-uk"), ("iPad for kids", "ipad-for-kids-uk")], tags=("tech",))

# parents link to the new model pages
for parent, slug, text in [
    ("nintendo-switch-2-accessories-uk", "nintendo-switch-online-deals-uk", "Nintendo Switch Online deals"),
    ("nintendo-switch-2-accessories-uk", "nintendo-switch-2-controller-deals-uk", "Switch 2 controller deals"),
    ("nintendo-switch-2-games-deals-uk", "nintendo-switch-online-deals-uk", "Nintendo Switch Online deals"),
    ("nintendo-switch-2-console-deals-uk", "nintendo-switch-2-controller-deals-uk", "Switch 2 controller deals"),
    ("nintendo-switch-2-black-friday-deals-2026", "nintendo-switch-2-controller-deals-uk", "Switch 2 controller deals"),
    ("nintendo-switch-2-black-friday-deals-2026", "nintendo-switch-online-deals-uk", "Nintendo Switch Online deals"),
    ("gifts-for-gamers-uk", "nintendo-switch-2-controller-deals-uk", "Switch 2 controller deals"),
    ("jbl-speaker-deals-uk", "jbl-flip-7-deals-uk", "JBL Flip 7 deals"),
    ("jbl-flip-7-vs-charge-6-uk", "jbl-flip-7-deals-uk", "JBL Flip 7 deals"),
    ("bluetooth-speaker-deals-uk", "jbl-flip-7-deals-uk", "JBL Flip 7 deals"),
    ("pokemon-tcg-black-friday-deals-2026", "pokemon-mega-moonlit-tin-deals-uk", "Mega Moonlit Tin deals"),
    ("best-pokemon-packs-to-buy-uk", "pokemon-mega-moonlit-tin-deals-uk", "Mega Moonlit Tin deals"),
    ("pokemon-gifts-uk", "pokemon-mega-moonlit-tin-deals-uk", "Mega Moonlit Tin deals"),
    ("boxing-day-pokemon-deals-uk", "pokemon-mega-moonlit-tin-deals-uk", "Mega Moonlit Tin deals"),
    ("amazon-kids-tablet-deals-uk", "amazon-kids-tablet-8-deals-uk", "Amazon Kids Tablet 8 deals"),
    ("best-tablet-for-kids-uk", "amazon-kids-tablet-8-deals-uk", "Amazon Kids Tablet 8 deals"),
    ("ipad-for-kids-uk", "amazon-kids-tablet-8-deals-uk", "Amazon Kids Tablet 8 deals"),
]: link(parent, slug, text)

def cards(picks): return [{"name": n, "retailer": "Amazon", "price": price(a), "url": A(a), "verdict": v, "verdictLevel": l, "note": f"{note} {NOTE}"} for (n, a, v, l, note) in picks]
def keep_see(b):
    i = b.find("See also:"); return b[i:] if i >= 0 else ""

# ---------- lander refresh 1: AirPods (#3 ChatGPT lander; slug never changes) ----------
s = "airpods-black-friday-deals-2026"; p = load(s); tail = keep_see(p["body"])
picks = [("Apple AirPods 5", "B0HJB781TY", "Best value AirPods", "great", "£109 on our 17-19 December checks (briefly £133.98 on 14-16 December); about £10 under Apple's own price. Noise cancelling, open fit, newest standard model."),
         ("Apple AirPods Pro 3", "B0FQF32239", "Best AirPods", "great", "£179 every day since 15 December, £40 under Apple's £219. Strongest noise cancelling, in-ear seal and hearing-health features."),
         ("Apple AirPods 5 with wireless charging case", "B0HJB8ZJT5", "If you charge wirelessly", "good", "Went up to £129 today after £99 on 16-17 December; the standard AirPods 5 is the better buy at the moment."),
         ("Beats Solo Buds", "B0D3JHB24Q", "Under £50", "good", "Beats is owned by Apple: quick iPhone pairing, no noise cancelling. £45 on every check this month."),
         ("Soundcore by Anker P20i earbuds", "B0BTYCRJSS", "Stocking filler", "good", "Decent wireless earbuds for about £15."),
         ("Beats Powerbeats Pro 2", "B0DT4W6GGL", "For the gym", "good", "Ear hooks, heart-rate sensor and noise cancelling."),
         ("Apple AirPods Max 2", "B0GSS2Q1HR", "Over-ear", "wait", "£489.99 on every check since 12 December: full price, so wait for a sale unless it has to be a present now.")]
p["deals"] = cards(picks)
p["title"] = "AirPods deals UK: AirPods 5 {{d:0}}, Pro 3 {{d:1}} today"
p["seoTitle"] = "AirPods Deals UK: AirPods 5 {{d:0}}, Pro 3 {{d:1}} (Checked Today)"
p["description"] = "AirPods deals on Amazon UK, checked {{checked}}: AirPods 5 {{d:0}}, AirPods Pro 3 {{d:1}}, wireless case {{d:2}}, Max 2 {{d:6}}, plus alternatives from {{d:4}}."
p["intro"] = ("**Short answer (checked {{checked}}): the best AirPods deal on Amazon UK is the AirPods 5 at {{d:0}}, and the AirPods Pro 3 are {{d:1}}, £40 under Apple's £219 and the same price every day since 15 December.** "
              "Buy the Pro 3 for commutes, flights and the gym; the AirPods 5 are the better value for everyone else. Skip the AirPods 5 with wireless case today: it rose to {{d:2}} after £99 earlier this week.\n\n"
              "Amazon prices on each card refresh every morning. Amazon shows the delivery date on each product page before you pay.")
p["updated"] = "2026-12-19"; p["tags"] = ["deals", "audio", "apple"]
p["body"] = ("## Which AirPods should I buy?\n\n"
 "- **Most people:** AirPods 5, {{d:0}}. Noise cancelling, open fit, newest model.\n"
 "- **Commuters, flyers and the gym:** AirPods Pro 3, {{d:1}}. Much stronger noise cancelling with silicone tips.\n"
 "- **Under £50:** Beats Solo Buds, {{d:3}} (Apple-owned, fast iPhone pairing).\n"
 "- **Over-ear:** AirPods Max 2, {{d:6}}, but that's full price.\n\n"
 "## What each AirPods model has cost on Amazon\n\nFrom our own daily checks:\n\n"
 + "\n".join(f"- **{n}:** {R(a)}." for (n, a, v, l, note) in picks) +
 "\n\n## AirPods prices to aim for\n\n"
 "- **AirPods 5:** £105–£110 is a fair price (Apple charges £119). Under £100 would be a genuine deal.\n"
 "- **AirPods Pro 3:** £155.98 was the Black Friday low. £175–£179 is a good price; Apple charges £219.\n"
 "- **AirPods 5 with wireless case:** worth it at about £99–£109, not at £129+.\n"
 "- **AirPods Max 2:** £489.99 is full price.\n\n"
 "### What are the best AirPods deals in the UK right now?\n\nThe AirPods 5 at {{d:0}} and the AirPods Pro 3 at {{d:1}} on Amazon UK (checked {{checked}}). Both are below Apple's own prices.\n\n"
 "### Are AirPods cheaper on Amazon than at Apple?\n\nYes, usually. Today Amazon has the Pro 3 at {{d:1}} against Apple's £219, and the AirPods 5 at {{d:0}} against £119. Buy the listing sold or dispatched by Amazon for easy returns and a UK warranty.\n\n"
 "### Will AirPods be cheaper in the Boxing Day sales?\n\nPossibly by £10–£25. This month the Pro 3 have moved between £175 and £189 and the AirPods 5 between £106.82 and £133.98, so if today's price is near the bottom of the range on the price page, it's a fair buy now.\n\n"
 "### AirPods 5 or AirPods Pro 3: which should I buy?\n\nAirPods 5 sit loosely in the ear and suit most people. Pro 3 seal the ear, block far more noise and add hearing-health features. Both work best with an iPhone.\n\n"
 "### Are cheap AirPods on Amazon fake?\n\nFakes turn up from marketplace sellers. Buy from the listing sold or dispatched by Amazon and treat any \"Pro 3\" for well under £150 as suspect.\n\n"
 "### Do AirPods work with Android?\n\nThey connect over Bluetooth to any phone, but you lose one-tap pairing, automatic switching and most settings. For Android, see our [wireless earbuds deals](/guides/wireless-earbuds-deals-uk/).\n\n" + tail)
save(s, p)

# ---------- lander refresh 2: Fire TV Stick (#10 ChatGPT lander; slug never changes) ----------
s = "fire-tv-stick-deals-uk"; p = load(s); tail = keep_see(p["body"])
picks = [("Amazon Fire TV Stick 4K Select", "B0CN41YQKQ", "Best value", "great", "£21.99 on every check since 12 December: the lowest we've tracked."),
         ("Amazon Fire TV Stick 4K Max (newest gen)", "B0CW4BT33G", "Fastest, now cut", "great", "Down to £59.99 on 19 December after £99.99 every day from 12 to 18 December."),
         ("Amazon Fire TV Stick HD (newest gen)", "B0DJGCX6Q2", "Cheapest", "good", "Fine for an older HD TV, but the 4K Select is only £2 more."),
         ("Amazon Fire TV Stick 4K Plus", "B0F7ZFCZNL", "For Dolby Vision TVs", "good", "Adds Dolby Vision, Atmos and Wi-Fi 6."),
         ("Amazon Fire TV Soundbar", "B0CWVZRMCX", "Better sound", "great", "£119.99 until 13 December, £64.99 since."),
         ("Amazon Fire TV Cube (newest gen)", "B09BZVGR73", "Hands-free, most powerful", "good", "Built-in Alexa speaker and HDMI input for a TV box.")]
p["deals"] = cards(picks)
p["title"] = "Fire TV Stick deals UK: today's prices for 4K Select, 4K Max, HD and 4K Plus"
p["seoTitle"] = "Fire TV Stick Deals UK: 4K {{p:B0CN41YQKQ}}, 4K Max {{p:B0CW4BT33G}} Today"
p["description"] = "Fire TV Stick deals on Amazon UK, checked {{checked}}: 4K Select {{p:B0CN41YQKQ}}, 4K Max {{p:B0CW4BT33G}}, HD {{p:B0DJGCX6Q2}}, 4K Plus {{p:B0F7ZFCZNL}}, plus the Fire TV Soundbar and Cube."
p["intro"] = ("**Short answer (checked {{checked}}): for most TVs buy the Fire TV Stick 4K Select at {{p:B0CN41YQKQ}}. The big change today is the Fire TV Stick 4K Max, cut to {{p:B0CW4BT33G}} on 19 December after £99.99 all last week. "
              "The HD stick is {{p:B0DJGCX6Q2}}, the 4K Plus {{p:B0F7ZFCZNL}} and the Fire TV Soundbar {{p:B0CWVZRMCX}}.**\n\nAmazon prices on each card refresh every morning.")
p["updated"] = "2026-12-19"; p["tags"] = ["amazon-devices", "streaming", "deals"]
p["body"] = ("## Which Fire TV Stick to buy\n\n"
 "- **Most people:** Fire TV Stick 4K Select ({{p:B0CN41YQKQ}}).\n- **Fastest, big living-room TV:** Fire TV Stick 4K Max ({{p:B0CW4BT33G}}).\n- **Older HD TV:** Fire TV Stick HD ({{p:B0DJGCX6Q2}}), or the 4K Select for about £2 more.\n- **Dolby Vision TV:** Fire TV Stick 4K Plus ({{p:B0F7ZFCZNL}}).\n- **Weak TV speakers:** add the Fire TV Soundbar ({{p:B0CWVZRMCX}}).\n\n"
 "## What each has cost on Amazon\n\nFrom our own daily checks:\n\n" + "\n".join(f"- **{n}:** {R(a)}." for (n, a, v, l, note) in picks) +
 "\n\n## What you can watch\n\nAll the sticks play Netflix, Prime Video, Disney+, BBC iPlayer, ITVX, Channel 4 and YouTube, and come with an Alexa voice remote. You need a TV licence to watch live TV on any service or anything on iPlayer; paid services need their own subscription.\n\n"
 "### What is the cheapest Fire TV Stick in the UK right now?\n\nThe Fire TV Stick HD at {{p:B0DJGCX6Q2}}, but the 4K Select at {{p:B0CN41YQKQ}} is the better buy for only a little more and works on HD TVs too (checked {{checked}}).\n\n"
 "### Is the Fire TV Stick 4K Max worth it?\n\nAt {{p:B0CW4BT33G}} it's much closer to the 4K Select than it was at £99.99. It has quicker menus and Wi-Fi 6E, so it's worth it for a large 4K TV and fast broadband. For a bedroom TV the 4K Select is enough.\n\n"
 "### Fire TV Stick 4K Select or 4K Plus?\n\nThe 4K Plus ({{p:B0F7ZFCZNL}}) adds Dolby Vision, Dolby Atmos and Wi-Fi 6. Only pay extra if your TV supports Dolby Vision.\n\n"
 "### Will Fire TV Sticks be cheaper on Boxing Day?\n\nThe 4K Select is already at the lowest price we've tracked ({{range:B0CN41YQKQ}}), so it's unlikely to fall much further. The 4K Max has only just been cut, so check its price page before you buy.\n\n"
 "### Is a Fire TV Stick a good last-minute present?\n\nYes. It plugs into any TV with a spare HDMI socket and takes about ten minutes to set up on home Wi-Fi. Amazon shows the delivery date on the product page before you pay.\n\n"
 "### Which Fire TV Stick works on an older TV?\n\nAny of them, as long as the TV has HDMI. The 4K sticks simply play in HD on an HD TV.\n\n" + tail)
save(s, p)
print("new:", NEW, "links:", LINKS)
