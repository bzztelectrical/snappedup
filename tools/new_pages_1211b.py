# 11 Dec 2026 evening (copied from new_pages_1211.py): pages for tonight's hot topics.
# Sources: Which? trending toys (17 Nov 2026: Super Mario, Stitch/Pikachu/Fuggler plush, Gabby, Bluey/Peppa retailer lists),
# Royal Mail letters-to-Santa top 10 (bike/scooter/skateboard #3, make-up sets, Stitch), end-of-term teacher gifts (term ends ~18 Dec),
# age x gender autocomplete grid (3, 4, 11 boys/girls), Ninja Creami vs Slushi (STRATEGY next ideas).
# No browser this run: every card price comes from data/amz-prices.json and must be dated 10-11 Dec (asserted below).
import json, re
T = "Amazon price refreshed every morning."
A = lambda a: f"https://www.amazon.co.uk/dp/{a}"
P = lambda a: "{{p:" + a + "}}"
D = json.load(open("data/amz-prices.json"))
BEST = {}
for k, v in D.items():
    a = v.get("asin")
    if not a or not v.get("p"): continue
    pref = (k == f"asin={a}", v.get("at", ""))
    if a not in BEST or pref > BEST[a][0]: BEST[a] = (pref, v)
def pz(a):
    v = BEST[a][1]
    assert v["at"][:10] >= "2026-12-10", (a, v["at"])
    return v["p"]

def page(slug, title, seo, desc, short, buy, faqs, see, deals, tags=("christmas",), extra=""):
    ds = [{"name": n, "retailer": "Amazon", "price": pz(a), "url": A(a), "verdict": v, "verdictLevel": l, "note": f"{note} {T}"} for (n, a, v, l, note) in deals]
    body = "## Which to buy\n\n" + "\n".join(f"- {b}" for b in buy) + "\n\n" + "\n\n".join(f"### {q}\n\n{a}" for q, a in faqs) + "\n\nSee also: " + ", ".join(f"[{t}](/guides/{s}/)" for t, s in see) + "." + extra
    p = {"type": "guide", "date": "2026-12-11", "updated": "2026-12-11", "slug": slug, "tags": list(tags), "title": title, "seoTitle": seo, "description": desc,
         "intro": f"**Short answer (checked {{{{checked}}}}): {short}**\n\nAmazon prices on each card refresh every morning.", "body": body, "deals": ds}
    json.dump(p, open(f"content/posts/guide-{slug}.json", "w"), indent=2, ensure_ascii=False)
    print("wrote", slug, len(ds), "cards")

C = {
 # pre-school
 "playdoh": ("Play-Doh Starter Set", "B00TPMDNSU"), "pdstamp": ("Play-Doh Stamp & Spin Pizza Playset", "B0G2TBKMGL"),
 "pdkitchen": ("Play-Doh Kitchen Creations Busy Chef's Restaurant", "B0CLSFDSV1"), "pdsizzle": ("Play-Doh Super Sizzlin' Kitchen Playset", "B0G2TC2HG8"),
 "duplotrain": ("LEGO DUPLO Number Train 10954", "B08W5FV9GN"), "duplobluey": ("LEGO DUPLO Bluey's Family House 10459", "B0DWDTQ44X"),
 "magna32": ("Magna-Tiles Classic 32-piece set", "B000CBSNKQ"), "magna100": ("Magna-Tiles Classic 100-piece set", "B000CBSNRY"),
 "blueycar": ("Bluey Heeler 4WD Family Car with 4 figures", "B0BQNTBR71"), "blueyhome": ("Bluey Mini Home Playset", "B0D79C8WCH"),
 "blueyhide": ("Bluey Hide and Seek electronic game", "B0DBXM87ZF"), "blueyty": ("Ty Bluey and Bingo Beanie Babies, 2-pack", "B0DYK8VCX2"),
 "blueymuffin": ("Bluey Muffin's Home 2-tier playset", "B0H7XFRHFX"), "toniebluey": ("Toniebox 2 Bluey Starter Set", "B0HBCWBZ28"),
 "tonieblueycase": ("tonies Toniebox 2 Bluey carry case", "B0H76BT5HC"),
 "peppa3": ("Peppa Pig, George and Evie soft toy 3-pack", "B0FND1XK2G"), "peppacabin": ("Peppa Pig Peppa's Travels Cabin Adventure Playset", "B0G2T85XK4"),
 "peppabike": ("Peppa Pig Ready, Pedal, Go Peppa interactive bike", "B0G2TDNKBJ"), "peppahouse": ("Peppa Pig Peppa's Big Family House", "B0DK7QSPS4"),
 "tonypeppa": ("tonies Peppa Pig Good Night Stories figure", "B0BZYZH1WW"),
 "pawfire": ("Paw Patrol Rescue Wheels Marshall's Fire Engine", "B0CSP38R6T"), "pawlook": ("Paw Patrol Lookout Tower with 2 Chase figures", "B0DQBPTSJ9"),
 "pawdino": ("Paw Patrol Dino Movie Chase Dino Rescue Cruiser", "B0FR9B3JSF"), "hedbanz": ("Hedbanz Junior PAW Patrol game", "B097PHYGZ2"),
 "tootpolice": ("VTech Toot-Toot Drivers Police Station", "B0CPFQ7TM4"), "tootgarage": ("VTech Toot-Toot Drivers Fix & Fuel Garage", "B09YMKFB11"),
 "leapstart": ("LeapFrog LeapStart interactive learning system", "B072JH22PG"), "lilypad": ("VTech Toy Story 5 Explore & Learn Lilypad", "B0GL8WJ29H"),
 "gabbykitty": ("Gabby's Dollhouse Kitty Care Playset", "B0DBLS4RXG"), "gabbyhouse": ("Gabby's Dollhouse Meow-mazing Dollhouse", "B0GMHY8JZ8"),
 "legogabby": ("LEGO Gabby's Dollhouse 10788", "B01N1PKF52"),
 # scooters/bikes
 "minimicro": ("Micro Mini Micro Deluxe LED scooter (ages 2–5)", "B07R2JXCJP"), "maximicro": ("Micro Maxi Micro Deluxe Foldable LED scooter (ages 5–12)", "B0876RKVG4"),
 "zoom3": ("Zoom Cruzer 3-wheel light-up scooter (ages 4–8)", "B0FTMDX4CT"), "zoom2": ("Zoom Cruzer 2-wheel light-up scooter (ages 4–10)", "B0HHSD8R9P"),
 "tippi": ("Tippi baby balance bike (12–24 months)", "B0FQCM5187"), "umatoll": ("Umatoll baby balance bike", "B0BXGNLGB5"),
 # VTech
 "duofxp": ("VTech KidiZoom Duo FX camera, pink", "B0C6Q5HHLM"), "duofxb": ("VTech KidiZoom Duo FX camera, blue", "B0C6Q6C9C7"),
 "kzmax": ("VTech KidiZoom Smart Watch MAX", "B0C6Q8CV8V"), "kzdx4": ("VTech KidiZoom Smartwatch DX4", "B0CSD1FZXN"),
 "kzpix": ("VTech KidiZoom Camera Pix Plus", "B08V8G1FW3"), "kzstudio": ("VTech KidiZoom Studio video kit", "B089KTMY7N"),
 "kidiguitar": ("VTech Kidi Guitar Superstar", "B0GV19QVVS"),
 # plush
 "stitch": ("Disney Store Stitch soft toy, 38cm", "B0B5FH8TSJ"), "stitchxl": ("Disney Store Stitch large soft toy, 42cm", "B07HWC9VW3"),
 "pika8": ("Pokémon winking Pikachu 8-inch plush", "B085ZDVKBL"), "pika12": ("Pokémon Pikachu 12-inch plush", "B0G1YPHB8K"),
 "fugg1": ("Fuggler Festive Fuggs Series 2 (Sasquinch)", "B0GCHNKGZ7"), "fugg2": ("Fuggler Fugg Stars 9-inch (Chunky McDunky)", "B0FL4C518Q"),
 "squish12": ("Squishmallows 12-inch Hyde the Blue Wolf", "B0G26PSFJ4"), "squishmini": ("Squishmallows Squish-a-longs glitter mini 8-pack", "B0HKJ9YRDD"),
 # Mario
 "mkw": ("Mario Kart World (Switch 2, download code)", "B0F9C71XMY"), "smg2": ("Super Mario Galaxy 2 (Switch, download code)", "B0FTJTGXG2"),
 "odyssey": ("Super Mario Odyssey (Switch)", "B01MUA0D2A"), "wonder": ("Super Mario Bros. Wonder (Switch)", "B0C8VMMX8X"),
 "mk8": ("Mario Kart 8 Deluxe (Switch)", "B01N1037CV"), "jamboree": ("Super Mario Party Jamboree, Switch 2 Edition", "B0F3NKCYC4"),
 "legogb": ("LEGO Super Mario Game Boy 72046", "B0DWDGVHM6"), "lpmario": ("Fisher-Price Little People My Mario figure set", "B0FJSLX4TL"),
 "hwbowser": ("Hot Wheels Mario Kart Bowser's Castle Chaos track", "B08ZNFK7FD"),
 # Ninja
 "creami": ("Ninja CREAMi NC300UK", "B09BZS5RCD"), "creamidx": ("Ninja CREAMi Deluxe NC501UK", "B0CRTL6WQ6"),
 "swirl": ("Ninja CREAMi Scoop & Swirl NC701UK", "B0G64LQL39"), "slushi": ("Ninja SLUSHi FS301UK", "B0DKXXSTJ1"),
 "slushigold": ("Ninja SLUSHi FS301UK, Stone Gold", "B0FQPLTRTV"), "slushixl": ("Ninja SLUSHi XL FS601UK", "B0GGHSPNKQ"),
 # teachers / older kids
 "lindt": ("Lindt Lindor Milk Christmas Selection Box 234g", "B08FS8BK56"), "yankeeset": ("Yankee Candle Christmas mini votive gift set, 4 pack", "B0FH63DNM8"),
 "yankeejar": ("Yankee Candle Christmas Magic large jar", "B06XFS8NFB"), "neom": ("NEOM Happiness travel candle", "B00LC6KR8Q"),
 "cathhand": ("Cath Kidston hand cream trio, 3 x 30ml", "B0GMHJ6N5G"), "moleskine": ("Moleskine Classic ruled notebook", "8883701127"),
 "thermos": ("Thermos ThermoCafé 420ml travel mug", "B00K1BBSCM"), "hceverything": ("Hotel Chocolat Everything Chocolate box, 18 pieces", "B0GH8M6471"),
 "celeb": ("Celebrations tub 600g", "B0CDZFYHP2"), "roses": ("Cadbury Roses carton 240g", "B0H5R9RW9P"), "hcselect": ("Hotel Chocolat Selectors Collection", "B0HGYMSZ9X"),
 "lego_tech": ("LEGO Technic 1966 Ford GT40 MKII 42223", "B0FPXDNT2N"), "etb": ("Pokémon TCG 30th Celebration Elite Trainer Box", "B0H8SV3WJ8"),
 "fc26": ("EA Sports FC 26 (PS5)", "B0FGKC8PKQ"), "instax": ("instax mini 12 instant camera", "B0BV6JGPTG"), "jbl": ("JBL GO 4 Bluetooth speaker", "B0CX5BN16V"),
 "stanley": ("Stanley Quencher H2.0 1.18L tumbler", "B0F8C5XZLK"), "drone": ("Q1 mini drone with camera (8–12)", "B0F3JBCF7L"),
 "kidtab": ("Amazon Kids Tablet 8 (newest gen, ages 6+)", "B0FL9S3163"), "echospot": ("Amazon Echo Spot smart alarm clock", "B0C2GGRBZR"),
 "walkie": ("Kids walkie talkies, rechargeable 2-pack", "B0CH9NS2VH"), "science": ("50+ science experiments kit", "B0BHLHQ91M"),
 "diary": ("Password diary with lock", "B0D8PNCR9F"), "nail": ("Tacobear kids' nail art kit", "B0D97VQ7MJ"), "lipbalm": ("Lip balm making kit (8+)", "B0967XW5XX"),
 "bracelet": ("Bracelet making kit, 66 pieces", "B0BN2SLWY1"), "sdj": ("Sol de Janeiro Livin' A Vida Cheirosa mist set", "B0HJB76L94"),
 "lego_flow": ("LEGO Botanicals Wildflower Bouquet 10313", "B00BLHX6J8"), "poke": ("Pokémon TCG booster pack bundle", "B0BZZ8ZNQ8"),
 "lego_mc": ("LEGO Minecraft Chicken Farm 21585", "B0FPXDBPSZ"), "curl": ("Remington Shea Soft curling wand", "B0CCPF5H5P"),
 "galtnail": ("GALT Nail Designer Kit (7+)", "B00IRFM4V8"),
}
def cards(spec): return [(C[k][0], C[k][1], v, l, n) for k, v, l, n in spec]
def buy(spec): return [f"**{v}:** {C[k][0]}." for k, v, l, n in spec]
def pk(k): return P(C[k][1])

AGES = [("1", "best-gifts-for-1-year-olds-2026"), ("2", "best-gifts-for-2-year-olds-2026"), ("3", "best-toys-for-3-year-olds-2026"), ("3 boys", "gifts-for-3-year-old-boys-uk"), ("3 girls", "gifts-for-3-year-old-girls-uk"),
 ("4", "best-gifts-for-4-year-olds-2026"), ("4 boys", "gifts-for-4-year-old-boys-uk"), ("4 girls", "gifts-for-4-year-old-girls-uk"), ("5", "best-toys-for-5-year-olds-2026"), ("5 boys", "gifts-for-5-year-old-boys-uk"), ("5 girls", "gifts-for-5-year-old-girls-uk"),
 ("6 boys", "gifts-for-6-year-old-boys-uk"), ("6 girls", "best-gifts-for-6-year-old-girls-2026"), ("7", "best-gifts-for-7-year-olds-2026"), ("7 girls", "gifts-for-7-year-old-girls-uk"),
 ("8", "best-toys-for-8-year-olds-2026"), ("8 boys", "gifts-for-8-year-old-boys-uk"), ("8 girls", "gifts-for-8-year-old-girls-uk"), ("9 boys", "gifts-for-9-year-old-boys-uk"), ("9 girls", "gifts-for-9-year-old-girls-uk"),
 ("10", "best-gifts-for-10-year-olds-2026"), ("10 boys", "gifts-for-10-year-old-boys-uk"), ("10 girls", "gifts-for-10-year-old-girls-uk"), ("11 boys", "gifts-for-11-year-old-boys-uk"), ("11 girls", "gifts-for-11-year-old-girls-uk"),
 ("12 boys", "gifts-for-12-year-old-boys-uk"), ("12 girls", "gifts-for-12-year-old-girls-uk"), ("teen boys", "gifts-for-teenage-boys-2026"), ("teen girls", "gifts-for-teenage-girls-2026")]
ROW = "Shop by age: " + " · ".join(f"[{t}](/guides/{s}/)" for t, s in AGES)
K = ("christmas", "kids")

def kid(slug, who, age, seo, picks, short, faqs, see):
    names = ", ".join(C[k][0].split(" (")[0] for k, *_ in picks[:6])
    page(slug, f"Gifts for {age} year old {who} UK 2026", seo, f"Gifts for {age} year old {who} on Amazon UK: {names}. Prices checked every morning.",
         short, buy(picks), faqs, see, cards(picks), K, "\n\n" + ROW)

# ---- age pages
kid("gifts-for-3-year-old-boys-uk", "boys", 3, "Best Gifts for 3 Year Old Boys UK 2026: 8 Ideas He'll Love (Prices Checked Today)",
 [("pawfire", "Paw Patrol fan", "great", "Launches water-style projectiles."), ("blueycar", "Bluey fan", "great", "Car plus four Heeler figures."), ("tootpolice", "Push-along play", "good", "Lights and sounds."),
  ("playdoh", "Under £15", "good", "Tools plus tubs."), ("duplotrain", "Builder", "great", "Counting train, 1+."), ("magna32", "STEM", "good", "The original magnetic tiles."),
  ("pawlook", "Big gift", "good", "20-inch tower with 2 Chase figures."), ("minimicro", "Active", "great", "The classic first scooter, 2–5.")],
 f"top gifts for a 3 year old boy are Paw Patrol Marshall's Fire Engine ({pk('pawfire')}), the Bluey Heeler family car ({pk('blueycar')}) or LEGO DUPLO Number Train ({pk('duplotrain')}); the big gift is a Micro Mini Micro Deluxe scooter ({pk('minimicro')}).",
 [("What do 3 year old boys want for Christmas 2026?", "Paw Patrol and Bluey vehicles, Play-Doh, DUPLO and a first scooter top the lists."),
  ("What age is the Mini Micro scooter for?", "Ages 2–5 (lean-to-steer, three wheels), so it's ideal at 3.")],
 [("best toys for 3 year olds", "best-toys-for-3-year-olds-2026"), ("gifts for 3 year old girls", "gifts-for-3-year-old-girls-uk"), ("Paw Patrol toys", "paw-patrol-toys-deals-uk")])
kid("gifts-for-3-year-old-girls-uk", "girls", 3, "Best Gifts for 3 Year Old Girls UK 2026: 8 Ideas She'll Love (Prices Checked Today)",
 [("blueyhome", "Bluey fan", "great", "Carry-handle mini home."), ("peppacabin", "Peppa fan", "good", "Fold-up cabin and 2 figures."), ("gabbykitty", "Gabby fan", "good", "17 pieces, 4 figures."),
  ("pdstamp", "Under £15", "good", "Play-Doh pizza fun."), ("squish12", "Cuddly", "good", "12-inch Squishmallow."), ("leapstart", "Learning", "good", "Interactive books."),
  ("duplobluey", "Builder", "great", "DUPLO Bluey house."), ("toniebluey", "Big gift", "great", "Toniebox 2 with Bluey.")],
 f"top gifts for a 3 year old girl are the Bluey Mini Home ({pk('blueyhome')}), Peppa Pig's Cabin Adventure playset ({pk('peppacabin')}) or Gabby's Dollhouse Kitty Care ({pk('gabbykitty')}); the big gift is a Toniebox 2 Bluey starter set ({pk('toniebluey')}).",
 [("What do 3 year old girls want for Christmas 2026?", "Bluey, Peppa Pig and Gabby's Dollhouse playsets, Squishmallows and a Toniebox."),
  ("Is a Toniebox good for a 3 year old?", "Yes: it's built for ages 3+, screen-free, and the Bluey starter set includes a figure.")],
 [("best toys for 3 year olds", "best-toys-for-3-year-olds-2026"), ("gifts for 3 year old boys", "gifts-for-3-year-old-boys-uk"), ("Bluey toys", "bluey-toys-uk")])
kid("gifts-for-4-year-old-boys-uk", "boys", 4, "Best Gifts for 4 Year Old Boys UK 2026: 8 Ideas He'll Love (Prices Checked Today)",
 [("pawlook", "Paw Patrol fan", "great", "Lookout Tower with 2 Chase figures."), ("magna100", "Builder", "great", "100-piece Magna-Tiles."), ("tootgarage", "Cars", "good", "Three-level garage."),
  ("pdsizzle", "Messy play", "good", "Play-Doh kitchen."), ("pawdino", "Under £15", "good", "Dino Movie cruiser."), ("hedbanz", "Family game", "good", "Picture guessing."),
  ("blueyhide", "Under £10", "good", "Electronic hide and seek."), ("lilypad", "Toy Story 5 fan", "good", "VTech learning toy.")],
 f"top gifts for a 4 year old boy are the Paw Patrol Lookout Tower ({pk('pawlook')}), Magna-Tiles 100 ({pk('magna100')}) or VTech's Toot-Toot garage ({pk('tootgarage')}); under £15, the Paw Patrol Dino cruiser is {pk('pawdino')}.",
 [("What do 4 year old boys want for Christmas 2026?", "Paw Patrol (The Dino Movie), Toy Story 5, magnetic tiles and Play-Doh."),
  ("Are Magna-Tiles worth it at 4?", "Yes: they grow with the child (3+ to 8+) and the 100-piece set builds big.")],
 [("best gifts for 4 year olds", "best-gifts-for-4-year-olds-2026"), ("gifts for 4 year old girls", "gifts-for-4-year-old-girls-uk"), ("gifts for 5 year old boys", "gifts-for-5-year-old-boys-uk")])
kid("gifts-for-4-year-old-girls-uk", "girls", 4, "Best Gifts for 4 Year Old Girls UK 2026: 8 Ideas She'll Love (Prices Checked Today)",
 [("gabbyhouse", "Gabby fan", "great", "Over 60cm tall."), ("peppabike", "Peppa fan", "good", "Interactive bike playset."), ("zoom3", "Active", "great", "Light-up 3-wheel scooter."),
  ("duofxp", "Gadget", "great", "Dual-camera kids' camera."), ("pdkitchen", "Pretend play", "good", "Play-Doh restaurant."), ("blueymuffin", "Bluey fan", "good", "Two-tier home."),
  ("squishmini", "Under £15", "good", "8 glitter minis."), ("legogabby", "Builder", "good", "LEGO 4+ dollhouse.")],
 f"top gifts for a 4 year old girl are Gabby's Meow-mazing Dollhouse ({pk('gabbyhouse')}), a light-up Zoom Cruzer scooter ({pk('zoom3')}) or a VTech KidiZoom Duo FX camera ({pk('duofxp')}); under £15, a Squishmallows mini 8-pack is {pk('squishmini')}.",
 [("What do 4 year old girls want for Christmas 2026?", "Gabby's Dollhouse, Bluey and Peppa playsets, a light-up scooter and a kids' camera."),
  ("Is the KidiZoom Duo FX OK for a 4 year old?", "Yes, it's aimed at 3+ with chunky grips and a selfie camera.")],
 [("best gifts for 4 year olds", "best-gifts-for-4-year-olds-2026"), ("gifts for 4 year old boys", "gifts-for-4-year-old-boys-uk"), ("gifts for 5 year old girls", "gifts-for-5-year-old-girls-uk")])
kid("gifts-for-11-year-old-boys-uk", "boys", 11, "Best Gifts for 11 Year Old Boys UK 2026: 8 Ideas (Prices Checked Today)",
 [("fc26", "Football gamer", "great", "PS5 disc."), ("lego_tech", "Builder", "great", "Technic Ford GT40."), ("jbl", "Music", "great", "JBL GO 4."), ("etb", "Pokémon collector", "good", "30th Celebration ETB."),
  ("drone", "Gadget", "good", "Camera drone 8–12."), ("echospot", "Bedroom tech", "good", "Smart alarm clock."), ("walkie", "Outdoors", "good", "Rechargeable pair."), ("lego_mc", "Under £15", "good", "LEGO Minecraft.")],
 f"the top gifts for an 11 year old boy are EA Sports FC 26 ({pk('fc26')}), LEGO Technic Ford GT40 ({pk('lego_tech')}) and a JBL GO 4 speaker ({pk('jbl')}); under £15, LEGO Minecraft is {pk('lego_mc')}.",
 [("What do 11 year old boys want for Christmas 2026?", "FC 26, LEGO Technic, Pokémon cards, a speaker or a drone, and an Echo Spot for the bedroom."),
  ("How much should I spend on an 11 year old?", "£20–£50 covers most of these; a drone or Technic set is the step-up gift.")],
 [("gifts for 10 year old boys", "gifts-for-10-year-old-boys-uk"), ("gifts for 12 year old boys", "gifts-for-12-year-old-boys-uk"), ("gifts for 11 year old girls", "gifts-for-11-year-old-girls-uk")])
kid("gifts-for-11-year-old-girls-uk", "girls", 11, "Best Gifts for 11 Year Old Girls UK 2026: 8 Ideas (Prices Checked Today)",
 [("stanley", "Trendy", "great", "Stanley Quencher 1.18L."), ("instax", "Big gift", "great", "Instant camera."), ("sdj", "Smells amazing", "good", "Sol de Janeiro mist set."), ("curl", "Hair", "good", "Soft curling wand."),
  ("diary", "Secrets", "good", "Password lock."), ("lego_flow", "Builder", "good", "Botanicals bouquet."), ("lipbalm", "Maker", "good", "Make three balms."), ("bracelet", "Under £15", "good", "Charm bracelet kit.")],
 f"the most-wanted gifts for an 11 year old girl are a Stanley Quencher ({pk('stanley')}), an Instax Mini 12 ({pk('instax')}) or a Sol de Janeiro mist set ({pk('sdj')}); under £15, a bracelet making kit is {pk('bracelet')}.",
 [("What do 11 year old girls want for Christmas 2026?", "Stanley cups, Sol de Janeiro, instant cameras, hair tools and diaries."),
  ("Is Sol de Janeiro OK for an 11 year old?", "The mists are body sprays, not perfume, and are a popular tween gift; check for any skin sensitivities.")],
 [("gifts for 10 year old girls", "gifts-for-10-year-old-girls-uk"), ("gifts for 12 year old girls", "gifts-for-12-year-old-girls-uk"), ("gifts for 11 year old boys", "gifts-for-11-year-old-boys-uk")])

# ---- topic pages
s = [("creami", "Best value ice cream", "great", "7 programmes, the original."), ("creamidx", "Bigger tubs", "great", "Deluxe, 24oz tubs."), ("swirl", "Soft serve", "good", "Scoop & Swirl dispenser."),
     ("slushi", "Best frozen drinks", "great", "5 drink presets."), ("slushigold", "Slushi in gold", "good", "Same machine, new colour."), ("slushixl", "Party size", "good", "SLUSHi XL.")]
page("ninja-creami-vs-slushi-uk", "Ninja Creami vs Slushi: which to buy UK 2026", "Ninja Creami vs Slushi UK: Which to Buy in 2026 (Prices Checked Today)",
 "Ninja Creami vs Ninja Slushi: the Creami makes ice cream from frozen tubs overnight, the Slushi makes frozen drinks in about an hour. Today's Amazon prices on each model.",
 f"buy the **Ninja SLUSHi** ({pk('slushi')}) if you want slushies and frozen cocktails same day; buy the **Ninja CREAMi** ({pk('creami')}) or Deluxe ({pk('creamidx')}) if you want ice cream, sorbet and protein ice cream (tubs freeze for 24 hours first).",
 buy(s), [("Is the Ninja Creami or Slushi better?", "Different jobs: Creami = ice cream from frozen bases (plan a day ahead); Slushi = chilled drinks from liquid, ready in ~15–60 minutes. Families with teens tend to use the Slushi more; ice cream fans and gym-goers the Creami."),
  ("Which is cheaper?", f"Today the Slushi FS301UK is {pk('slushi')} and the Creami NC300UK {pk('creami')}; check the cards, Amazon prices move daily."),
  ("Will the Ninja Creami or Slushi be cheaper on Boxing Day?", "Ninja usually discounts both in the Boxing Day and January sales, but by similar amounts to Black Friday; if today's price is near the lowest we've tracked, buy now.")],
 [("Ninja Creami deals", "ninja-creami-deals-uk"), ("Ninja Slushi deals", "ninja-slushi-deals-uk"), ("gifts for people who love cooking", "gifts-for-people-who-love-cooking-uk")], cards(s), ("christmas", "kitchen"))

s = [("mkw", "Switch 2 owner", "great", "The Switch 2 Mario Kart."), ("jamboree", "Family party", "good", "Switch 2 Edition."), ("wonder", "Platformer", "great", "Newest 2D Mario."), ("odyssey", "3D classic", "good", "Works on Switch 2."),
     ("smg2", "Galaxy fan", "good", "Download code."), ("mk8", "Switch 1 owner", "good", "Mario Kart 8 Deluxe."), ("legogb", "Adult fan", "great", "LEGO Game Boy."), ("hwbowser", "Track set", "good", "Hot Wheels Mario Kart."), ("lpmario", "Toddler", "good", "Little People Mario figures.")]
page("super-mario-gifts-uk", "Super Mario gifts UK 2026", "Super Mario Gifts UK 2026: Games, LEGO & Toys (Prices Checked Today)",
 "Super Mario gifts on Amazon UK: Mario Kart World, Super Mario Party Jamboree, Mario Bros. Wonder, Odyssey, LEGO Game Boy, Hot Wheels Mario Kart, Little People Mario. Prices checked every morning.",
 f"for a Switch 2 owner, the Mario gift is Mario Kart World ({pk('mkw')}); for a Switch 1, Super Mario Bros. Wonder ({pk('wonder')}); for adult fans, LEGO Game Boy ({pk('legogb')}); for toddlers, Little People My Mario ({pk('lpmario')}).",
 buy(s), [("What is the best Super Mario gift this Christmas?", "Mario Kart World if they have a Switch 2; Mario Bros. Wonder or Mario Kart 8 Deluxe on the original Switch."),
  ("Do Switch 1 Mario games work on Switch 2?", "Yes, almost all Switch 1 games play on Switch 2."), ("Is a download code a good gift?", "Yes: it arrives by email, so it's safe for last-minute and Christmas Day giving.")],
 [("Nintendo Switch 2 games deals", "nintendo-switch-2-games-deals-uk"), ("gifts for gamers", "gifts-for-gamers-uk"), ("Hot Wheels deals", "hot-wheels-deals-uk")], cards(s), ("christmas", "gaming", "kids"))

s = [("stitch", "Most wanted", "great", "Official Disney Store, 38cm."), ("stitchxl", "Bigger Stitch", "good", "42cm."), ("pika8", "Pokémon fan", "good", "Winking Pikachu."), ("pika12", "Bigger Pikachu", "good", "12-inch."),
     ("fugg1", "Funny", "good", "Festive Fugg."), ("fugg2", "Funny", "good", "Fugg Stars."), ("squish12", "Squishmallow", "good", "12-inch."), ("squishmini", "Stocking", "good", "8 minis."), ("blueyty", "Bluey fan", "good", "Bluey and Bingo."), ("peppa3", "Toddler", "good", "Peppa, George and Evie.")]
page("best-soft-toys-christmas-2026-uk", "Best soft toys for Christmas 2026 UK", "Best Soft Toys Christmas 2026 UK: Stitch, Pikachu, Fuggler, Squishmallows (Prices Today)",
 "The most-wanted soft toys this Christmas on Amazon UK: Disney Stitch, Pikachu, Fuggler, Squishmallows, Bluey and Bingo, Peppa Pig. Prices checked every morning.",
 f"the soft toy kids are asking for is Stitch (official Disney Store 38cm, {pk('stitch')}); Pikachu ({pk('pika8')}), Fugglers ({pk('fugg1')}) and Squishmallows ({pk('squish12')}) are the other big names.",
 buy(s), [("What is the most popular soft toy this Christmas?", "Stitch made Royal Mail's letters-to-Santa top 10 last Christmas; Pikachu, Fuggler and Jellycat are on Which?'s 2026 trending toys list."),
  ("Are these the official toys?", "Yes, every card is the branded product sold on Amazon UK; avoid unbranded lookalikes in search results.")],
 [("Squishmallows deals", "squishmallows-deals-uk"), ("trending toys 2026", "trending-toys-christmas-2026-uk"), ("Pokémon gifts", "pokemon-gifts-uk")], cards(s), K)

s = [("minimicro", "Ages 2–5", "great", "The classic Mini Micro."), ("maximicro", "Ages 5–12", "great", "Folds for school runs."), ("zoom3", "Budget 3-wheel", "good", "Light-up, 4–8."),
     ("zoom2", "Budget 2-wheel", "good", "Light-up, 4–10."), ("tippi", "First bike", "good", "Balance bike 12–24 months."), ("umatoll", "First bike alt", "good", "Balance bike.")]
page("kids-scooter-deals-uk", "Kids' scooter deals UK 2026", "Kids' Scooter Deals UK 2026: Micro, Zoom Cruzer & Balance Bikes (Prices Today)",
 "Kids' scooter deals on Amazon UK: Mini Micro Deluxe (2–5), Maxi Micro Deluxe (5–12), Zoom Cruzer light-up scooters and toddler balance bikes. Prices checked every morning.",
 f"the best kids' scooter is the Micro Mini Micro Deluxe for ages 2–5 ({pk('minimicro')}) or Maxi Micro for 5–12 ({pk('maximicro')}); on a budget, the light-up Zoom Cruzer is {pk('zoom3')}.",
 buy(s), [("What is the best scooter for a 3 year old?", "A three-wheel lean-to-steer scooter like the Mini Micro Deluxe (ages 2–5)."),
  ("Is a Micro scooter worth the money?", "They last for years and resell well; the Zoom Cruzer is the budget pick for occasional use."),
  ("When should a child move to a 2-wheel scooter?", "Usually around 5–6, once they balance confidently.")],
 [("gifts for 3 year old boys", "gifts-for-3-year-old-boys-uk"), ("gifts for 5 year old girls", "gifts-for-5-year-old-girls-uk"), ("best gifts for 1 year olds", "best-gifts-for-1-year-olds-2026")], cards(s), K)

s = [("lindt", "Chocolate", "great", "Lindor Christmas box."), ("hceverything", "Treat", "great", "Hotel Chocolat, 18 pieces."), ("celeb", "Share with the class", "good", "Celebrations tub."), ("roses", "Under £5", "good", "Roses carton."),
     ("yankeeset", "Candle", "good", "4 Christmas votives."), ("yankeejar", "Bigger candle", "good", "Christmas Magic jar."), ("neom", "Calm", "good", "Travel candle."), ("cathhand", "Under £10", "great", "Hand cream trio."),
     ("thermos", "Useful", "good", "Travel mug."), ("moleskine", "Useful", "good", "Classic notebook.")]
page("christmas-gifts-for-teachers-uk", "Christmas gifts for teachers UK 2026", "Christmas Gifts for Teachers UK 2026: 10 Ideas from £4 (Prices Checked Today)",
 "Christmas gifts for teachers and teaching assistants on Amazon UK: Lindt Lindor, Hotel Chocolat, Celebrations, Yankee Candle, NEOM, Cath Kidston hand cream, Thermos mug, Moleskine. Prices checked every morning.",
 f"the safest teacher gifts are chocolate (Lindt Lindor Christmas box {pk('lindt')}), hand cream ({pk('cathhand')}) or a Christmas candle ({pk('yankeeset')}); to share with the staff room, a Celebrations tub is {pk('celeb')}.",
 buy(s), [("What do teachers actually want for Christmas?", "Small consumables: chocolate, hand cream, candles and a good mug; a card with a note matters most."),
  ("How much should I spend on a teacher gift?", "£5–£15 is normal; class collections often go to a £25–£30 treat."),
  ("When do schools break up for Christmas 2026?", "Many schools in England break up on Friday 18 December 2026 (check your school's dates), so order by Tuesday 15 December for Prime delivery.")],
 [("Christmas gifts under £10", "christmas-gifts-under-10-uk"), ("Secret Santa under £10", "secret-santa-gifts-under-10"), ("chocolate tub prices", "chocolate-tubs-prices-uk")], cards(s), ("christmas",))

s = [("blueyhide", "Under £10", "great", "Electronic hide and seek."), ("blueyty", "Cuddly", "good", "Bluey and Bingo Beanies."), ("blueyhome", "Playset", "great", "Mini Home with handle."), ("blueycar", "Car", "good", "Heeler 4WD with 4 figures."),
     ("blueymuffin", "Big playset", "good", "Muffin's Home."), ("duplobluey", "LEGO", "great", "DUPLO Bluey's house."), ("toniebluey", "Big gift", "great", "Toniebox 2 Bluey."), ("tonieblueycase", "Toniebox add-on", "good", "Bluey carry case.")]
page("bluey-toys-uk", "Bluey toys UK 2026", "Bluey Toys UK 2026: Best Bluey Gifts from £10 (Prices Checked Today)",
 "Bluey toys on Amazon UK: Hide and Seek Bluey, Bluey and Bingo soft toys, Bluey Mini Home, Heeler 4WD, Muffin's Home, LEGO DUPLO Bluey house, Toniebox 2 Bluey. Prices checked every morning.",
 f"the best Bluey gifts are the Bluey Mini Home playset ({pk('blueyhome')}), LEGO DUPLO Bluey's Family House ({pk('duplobluey')}) and the Toniebox 2 Bluey starter set ({pk('toniebluey')}); under £10, Hide and Seek Bluey is {pk('blueyhide')}.",
 buy(s), [("What age are Bluey toys for?", "Most are 3+; DUPLO Bluey is 3+ too."), ("What's the best Bluey toy for Christmas?", "The Mini Home for small budgets, the DUPLO house or Toniebox 2 for the big gift.")],
 [("Toniebox 2 deals", "toniebox-2-deals-uk"), ("gifts for 3 year old girls", "gifts-for-3-year-old-girls-uk"), ("best toys for 3 year olds", "best-toys-for-3-year-olds-2026")], cards(s), K)

s = [("peppa3", "Cuddly", "good", "Peppa, George and Evie."), ("peppacabin", "Playset", "great", "Cabin Adventure."), ("peppabike", "Interactive", "good", "Ready, Pedal, Go Peppa."), ("peppahouse", "Big gift", "great", "Big Family House."), ("tonypeppa", "Toniebox", "good", "Peppa stories figure.")]
page("peppa-pig-toys-uk", "Peppa Pig toys UK 2026", "Peppa Pig Toys UK 2026: Best Peppa Gifts from £12 (Prices Checked Today)",
 "Peppa Pig toys on Amazon UK: Peppa, George and Evie soft toys, Cabin Adventure playset, Ready Pedal Go Peppa, Peppa's Big Family House, tonies Peppa figure. Prices checked every morning.",
 f"the big Peppa gift is Peppa's Big Family House ({pk('peppahouse')}); the new Cabin Adventure playset is {pk('peppacabin')} and the Peppa, George and Evie soft toy pack {pk('peppa3')}.",
 buy(s), [("What's new in Peppa Pig toys for 2026?", "Evie (the new baby) in the soft toy pack, the Peppa's Travels Cabin Adventure set and the interactive Ready, Pedal, Go Peppa."),
  ("What age are Peppa Pig toys for?", "Mostly 2–5.")],
 [("best gifts for 2 year olds", "best-gifts-for-2-year-olds-2026"), ("gifts for 3 year old girls", "gifts-for-3-year-old-girls-uk"), ("Bluey toys", "bluey-toys-uk")], cards(s), K)

s = [("duofxp", "Kids' camera", "great", "Dual 8MP cameras."), ("duofxb", "Kids' camera, blue", "great", "Same camera in blue."), ("kzmax", "Smartwatch", "great", "Camera, games, no SIM."), ("kzdx4", "Smartwatch alt", "good", "DX4."),
     ("kzpix", "Camera with print", "good", "Camera Pix Plus."), ("kzstudio", "Budding YouTuber", "good", "Green screen video kit."), ("kidiguitar", "Music", "good", "12-in-1 guitar.")]
page("vtech-kidizoom-deals-uk", "VTech KidiZoom deals UK 2026", "VTech KidiZoom Deals UK 2026: Duo FX, Smart Watch MAX, DX4 (Prices Checked Today)",
 "VTech KidiZoom deals on Amazon UK: KidiZoom Duo FX camera, Smart Watch MAX, Smartwatch DX4, Camera Pix Plus, KidiZoom Studio. Prices checked every morning.",
 f"the best KidiZoom for most kids is the Smart Watch MAX ({pk('kzmax')}); for photos, the Duo FX camera is {pk('duofxp')}.",
 buy(s), [("Which KidiZoom smartwatch is best?", "The MAX has the biggest screen and most games; the DX4 is the cheaper alternative. Neither takes a SIM."),
  ("What age is the KidiZoom Duo FX for?", "3+, with chunky grips and a selfie camera.")],
 [("gifts for 4 year old girls", "gifts-for-4-year-old-girls-uk"), ("gifts for 7 year old girls", "gifts-for-7-year-old-girls-uk"), ("stem gifts for kids", "stem-gifts-for-kids")], cards(s), K)

# ---- refresh the Shop-by-age row on every page that has it
n = 0
import glob
for f in glob.glob("content/posts/*.json"):
    p = json.load(open(f)); b = p.get("body", "")
    if "Shop by age:" in b:
        nb = re.sub(r"Shop by age: .*", ROW, b)
        if nb != b: p["body"] = nb; json.dump(p, open(f, "w"), indent=2, ensure_ascii=False); n += 1
print("shop-by-age rows refreshed:", n)
