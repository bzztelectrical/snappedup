# 21 Dec 2026 evening growth run: 9 model-level "<model> deals UK" pages the family generator can't group,
# plus refreshes of 2 ChatGPT landers. Prices: data/amz-prices.json dated 20-21 Dec only.
import json, re
D = json.load(open("data/amz-prices.json"))
BY = {}
for v in D.values():
    a = v.get("asin")
    if a and (a not in BY or v["at"] > BY[a]["at"]): BY[a] = v
def price(a):
    v = BY[a]; assert v["at"][:10] >= "2026-12-20", (a, v["at"]); assert not re.search(r"renewed|refurb|\(Re", v["title"], re.I), a
    return v["p"]
NOTE = "Amazon price refreshed every morning."
A = lambda a: f"https://www.amazon.co.uk/dp/{a}"
P = lambda a: "{{p:" + a + "}}"
NEW = []
def page(slug, title, seo, desc, short, picks, faqs, see, tags, extra=""):
    ds = [{"name": n, "retailer": "Amazon", "price": price(a), "url": A(a), "verdict": v, "verdictLevel": l, "note": f"{note} {NOTE}"} for (n, a, v, l, note) in picks]
    buy = [f"**{v}:** {n} ({P(a)})." for (n, a, v, l, note) in picks]
    body = "## Which to buy\n\n" + "\n".join(f"- {b}" for b in buy) + "\n\n" + "\n\n".join(f"### {q}\n\n{a}" for q, a in faqs) + (f"\n\n{extra}" if extra else "") + "\n\nSee also: " + ", ".join(f"[{t}](/guides/{s}/)" for t, s in see) + "."
    p = {"type": "guide", "date": "2026-12-21", "updated": "2026-12-21", "slug": slug, "tags": list(tags), "title": title, "seoTitle": seo, "description": desc,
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

GAME = ("gaming",)
HOME = ("home",)
TOYS = ("kids",)

# ---------- 1. Nintendo Switch 2 Pro Controller ----------
deals("nintendo-switch-2-pro-controller-deals-uk", "Nintendo Switch 2 Pro Controller", "B0F3JR79YY",
 [("Nintendo Switch 2 Pro Controller", "B0F3JR79YY", "Best for Switch 2", "great", "Official Switch 2 pad: GL/GR back buttons, headphone jack, wakes the console."),
  ("Nintendo Switch 2 Joy-Con Pair (Blue/Red)", "B0F3JM95S4", "Second player on Joy-Con", "good", "Official Joy-Con 2 pair with mouse controls."),
  ("Nintendo Switch Pro Controller (original)", "B01N4ND1T2", "Older model", "good", "Works on Switch 2, but lacks the new back buttons and can't wake the console.")],
 f"the Nintendo Switch 2 Pro Controller is {P('B0F3JR79YY')} on Amazon UK today, below Nintendo's £74.99. The older Switch Pro Controller costs more right now ({P('B01N4ND1T2')}), so buy the Switch 2 version.",
 [("How much is the Switch 2 Pro Controller in the UK?", f"{P('B0F3JR79YY')} on Amazon UK (checked {{{{checked}}}}). Our daily checks: {R('B0F3JR79YY')}."),
  ("Is the Switch 2 Pro Controller worth it?", "Yes if you play long sessions docked on the TV: it's far more comfortable than Joy-Con, has two extra back buttons you can map, a 3.5mm headphone jack and around 40 hours of battery."),
  ("Does the old Switch Pro Controller work on Switch 2?", f"Yes, but it can't wake the console and has no GL/GR buttons or headphone jack. Today it's {P('B01N4ND1T2')}, more than the new one, so there's no reason to buy it for a Switch 2."),
  ("Pro Controller or a second pair of Joy-Con?", f"For one main player on the TV, the Pro Controller. For two players or games that use mouse controls, the Joy-Con 2 pair ({P('B0F3JM95S4')}).")],
 [("Nintendo Switch 2 controller deals", "nintendo-switch-2-controller-deals-uk"), ("Switch 2 accessories", "nintendo-switch-2-accessories-uk"), ("Mario Kart World deals", "mario-kart-world-deals-uk"), ("Switch 2 console deals", "nintendo-switch-2-console-deals-uk")], tags=GAME)

# ---------- 2. Ghost of Yōtei ----------
deals("ghost-of-yotei-deals-uk", "Ghost of Yōtei", "B0F6YX4DJS",
 [("Ghost of Yōtei (PS5, UK edition)", "B0F6YX4DJS", "Best price", "great", "The standard PS5 disc. We skip the English/Arabic import box."),
  ("Astro Bot (PS5)", "B0D67G5Y6T", "Family-friendly alternative", "good", "PEGI 7 platformer for younger players.")],
 f"Ghost of Yōtei for PS5 is {P('B0F6YX4DJS')} on Amazon UK today. We leave out the English/Arabic import box, which costs more.",
 [("How much is Ghost of Yōtei in the UK?", f"{P('B0F6YX4DJS')} on Amazon UK (checked {{{{checked}}}}). Our daily checks: {R('B0F6YX4DJS')}."),
  ("Is Ghost of Yōtei worth it?", "Yes if you liked Ghost of Tsushima or enjoy open-world adventures: a new hero, Atsu, a beautiful 1600s Hokkaido to explore and sharp sword combat. It's a single-player game with a long story."),
  ("Do I need to play Ghost of Tsushima first?", "No. Ghost of Yōtei has a new story and a new main character set 300 years later."),
  ("Is Ghost of Yōtei suitable for kids?", "It's rated PEGI 18 for strong violence, so it isn't one for children. For a younger player, Astro Bot is the PS5's best family game."),
  ("Will Ghost of Yōtei be cheaper in the January sales?", f"PlayStation first-party games usually see their biggest cuts in PlayStation's own sales. The price page shows the lowest price we've tracked ({R('B0F6YX4DJS')}).")],
 [("PS5 games deals", "ps5-games-deals-uk"), ("Astro Bot deals", "astro-bot-deals-uk"), ("PS5 deals", "ps5-black-friday-deals-2026"), ("gifts for gamers", "gifts-for-gamers-uk")], tags=GAME)

# ---------- 3. Donkey Kong Bananza ----------
deals("donkey-kong-bananza-deals-uk", "Donkey Kong Bananza", "B0F3NVWM37",
 [("Donkey Kong Bananza (Switch 2)", "B0F3NVWM37", "Best price", "great", "Switch 2 exclusive, boxed game card."),
  ("LEGO Super Mario Donkey Kong Arcade 72051", "B0GGSCN1Q1", "For LEGO fans", "good", "Display set for adult builders.")],
 f"Donkey Kong Bananza for Nintendo Switch 2 is {P('B0F3NVWM37')} on Amazon UK today, below its £66.99 launch price. Fans of the game can also get the LEGO Donkey Kong Arcade set at {P('B0GGSCN1Q1')}.",
 [("How much is Donkey Kong Bananza in the UK?", f"{P('B0F3NVWM37')} on Amazon UK (checked {{{{checked}}}}). Our daily checks: {R('B0F3NVWM37')}."),
  ("Is Donkey Kong Bananza worth it?", "Yes: it's one of the Switch 2's best games, a 3D platformer where you smash through almost everything, from the team behind Super Mario Odyssey. It has a two-player mode for families."),
  ("Does Donkey Kong Bananza work on the original Switch?", "No, it's a Nintendo Switch 2 exclusive."),
  ("Is Donkey Kong Bananza good for kids?", "Yes, it's rated PEGI 7, and a second player can join with a Joy-Con to help.")],
 [("Nintendo Switch 2 games deals", "nintendo-switch-2-games-deals-uk"), ("Mario Kart World deals", "mario-kart-world-deals-uk"), ("Super Mario gifts", "super-mario-gifts-uk"), ("LEGO Super Mario deals", "lego-super-mario-deals-uk")], tags=GAME)

# ---------- 4. Super Mario Party Jamboree Switch 2 Edition ----------
deals("super-mario-party-jamboree-deals-uk", "Super Mario Party Jamboree", "B0F3NKCYC4",
 [("Super Mario Party Jamboree – Nintendo Switch 2 Edition + Jamboree TV", "B0F3NKCYC4", "Best party game", "great", "Switch 2 Edition with camera and mic party modes."),
  ("Mario Kart World (Switch 2)", "B0F3ND1QBB", "Other family must-have", "good", "The Switch 2's other big family game.")],
 f"Super Mario Party Jamboree – Nintendo Switch 2 Edition + Jamboree TV is {P('B0F3NKCYC4')} on Amazon UK today. For a second family game, Mario Kart World is {P('B0F3ND1QBB')}.",
 [("How much is Super Mario Party Jamboree on Switch 2?", f"{P('B0F3NKCYC4')} for the Nintendo Switch 2 Edition on Amazon UK (checked {{{{checked}}}}). Our daily checks: {R('B0F3NKCYC4')}."),
  ("Is Mario Party Jamboree worth it?", "Yes for families and parties: more than 110 minigames and seven boards for up to four players on one console, and the Switch 2 Edition adds Jamboree TV modes that use the camera and microphone."),
  ("Does it work on the original Switch?", "The Switch 2 Edition needs a Switch 2. The original Super Mario Party Jamboree plays on Switch and Switch 2."),
  ("How many controllers do I need for Mario Party?", "One Joy-Con per player works, so a Switch 2 with its two Joy-Con covers two players. For four, add a Joy-Con pair or a Pro Controller.")],
 [("Nintendo Switch 2 games deals", "nintendo-switch-2-games-deals-uk"), ("Switch 2 Pro Controller deals", "nintendo-switch-2-pro-controller-deals-uk"), ("Mario Kart World deals", "mario-kart-world-deals-uk"), ("Super Mario Switch games deals", "super-mario-switch-games-deals-uk")], tags=GAME)

# ---------- 5. Kirby Air Riders ----------
deals("kirby-air-riders-deals-uk", "Kirby Air Riders", "B0G3YJSGCX",
 [("Kirby Air Riders (Switch 2, download code)", "B0G3YJSGCX", "Instant download", "great", "Code by email: works on Christmas morning."),
  ("Mario Kart World (Switch 2, download code)", "B0F9C71XMY", "Racing alternative", "good", "The Switch 2's biggest racing game.")],
 f"Kirby Air Riders for Nintendo Switch 2 is {P('B0G3YJSGCX')} on Amazon UK as a download code today, so it can be redeemed on Christmas Day. Mario Kart World's download code is {P('B0F9C71XMY')}.",
 [("How much is Kirby Air Riders in the UK?", f"{P('B0G3YJSGCX')} for the download code on Amazon UK (checked {{{{checked}}}}). Our daily checks: {R('B0G3YJSGCX')}."),
  ("Is Kirby Air Riders worth it?", "For fans of quick, chaotic racing with friends, yes: one-button-friendly controls that suit younger players and the City Trial mode from the GameCube original."),
  ("Kirby Air Riders or Mario Kart World?", "Mario Kart World if you only buy one racer: more tracks, 24-player races and bigger online play. Kirby Air Riders is simpler to pick up and a good second game."),
  ("Does Kirby Air Riders work on the original Switch?", "No, it's a Nintendo Switch 2 exclusive.")],
 [("Nintendo Switch 2 games deals", "nintendo-switch-2-games-deals-uk"), ("Mario Kart World deals", "mario-kart-world-deals-uk"), ("digital Christmas gifts", "digital-christmas-gifts-uk"), ("gifts for gamers", "gifts-for-gamers-uk")], tags=GAME)

# ---------- 6. Ninja Dual Zone air fryers ----------
deals("ninja-dual-zone-air-fryer-deals-uk", "Ninja Dual Zone air fryer", "B08CN3G4N9",
 [("Ninja Foodi Dual Zone 7.6L (AF300UK)", "B08CN3G4N9", "Best for most homes", "great", "Two 3.8L drawers with Sync and Match."),
  ("Ninja Foodi MAX Dual Zone 9.5L (AF400UK)", "B09BZR9JFG", "Bigger family", "good", "Two 4.75L drawers: a whole chicken fits in one."),
  ("Ninja Foodi FlexDrawer 10.4L (AF500UK)", "B0C9JD2B4D", "Most flexible", "good", "One big drawer that splits into two zones with a divider.")],
 f"the Ninja Foodi Dual Zone 7.6L (AF300UK) is {P('B08CN3G4N9')} on Amazon UK today. The bigger 9.5L MAX (AF400UK) is {P('B09BZR9JFG')} and the 10.4L FlexDrawer (AF500UK) is {P('B0C9JD2B4D')}.",
 [("What is the best Ninja Dual Zone deal today?", f"Check the price difference: AF300UK {P('B08CN3G4N9')}, AF500UK FlexDrawer {P('B0C9JD2B4D')} and AF400UK MAX {P('B09BZR9JFG')} on Amazon UK (checked {{{{checked}}}}). When the FlexDrawer is about the same price as the AF300, it's the better buy."),
  ("Which Ninja Dual Zone should I buy?", "AF300UK for one to four people; AF400UK MAX for families of four or more or for whole chickens; AF500UK FlexDrawer if you want one big drawer for large joints that can still split into two zones."),
  ("Is the Ninja Dual Zone worth it?", "Yes: two independent drawers mean a main and a side finish at the same time, and it costs far less to run than an electric oven for small meals."),
  ("Will Ninja air fryers be cheaper on Boxing Day?", f"Ninja usually cuts prices in the Boxing Day and January sales. Our daily checks for the AF300UK: {R('B08CN3G4N9')}.")],
 [("Ninja air fryer deals", "ninja-air-fryer-deals-uk"), ("air fryer deals", "air-fryer-deals-uk"), ("Ninja Double Stack deals", "ninja-double-stack-deals-uk"), ("Boxing Day air fryer deals", "boxing-day-air-fryer-deals-uk")], tags=HOME)

# ---------- 7. Shark PowerDetect ----------
deals("shark-powerdetect-deals-uk", "Shark PowerDetect", "B0GNSQTYHY",
 [("Shark PowerDetect Speed Clean and Empty Cordless Pet Pro (IA3241UKT)", "B0GNSQTYHY", "Cordless stick", "great", "Self-emptying dock, anti hair-wrap, senses dirt and boosts suction."),
  ("Shark PowerDetect Robot Vacuum and Mop (3D LiDAR)", "B0DDCW3F29", "Robot vacuum and mop", "good", "60-day self-emptying base, LiDAR mapping.")],
 f"the Shark PowerDetect cordless Pet Pro with self-emptying dock is {P('B0GNSQTYHY')} on Amazon UK today, and the PowerDetect robot vacuum and mop is {P('B0DDCW3F29')}.",
 [("How much is the Shark PowerDetect in the UK?", f"The cordless stick is {P('B0GNSQTYHY')} and the robot vacuum and mop {P('B0DDCW3F29')} on Amazon UK (checked {{{{checked}}}})."),
  ("Is the Shark PowerDetect worth it?", "Yes if you have pets or carpets: it senses dirt, hair and edges and raises suction automatically, the brush roll doesn't tangle with hair, and the dock empties the bin for you."),
  ("Shark PowerDetect or Dyson V15?", "The Dyson has a laser to show fine dust and stronger suction on paper; the Shark costs less and empties itself into its dock. See our Shark vs Dyson guide."),
  ("Will Shark vacuums be cheaper in the January sales?", f"Shark usually cuts prices at Boxing Day and in January. Our daily checks for the cordless model: {R('B0GNSQTYHY')}.")],
 [("Shark cordless vacuum deals", "shark-cordless-vacuum-deals-uk"), ("Shark vs Dyson", "shark-vs-dyson-cordless"), ("robot vacuum deals", "robot-vacuum-deals-uk"), ("Shark deals", "shark-black-friday-deals-2026")], tags=HOME)

# ---------- 8. Magna-Tiles ----------
deals("magna-tiles-deals-uk", "Magna-Tiles", "B000CBSNKQ",
 [("MAGNA-TILES Classic 32-Piece Set", "B000CBSNKQ", "Starter set", "great", "The original magnetic tiles, ages 3+."),
  ("Magna-Tiles Classic 100-Piece Set", "B000CBSNRY", "Best value per tile", "good", "Enough tiles for two or three children to build together.")],
 f"the Magna-Tiles Classic 32-piece set is {P('B000CBSNKQ')} on Amazon UK today and the 100-piece set is {P('B000CBSNRY')}.",
 [("How much are Magna-Tiles in the UK?", f"32-piece {P('B000CBSNKQ')}, 100-piece {P('B000CBSNRY')} on Amazon UK (checked {{{{checked}}}}). Our daily checks on the 100-piece: {R('B000CBSNRY')}."),
  ("Are Magna-Tiles worth the money?", "Yes: they're one of the few toys children keep coming back to from age 3 to 8 or more, they're very tough, and every set works with the others."),
  ("Which Magna-Tiles set should I buy?", "32 pieces is plenty for one young child to try them; buy the 100-piece if siblings will share or you want bigger builds."),
  ("Are cheap magnetic tiles as good as Magna-Tiles?", "Cheaper brands work, but the magnets are often weaker and the plastic thinner. Magna-Tiles use rivets that keep the magnets sealed in.")],
 [("trending toys 2026", "trending-toys-christmas-2026-uk"), ("gifts for 4 year olds", "best-gifts-for-4-year-olds-2026"), ("toys for 3 year olds", "best-toys-for-3-year-olds-2026"), ("wooden toys", "wooden-toys-christmas-2026-uk")], tags=TOYS)

# ---------- 9. Samsung Galaxy S25 FE ----------
deals("samsung-galaxy-s25-fe-deals-uk", "Samsung Galaxy S25 FE", "B0G1425KST",
 [("Samsung Galaxy S25 FE 256GB", "B0G1425KST", "Best price", "great", "UK SIM-free model, 6.7-inch display, seven years of updates.")],
 f"the Samsung Galaxy S25 FE 256GB is {P('B0G1425KST')} on Amazon UK today, SIM-free. We skip US-import listings of the S25 that cost more.",
 [("How much is the Galaxy S25 FE in the UK?", f"{P('B0G1425KST')} for the 256GB on Amazon UK (checked {{{{checked}}}}). Our daily checks: {R('B0G1425KST')}."),
  ("Is the Galaxy S25 FE worth it?", "Yes for most people who want a big-screen Samsung without paying flagship prices: a 6.7-inch 120Hz screen, a capable triple camera, Galaxy AI features and seven years of software updates."),
  ("Galaxy S25 FE or Google Pixel?", "The S25 FE has a bigger screen and a 3x telephoto; Pixels have cleaner software and stronger point-and-shoot photos. Compare today's prices on our Google Pixel page."),
  ("Should I buy SIM-free or on contract?", "SIM-free plus a cheap SIM-only plan usually costs less over two years than a contract phone. Add up 24 months of the contract before you decide.")],
 [("Samsung Galaxy S26 deals", "samsung-galaxy-s26-deals-uk"), ("Google Pixel deals", "google-pixel-deals-uk"), ("Samsung Galaxy Watch deals", "samsung-galaxy-watch-deals-uk"), ("Samsung Galaxy Tab deals", "samsung-galaxy-tab-deals-uk")])

for parent, slug, text in [
 ("nintendo-switch-2-controller-deals-uk", "nintendo-switch-2-pro-controller-deals-uk", "Switch 2 Pro Controller deals"),
 ("nintendo-switch-2-accessories-uk", "nintendo-switch-2-pro-controller-deals-uk", "Switch 2 Pro Controller deals"),
 ("new-nintendo-switch-2-what-to-do-first-uk", "nintendo-switch-2-pro-controller-deals-uk", "Switch 2 Pro Controller deals"),
 ("ps5-games-deals-uk", "ghost-of-yotei-deals-uk", "Ghost of Yōtei deals"),
 ("astro-bot-deals-uk", "ghost-of-yotei-deals-uk", "Ghost of Yōtei deals"),
 ("ps5-black-friday-deals-2026", "ghost-of-yotei-deals-uk", "Ghost of Yōtei deals"),
 ("nintendo-switch-2-games-deals-uk", "donkey-kong-bananza-deals-uk", "Donkey Kong Bananza deals"),
 ("mario-kart-world-deals-uk", "donkey-kong-bananza-deals-uk", "Donkey Kong Bananza deals"),
 ("nintendo-switch-2-games-deals-uk", "super-mario-party-jamboree-deals-uk", "Super Mario Party Jamboree deals"),
 ("super-mario-switch-games-deals-uk", "super-mario-party-jamboree-deals-uk", "Super Mario Party Jamboree deals"),
 ("nintendo-switch-2-games-deals-uk", "kirby-air-riders-deals-uk", "Kirby Air Riders deals"),
 ("digital-christmas-gifts-uk", "kirby-air-riders-deals-uk", "Kirby Air Riders deals"),
 ("ninja-air-fryer-deals-uk", "ninja-dual-zone-air-fryer-deals-uk", "Ninja Dual Zone deals"),
 ("air-fryer-deals-uk", "ninja-dual-zone-air-fryer-deals-uk", "Ninja Dual Zone deals"),
 ("boxing-day-air-fryer-deals-uk", "ninja-dual-zone-air-fryer-deals-uk", "Ninja Dual Zone deals"),
 ("ninja-black-friday-deals-2026", "ninja-dual-zone-air-fryer-deals-uk", "Ninja Dual Zone deals"),
 ("shark-cordless-vacuum-deals-uk", "shark-powerdetect-deals-uk", "Shark PowerDetect deals"),
 ("robot-vacuum-deals-uk", "shark-powerdetect-deals-uk", "Shark PowerDetect deals"),
 ("shark-black-friday-deals-2026", "shark-powerdetect-deals-uk", "Shark PowerDetect deals"),
 ("trending-toys-christmas-2026-uk", "magna-tiles-deals-uk", "Magna-Tiles deals"),
 ("best-gifts-for-4-year-olds-2026", "magna-tiles-deals-uk", "Magna-Tiles deals"),
 ("best-toys-for-3-year-olds-2026", "magna-tiles-deals-uk", "Magna-Tiles deals"),
 ("samsung-galaxy-s26-deals-uk", "samsung-galaxy-s25-fe-deals-uk", "Galaxy S25 FE deals"),
 ("google-pixel-deals-uk", "samsung-galaxy-s25-fe-deals-uk", "Galaxy S25 FE deals"),
]:
    try: link(parent, slug, text)
    except FileNotFoundError: print("no parent", parent)
print("new:", NEW, "links:", LINKS)

# ---------- ChatGPT queue refreshes (slugs and Test A/control titles unchanged) ----------
# apple-watch-deals-uk (#2 lander, Test A control: seoTitle untouched). Series 11 42mm went back up to £319 today, so the
# old short answer ("down from £319") was wrong; the 46mm (£280.33 on 20 Dec) is now cheaper than the 42mm.
for a in ["B0FQFNPWC8", "B0HJ9VKGVW", "B0HJBN5H87", "B0FQFM22W2", "B0HJBD17FW", "B0HJBHN45P", "B0HJBB82TZ"]: price(a)
p = load("apple-watch-deals-uk")
for d in p["deals"]:
    a = d["url"].split("/dp/")[-1].split("?")[0]; d["price"] = price(a)
p["deals"].sort(key=lambda d: (0 if "B0FQFM22W2" in d["url"] else 1))
p["intro"] = ("**Short answer (checked {{checked}}): the best Apple Watch deal on Amazon UK today is the Series 11 46mm at {{p:B0FQFM22W2}}, which is now cheaper than the smaller 42mm ({{p:B0FQFNPWC8}}, back up from £269 last week). "
              "The cheapest Apple Watch is the SE 3 40mm at {{p:B0HJ9VKGVW}}, and the new Series 12 starts at {{p:B0HJBD17FW}}.**\n\n"
              "Buy the Series 11 if it's a main watch for an adult. Buy the SE 3 for a first watch, a teenager or someone who mainly wants notifications and workouts. Prices are moving day to day this week, so check the card before you buy.")
b = p["body"]
old = b[b.index("### What is the cheapest Apple Watch in the UK today?"):b.index("### Will Apple Watches be cheaper on Boxing Day?")]
new = ("### What is the cheapest Apple Watch in the UK today?\n\nThe Apple Watch SE 3 40mm GPS at {{p:B0HJ9VKGVW}} on Amazon (checked {{checked}}).\n\n"
       "### What is the best Apple Watch deal right now?\n\nThe Series 11 46mm at {{p:B0FQFM22W2}}. Odd as it sounds, the bigger Series 11 costs less than the 42mm ({{p:B0FQFNPWC8}}) today, so pick the 46mm unless you have small wrists.\n\n"
       "### Which Apple Watch is the best value right now?\n\nThe Series 11. It adds an always-on display, the ECG app and a brighter screen to what the SE 3 does, and costs far less than the Series 12.\n\n"
       "### Should I buy the Series 11 or the Series 12?\n\nThe Series 11, unless battery life matters most to you. The Series 12 lasts longer but starts at {{p:B0HJBD17FW}}.\n\n"
       "### Is it worth buying an Apple Watch with an Amazon gift card?\n\nYes: Amazon gift card balance works on every Apple Watch here, sold by Amazon with Apple's one-year warranty.\n\n")
b = b.replace(old, new)
p["body"] = b; p["updated"] = "2026-12-21"
save("apple-watch-deals-uk", p)

# pokemon-tcg-black-friday-deals-2026 (#4 lander, control title untouched): Christmas/Boxing Day framing, Destined Rivals ETB, 12-inch Pikachu,
# FAQs worded as ChatGPT questions.
for a in ["B0H8SV3WJ8", "B0G3CY83L5", "B0HG3RVZLW", "B0GWK631XY", "B0DN98RVZM", "B0F2BDXW4J", "B0G1YPHB8K", "B09S3ZC9QH"]: price(a)
p = load("pokemon-tcg-black-friday-deals-2026")
for d in p["deals"]:
    a = d["url"].split("/dp/")[-1].split("?")[0]; d["price"] = price(a)
have = " ".join(d["url"] for d in p["deals"])
if "B0F2BDXW4J" not in have:
    p["deals"].insert(2, {"name": "Pokémon TCG: Destined Rivals Elite Trainer Box", "retailer": "Amazon", "price": price("B0F2BDXW4J"), "url": A("B0F2BDXW4J"), "verdict": "Team Rocket ETB", "verdictLevel": "good", "note": f"Scarlet & Violet set with the Team Rocket cards, at £5 under the £49.99 RRP. {NOTE}"})
if "B0G1YPHB8K" not in have:
    p["deals"].append({"name": "Pokémon Pikachu 12-inch plush", "retailer": "Amazon", "price": price("B0G1YPHB8K"), "url": A("B0G1YPHB8K"), "verdict": "Bigger plush", "verdictLevel": "good", "note": f"Official 12-inch Pikachu. {NOTE}"})
p["intro"] = ("**Short answer (checked {{checked}}): the best Pokémon TCG deal on Amazon UK today is the 30th Celebration Elite Trainer Box at {{p:B0H8SV3WJ8}}, £5 under the £49.99 RRP; the cheapest ETB is Ascended Heroes at {{p:B0G3CY83L5}}. "
              "For the newest set, the Delta Reign Booster Bundle is {{p:B0HG3RVZLW}} (six packs), and Mega Moonlit Tins are {{p:B0GWK631XY}} with four packs.**\n\n"
              "Every price is Amazon's own and refreshes each morning. Skip marketplace listings for the same boxes at two or three times RRP. New sets rarely drop below RRP on Boxing Day, so RRP or less is the price to pay.")
b = p["body"]
b = b.replace("- **Eevee ETB:**", "- **Team Rocket ETB:** Pokémon TCG: Destined Rivals Elite Trainer Box ({{p:B0F2BDXW4J}}).\n- **Eevee ETB:**", 1) if "B0F2BDXW4J" not in b else b
old = b[b.index("### What is the best Pokémon TCG deal right now?"):b.index("See also: [best Pokémon packs")]
new = ("### What is the best Pokémon TCG deal right now?\n\nThe 30th Celebration Elite Trainer Box at {{p:B0H8SV3WJ8}} on Amazon UK (checked {{checked}}), under the £49.99 RRP. Our daily checks have it {{range:B0H8SV3WJ8}}.\n\n"
       "### What is the cheapest Pokémon Elite Trainer Box in the UK?\n\nAscended Heroes at {{p:B0G3CY83L5}} on Amazon today. 30th Celebration, Prismatic Evolutions and Destined Rivals are all {{p:B0H8SV3WJ8}} or close to it.\n\n"
       "### What's the best Pokémon product to buy for a child?\n\nBattle Academy ({{p:B09S3ZC9QH}}) if they want to learn to play; a Mega Moonlit Tin ({{p:B0GWK631XY}}) if they just love opening packs; a [Pokémon plush](/guides/pokemon-plush-deals-uk/) for under-6s.\n\n"
       "### What's a good price for a Pokémon Elite Trainer Box in the UK?\n\n£49.99 is the RRP, so anything at £40–£49.99 sold by Amazon is good. Don't pay £60+ unless the set has long sold out.\n\n"
       "### Will Pokémon cards be cheaper in the Boxing Day sales?\n\nNew sets almost never drop below RRP. Older tins and collection boxes are the ones that get cut, so buy new-set boxes when you see them at RRP.\n\n"
       "### Is a booster bundle or an ETB better value?\n\nA booster bundle gives six packs for about £24; an ETB gives nine packs plus sleeves, dice and a storage box for about £45. For pure packs, the bundle is cheaper per pack.\n\n"
       "### Which Pokémon set is the best to open right now?\n\nPrismatic Evolutions for Eevee fans and chase cards, 30th Celebration for the anniversary set, Delta Reign for the newest cards. See [best Pokémon packs to buy](/guides/best-pokemon-packs-to-buy-uk/).\n\n")
b = b.replace(old, new)
p["body"] = b; p["updated"] = "2026-12-21"
save("pokemon-tcg-black-friday-deals-2026", p)
print("refreshed: apple-watch-deals-uk, pokemon-tcg-black-friday-deals-2026")
