# 12 Dec 2026 evening (generator copied from 1207/1212): 14 new pages for tonight's hot topics.
# Hot list: UK search rises (wooden toys +194%, Spider-Man toys +117%, slime/craft sets +91%), Google Holiday 100 (classic wooden train set),
# autocomplete age grid gap (7 year old boy), "stocking fillers for teenage boys/girls" (search-demand queue), "last minute christmas gifts for wife/him",
# gift cards (last-minute), and evergreen X-vs-Y pages (STRATEGY risk 1: 2 evergreen pages per Christmas page from 14 Dec).
# No browser this run: every card price is today's (12 Dec) API price from data/amz-prices.json, asserted below. Text uses live {{p:ASIN}} tokens.
import json, re, glob
D = json.load(open("data/amz-prices.json"))
BY = {}
for v in D.values():
    a = v.get("asin")
    if a and (a not in BY or v["at"] > BY[a]["at"]): BY[a] = v
def price(a):
    v = BY[a]; assert v["at"][:10] >= "2026-12-11", (a, v["at"]); assert not re.search(r"renewed|refurb", v["title"], re.I), a
    return v["p"]
NOTE = "Amazon price refreshed every morning."
A = lambda a: f"https://www.amazon.co.uk/dp/{a}"
P = lambda a: "{{p:" + a + "}}"
NEW = []
def page(slug, title, seo, desc, short, picks, faqs, see, tags, extra=""):
    ds = [{"name": n, "retailer": "Amazon", "price": price(a), "url": A(a), "verdict": v, "verdictLevel": l, "note": f"{note} {NOTE}"} for (n, a, v, l, note) in picks]
    buy = [f"**{v}:** {n} ({P(a)})." for (n, a, v, l, note) in picks]
    body = "## Which to buy\n\n" + "\n".join(f"- {b}" for b in buy) + "\n\n" + "\n\n".join(f"### {q}\n\n{a}" for q, a in faqs) + (f"\n\n{extra}" if extra else "") + "\n\nSee also: " + ", ".join(f"[{t}](/guides/{s}/)" for t, s in see) + "."
    p = {"type": "guide", "date": "2026-12-12", "updated": "2026-12-12", "slug": slug, "tags": list(tags), "title": title, "seoTitle": seo, "description": desc,
         "intro": f"**Short answer (checked {{{{checked}}}}): {short}**\n\nAmazon prices on each card refresh every morning.", "body": body, "deals": ds}
    json.dump(p, open(f"content/posts/guide-{slug}.json", "w"), indent=2, ensure_ascii=False); NEW.append(slug)

K = ("christmas", "kids"); G = ("christmas", "gifts"); TECH = ("tech",)

# 1 wooden toys
s = [("Melissa & Doug wooden car transporter truck", "B004KPKWKY", "Ages 3+", "great", "Truck with four wooden cars."),
     ("BRIO World My First Railway set (18 pieces)", "B00RMLUWGW", "Classic train set", "great", "From 18 months; works with all BRIO track."),
     ("Owl & Fox wooden shape sorter", "B0CL4Z88Y6", "Under £10", "great", "Montessori-style cube for babies and toddlers."),
     ("Fisher-Price wooden ring stacker", "B0CMFRVGW9", "First birthday", "good", "10-piece wooden stacker."),
     ("Melissa & Doug wooden food groups set", "B0000BX8MA", "Play kitchen add-on", "good", "Wooden play food in a crate."),
     ("Melissa & Doug wooden vending machine", "B0G8J8HVJC", "Pretend play", "good", "Sort, stock and sell."),
     ("Costway wooden play kitchen with lights and sounds", "B0DR8DV1DB", "Big present", "good", "Sink, hob and storage."),
     ("Le Toy Van Large Cherry Tree Hall dolls house", "B004M5IN4O", "Heirloom", "good", "Lift-off roof, FSC wood.")]
page("wooden-toys-christmas-2026-uk", "Best wooden toys for Christmas 2026 UK",
 "Best Wooden Toys UK 2026: BRIO, Melissa & Doug, Le Toy Van (Prices Checked {{checked}})",
 "Wooden toys are 2026's fastest-rising toy search in the UK. Best wooden toys on Amazon UK: BRIO My First Railway, Melissa & Doug truck and play food, wooden play kitchen, Le Toy Van dolls house. Prices checked every morning.",
 f"the best wooden toy for a toddler is the BRIO My First Railway ({P('B00RMLUWGW')}); under £20, the Melissa & Doug car transporter is {P('B004KPKWKY')}, and the Owl & Fox shape sorter is {P('B0CL4Z88Y6')}.",
 s, [("Why are wooden toys popular this Christmas?", "UK searches for wooden toys rose 194% this year: parents want toys that last, need no batteries and look nice in the house."),
     ("What age are wooden toys best for?", "Shape sorters and stackers from 6–12 months, train sets from 18 months, play kitchens and dolls houses from 3."),
     ("Is BRIO compatible with other wooden railways?", "Yes, BRIO track fits most wooden railway brands, so you can add to it every Christmas.")],
 [("best gifts for 1 year olds", "best-gifts-for-1-year-olds-2026"), ("best gifts for 2 year olds", "best-gifts-for-2-year-olds-2026"), ("trending toys 2026", "trending-toys-christmas-2026-uk")], K)

# 2 gifts for 7 year old boys (age-grid gap)
s = [("LEGO Minecraft Chicken Farm 21585", "B0FPXDBPSZ", "Under £15", "great", "LEGO for 7+."),
     ("Pokémon TCG booster pack and rare card bundle", "B0BZZ8ZNQ8", "Collectors", "great", "Booster packs plus a rare card."),
     ("Nerf Elite 2.0 Ranger PD-5", "B09D7CWQ3R", "Action", "good", "5-barrel blaster with darts."),
     ("Inspireyes kids' walkie talkies, rechargeable 2-pack", "B0CH9NS2VH", "Outdoors", "good", "Rechargeable pair."),
     ("Beyblade X Sneak Attack battle set with stadium", "B0G7KXGVSR", "Playground craze", "great", "Two tops and an arena."),
     ("Transforming remote control car / robot", "B0F9Z52RS1", "RC on a budget", "good", "Car that turns into a robot."),
     ("LEGO Marvel Spider-Man vs Doc Ock mech battle 76338", "B0FPXFPLRZ", "Superheroes", "good", "Two mechs, 6+."),
     ("UNGLINGA 50+ science experiments kit", "B0BHLHQ91M", "Science", "good", "50+ experiments.")]
page("gifts-for-7-year-old-boys-uk", "Gifts for 7 year old boys UK 2026",
 "Best Christmas Presents for 7 Year Old Boys UK 2026 (Prices Checked {{checked}})",
 "Gifts for 7 year old boys on Amazon UK: LEGO Minecraft, Pokémon cards, Beyblade X, Nerf, walkie talkies, Spider-Man LEGO, science kit. Prices checked every morning.",
 f"the best Christmas present for a 7 year old boy is Beyblade X ({P('B0G7KXGVSR')}) or LEGO Minecraft Chicken Farm ({P('B0FPXDBPSZ')}); for a collector, a Pokémon card bundle is {P('B0BZZ8ZNQ8')}.",
 s, [("What are 7 year old boys into in 2026?", "Beyblade X, Pokémon cards, Minecraft, Nerf and Spider-Man top the lists, plus anything with a remote control."),
     ("What should I spend on a 7 year old?", "£15–£35 covers most of the favourites here; LEGO and Pokémon are the easiest under £15.")],
 [("gifts for 6 year old boys", "gifts-for-6-year-old-boys-uk"), ("gifts for 8 year old boys", "gifts-for-8-year-old-boys-uk"), ("gifts for 7 year old girls", "gifts-for-7-year-old-girls-uk")], K,
 extra="SHOPBYAGE")

# 3 stocking fillers teenage boys
s = [("Anker 10,000mAh power bank", "B0D4MDHB21", "Useful", "great", "Charges a phone about twice."),
     ("Soundcore by Anker P20i wireless earbuds", "B0BTYCRJSS", "Earbuds under £20", "great", "Big bass, long battery."),
     ("Logitech G502 HERO gaming mouse", "B07GS6ZB7T", "Gamers", "great", "One of the best-selling gaming mice."),
     ("OIVO PS5 controller charging station", "B08S3FMVV7", "PS5 owners", "good", "Charges two DualSense pads."),
     ("Carhartt A18 knit beanie", "B002G9UDYG", "Clothing", "great", "The beanie teens actually wear."),
     ("Rubik's Cube 3x3", "B092W8MTSV", "Under £10", "good", "The original."),
     ("Xootz 17-inch mini skateboard", "B0C2YT25QH", "Outdoors", "good", "Penny-style cruiser."),
     ("KSIPZE 30m LED strip lights", "B08H1TRGLQ", "Bedroom", "good", "Music sync, app control.")]
page("stocking-fillers-for-teenage-boys-uk", "Stocking fillers for teenage boys UK 2026",
 "Stocking Fillers for Teenage Boys UK 2026: 8 Ideas Under £20 (Prices Checked {{checked}})",
 "Stocking fillers for teenage boys on Amazon UK, all around £20 or less: power bank, Soundcore earbuds, Logitech G502 mouse, PS5 charging station, Carhartt beanie, LED lights. Prices checked every morning.",
 f"the stocking fillers teenage boys use most are a power bank ({P('B0D4MDHB21')}), cheap wireless earbuds (Soundcore P20i, {P('B0BTYCRJSS')}) and a Carhartt beanie ({P('B002G9UDYG')}); gamers want a Logitech G502 mouse ({P('B07GS6ZB7T')}).",
 s, [("What do teenage boys want in their stocking?", "Things for their phone and games (power bank, earbuds, controller charger) and one piece of clothing they'd actually wear."),
     ("How much should a teenager's stocking cost?", "Most families spend £30–£60 on the whole stocking; everything here is about £20 or less.")],
 [("gifts for teenage boys", "gifts-for-teenage-boys-2026"), ("stocking fillers for men", "stocking-fillers-for-men"), ("stocking fillers for teenage girls", "stocking-fillers-for-teenage-girls-uk")], G)

# 4 stocking fillers teenage girls
s = [("Sol de Janeiro Cheirosa 62 hair and body mist (90ml)", "B09W18N3GT", "The one they want", "great", "Bum Bum Cream scent."),
     ("Charlotte Tilbury Pillow Talk lip cheat liner", "B0170K52PU", "Make-up", "great", "Best-selling lip liner."),
     ("Wonderskin lip stain peel-off masque", "B0B9YHX8DX", "TikTok favourite", "good", "Long-lasting tint."),
     ("COSRX Advanced Snail 96 Mucin essence", "B00PBX3L7K", "Skincare", "great", "K-beauty bestseller."),
     ("Fluffy slipper socks", "B0FD39T7S1", "Cosy", "good", "Sherpa-style socks."),
     ("Claw hair clips, 8-pack", "B0D46GXJRW", "Under £10", "good", "Matte double-row clips."),
     ("JLab Pop Party mini Bluetooth speaker", "B0F39HFT56", "Bedroom", "good", "Small, loud, 8h+."),
     ("Instax Square film, 2 x 10 shots", "B0DPQNQLXM", "Instax owners", "good", "Square format film.")]
page("stocking-fillers-for-teenage-girls-uk", "Stocking fillers for teenage girls UK 2026",
 "Stocking Fillers for Teenage Girls UK 2026: 8 Ideas Under £25 (Prices Checked {{checked}})",
 "Stocking fillers for teenage girls on Amazon UK: Sol de Janeiro mist, Charlotte Tilbury Pillow Talk liner, Wonderskin lip stain, COSRX snail essence, slipper socks, claw clips, mini speaker. Prices checked every morning.",
 f"the stocking filler most teenage girls ask for is a Sol de Janeiro mist (Cheirosa 62, {P('B09W18N3GT')}); a Charlotte Tilbury Pillow Talk liner is {P('B0170K52PU')}, and claw clips are {P('B0D46GXJRW')}.",
 s, [("What beauty brands do teenage girls want in 2026?", "Sol de Janeiro, Charlotte Tilbury, Wonderskin and K-beauty skincare like COSRX."),
     ("Is Sol de Janeiro cheaper on Amazon?", "Often, yes: check the card for today's Amazon price and our price history.")],
 [("gifts for teenage girls", "gifts-for-teenage-girls-2026"), ("beauty stocking fillers", "beauty-stocking-fillers-uk"), ("stocking fillers for teenage boys", "stocking-fillers-for-teenage-boys-uk")], G)

# 5 Spider-Man toys
s = [("LEGO Marvel Spider-Man vs Doc Ock mech battle 76338", "B0FPXFPLRZ", "Best under £20", "great", "Ages 6+."),
     ("Spidey and His Amazing Friends Web Crawler", "B0CCQF1M9M", "Pre-schoolers", "great", "Spidey figure and vehicle."),
     ("Spidey and His Amazing Friends Friends n Foes pack", "B0CP481DTZ", "Figure set", "good", "Heroes and villains."),
     ("LEGO Marvel Hulkbuster vs Hulk 76343", "B0FPXFWSHG", "Marvel fans 9+", "good", "Bigger Marvel build."),
     ("Marvel's Spider-Man 2 (PS5)", "B0C7WMBJ3Z", "Older kids and teens", "good", "PEGI 16."),
     ("Oral-B Pro Kids electric toothbrush with Spider-Man stickers", "B0C142MV9W", "Practical", "good", "Makes brushing fun.")]
page("spider-man-toys-uk", "Spider-Man toys UK 2026: best Spider-Man gifts",
 "Spider-Man Toys UK 2026: LEGO, Spidey & PS5 (Prices Checked {{checked}})",
 "Spider-Man toy searches are up 117% this year. Best Spider-Man toys on Amazon UK: LEGO Spider-Man vs Doc Ock, Spidey and His Amazing Friends Web Crawler, figure packs, Spider-Man 2 for PS5. Prices checked every morning.",
 f"for ages 3–5, the Spidey Web Crawler is {P('B0CCQF1M9M')}; for 6+, LEGO Spider-Man vs Doc Ock is {P('B0FPXFPLRZ')}; teens with a PS5 want Marvel's Spider-Man 2 ({P('B0C7WMBJ3Z')}).",
 s, [("What age is Spidey and His Amazing Friends for?", "3–6: it's the Disney Junior pre-school show, so the toys are chunky and simple."),
     ("Is Spider-Man 2 on PS5 suitable for kids?", "It's rated PEGI 16, so it's for older teens.")],
 [("gifts for 5 year old boys", "gifts-for-5-year-old-boys-uk"), ("gifts for 7 year old boys", "gifts-for-7-year-old-boys-uk"), ("trending toys 2026", "trending-toys-christmas-2026-uk")], K)

# 6 kids craft kits
s = [("iKidiki slime making kit", "B0D8PRL2BR", "Slime", "great", "Ages 6–12."),
     ("Hysagtek bracelet making kit, 66 pieces", "B0BN2SLWY1", "Jewellery", "great", "Charms and gift box."),
     ("Lip balm making kit (ages 8+)", "B0967XW5XX", "Pamper craft", "good", "Make three lip balms."),
     ("GALT Nail Designer kit", "B00IRFM4V8", "Nails", "good", "Ages 7+."),
     ("National Geographic glow-in-the-dark crystal growing kit", "B0F98634C7", "Science craft", "great", "Grow crystals."),
     ("Diamond painting kits, 9 pack", "B0DCY8ZHLC", "Quiet time", "good", "Nine small pictures."),
     ("Crayola Inspiration Art Case, 140 pieces", "B00CI6J5JQ", "Art set", "great", "Crayons, pencils, markers."),
     ("Secret journal with magic pen", "B0GV56HRX9", "Writers", "good", "Lock and key.")]
page("kids-craft-kits-uk", "Best craft kits for kids UK 2026: slime, bracelets, crystals",
 "Best Craft Kits for Kids UK 2026: Slime, Bracelets, Crystals (Prices Checked {{checked}})",
 "Slime and craft sets are among 2026's fastest-rising toy searches. Best craft kits for kids on Amazon UK: slime kit, bracelet kit, lip balm kit, nail kit, crystal growing, diamond painting, Crayola art case. Prices checked every morning.",
 f"the most popular craft kit this Christmas is a slime kit ({P('B0D8PRL2BR')}); for ages 7–12, a bracelet making kit is {P('B0BN2SLWY1')} and the Crayola 140-piece art case is {P('B00CI6J5JQ')}.",
 s, [("What age are slime kits for?", "Most are 6+; supervise younger children and keep slime off carpets."),
     ("What's a good craft gift for a 10 year old?", "Bracelet making, lip balm or nail kits for makers; the crystal growing kit for kids who like science.")],
 [("stem gifts for kids", "stem-gifts-for-kids"), ("gifts for 8 year old girls", "gifts-for-8-year-old-girls-uk"), ("christmas gifts for kids under £20", "christmas-gifts-for-kids-under-20")], K)

# 7 Sony XM5 vs XM6
s = [("Sony WH-1000XM5", "B09Y2MYL5C", "Best value", "great", "Still excellent noise cancelling."),
     ("Sony WH-1000XM6", "B0F2TT8Q7M", "Newest", "good", "2025 model, folds again.")]
page("sony-wh-1000xm5-vs-xm6-uk", "Sony WH-1000XM5 vs XM6 UK: which to buy?",
 "Sony WH-1000XM5 vs XM6 UK: Is the XM6 Worth the Extra? (Prices Checked {{checked}})",
 "Sony WH-1000XM5 vs WH-1000XM6: noise cancelling, design and today's Amazon UK prices compared, with a clear answer on which to buy.",
 f"on Amazon UK today the WH-1000XM5 is {P('B09Y2MYL5C')} and the WH-1000XM6 is {P('B0F2TT8Q7M')}. Buy the XM5 unless you want the very best noise cancelling and a case that folds smaller: the XM6 is better, but not by as much as the price gap.",
 s, [("Is the Sony XM6 better than the XM5?", "Yes: stronger noise cancelling, improved call quality and a folding design. The XM5 is still one of the best headphones you can buy."),
     ("Will the XM6 be cheaper in the Boxing Day sale?", "Possibly; our price page for each shows the lowest price we've tracked, so you can see if today is a good price."),
     ("Which is better for travel?", "The XM6, because it folds flat into a smaller case.")],
 [("Sony headphones deals", "sony-headphones-deals-uk"), ("noise-cancelling headphones deals", "noise-cancelling-headphones-deals-uk"), ("AirPods Pro 3 vs Sony WF-1000XM5", "airpods-pro-3-vs-sony-wf-1000xm5-uk")], TECH + ("headphones",))

# 8 AirPods Pro 3 vs WF-1000XM5
s = [("Apple AirPods Pro 3", "B0FQF32239", "iPhone owners", "great", "Heart-rate sensing, Live Translation."),
     ("Sony WF-1000XM5", "B0C4TLFZSZ", "Android owners", "great", "Excellent noise cancelling, LDAC.")]
page("airpods-pro-3-vs-sony-wf-1000xm5-uk", "AirPods Pro 3 vs Sony WF-1000XM5 UK: which to buy?",
 "AirPods Pro 3 vs Sony WF-1000XM5 UK: Which Is Better? (Prices Checked {{checked}})",
 "AirPods Pro 3 vs Sony WF-1000XM5: noise cancelling, sound, phone compatibility and today's Amazon UK prices compared.",
 f"on Amazon UK today AirPods Pro 3 are {P('B0FQF32239')} and Sony WF-1000XM5 are {P('B0C4TLFZSZ')}. With an iPhone, get AirPods Pro 3 (seamless switching, Find My, Live Translation); with Android, get the Sony.",
 s, [("Which has better noise cancelling?", "Both are top tier; most reviewers rate them close, so choose by your phone."),
     ("Do AirPods Pro 3 work with Android?", "Yes for music and calls, but you lose most of the Apple features."),
     ("Which is cheaper right now?", "See the cards: prices update every morning.")],
 [("AirPods Pro deals", "airpods-pro-deals-uk"), ("wireless earbuds deals", "wireless-earbuds-deals-uk"), ("Sony XM5 vs XM6", "sony-wh-1000xm5-vs-xm6-uk")], TECH + ("headphones",))

# 9 Roborock vs Dreame
s = [("Dreame L40 Ultra AE robot vacuum and mop", "B0FJ2FWR8B", "Best value all-rounder", "great", "19,000Pa, self-emptying dock."),
     ("Roborock Qrevo S Pro robot vacuum and mop", "B0GHJVJWDH", "Roborock pick", "great", "18,500Pa, mop-washing dock."),
     ("Dreame L10s Ultra Gen 3", "B0G1BFSX3M", "Cheapest Ultra dock", "good", "25,000Pa."),
     ("Roborock Q7 M5", "B0HN76YSJQ", "Under £200", "good", "10,000Pa vacuum and mop."),
     ("Roborock Saros 20", "B0G52DYFVW", "Flagship", "good", "36,000Pa.")]
page("roborock-vs-dreame-uk", "Roborock vs Dreame UK: which robot vacuum to buy?",
 "Roborock vs Dreame UK 2026: Which Robot Vacuum? (Prices Checked {{checked}})",
 "Roborock vs Dreame robot vacuums compared with today's Amazon UK prices: Dreame L40 Ultra AE, Roborock Qrevo S Pro, Dreame L10s Ultra Gen 3, Roborock Q7 M5, Saros 20.",
 f"for most homes the best value is the Dreame L40 Ultra AE ({P('B0FJ2FWR8B')}); the closest Roborock is the Qrevo S Pro ({P('B0GHJVJWDH')}). Under £200, the Roborock Q7 M5 is {P('B0HN76YSJQ')}.",
 s, [("Is Roborock or Dreame better?", "Both make excellent robots; Dreame usually gives more suction and dock features for the money, Roborock has the more polished app."),
     ("Do I need a self-emptying dock?", "If you want to forget about it for weeks, yes; the Ultra docks also wash and dry the mops.")],
 [("robot vacuum deals", "robot-vacuum-deals-uk"), ("Shark vs Dyson cordless", "shark-vs-dyson-cordless"), ("smart home gifts", "smart-home-gifts-uk")], ("home", "tech"))

# 10 last-minute for wife
s = [("Fujifilm instax mini 12 instant camera", "B0BV38RWKK", "Fun gift", "great", "Prints photos instantly."),
     ("Charlotte Tilbury Matte Revolution lipstick, Pillow Talk", "B071CWB3CL", "Beauty", "great", "The best-known nude."),
     ("Sol de Janeiro Cheirosa 68 hair and body mist", "B0B1HB719V", "Scent", "great", "90ml."),
     ("Bedsure sherpa wearable blanket hoodie", "B08CK1Q29J", "Cosy", "good", "Oversized and warm."),
     ("isotoner popcorn mule slippers", "B075JF76PY", "Slippers", "good", "Soft and warm."),
     ("Lindt Lindor Silver assorted truffles 600g", "B0CFTYNC77", "Chocolate", "good", "Big box."),
     ("YSL Libre Eau de Parfum 90ml", "B0C6H16JQD", "Splurge", "good", "Bestselling perfume.")]
LM = ("Order by the delivery date Amazon shows on the product page: Prime members get free fast delivery on items marked Prime, and many items still arrive next day. "
      "If you're past the last delivery date, see [Christmas gift cards](/guides/gift-cards-christmas-uk/) and our [last posting dates](/guides/christmas-last-posting-dates-2026-uk/).")
page("last-minute-christmas-gifts-for-wife-uk", "Last-minute Christmas gifts for your wife UK 2026",
 "Last-Minute Christmas Gifts for Wife UK 2026: Fast Amazon Delivery (Prices Checked {{checked}})",
 "Last-minute Christmas gifts for your wife on Amazon UK with fast Prime delivery: instax mini 12, Charlotte Tilbury Pillow Talk, Sol de Janeiro, blanket hoodie, slippers, Lindt, YSL Libre. Prices checked every morning.",
 f"a last-minute gift she'll love: an instax mini 12 camera ({P('B0BV38RWKK')}), Charlotte Tilbury Pillow Talk lipstick ({P('B071CWB3CL')}) or YSL Libre ({P('B0C6H16JQD')}). Check the delivery date on Amazon before you order.",
 s, [("Can I still get a Christmas present delivered in time?", "Yes, for Prime items with next-day delivery until Amazon's last order dates; the product page shows the exact arrival date for your postcode."),
     ("What's a good last-minute gift for my wife?", "Something she'd buy herself: her perfume, a Pillow Talk lipstick or a cosy blanket hoodie, plus chocolate.")],
 [("best Christmas gifts for wife", "best-christmas-gifts-for-wife-2026"), ("last-minute Christmas gifts", "last-minute-christmas-gifts-uk"), ("last-minute gifts for him", "last-minute-christmas-gifts-for-him-uk")], G, extra=LM)

# 11 last-minute for him
s = [("Apple AirPods 4 with Active Noise Cancellation", "B0DGHYDYJL", "Tech", "great", "With ANC."),
     ("Glenfiddich 12 Year Old single malt, 70cl", "B00871CV56", "Whisky", "great", "Classic single malt."),
     ("Victorinox Spartan Swiss Army knife", "B001U552GQ", "Keeps forever", "great", "12 functions."),
     ("Philips Multigroom 3000 7-in-1 trimmer", "B0F79XWF8H", "Grooming", "good", "Beard, hair and body."),
     ("Michael Paul hooded dressing gown", "B0FM8G8X3V", "Cosy", "good", "Super soft."),
     ("Dunlop Winston II slippers", "B00QS9TZ76", "Slippers", "good", "Padded classic."),
     ("Apple AirTag (2nd generation)", "B0GJTCB2QM", "For keys", "good", "Find My tracker.")]
page("last-minute-christmas-gifts-for-him-uk", "Last-minute Christmas gifts for him UK 2026",
 "Last-Minute Christmas Gifts for Him UK 2026: Fast Amazon Delivery (Prices Checked {{checked}})",
 "Last-minute Christmas gifts for him on Amazon UK with fast Prime delivery: AirPods 4, Glenfiddich 12, Swiss Army knife, Philips Multigroom, dressing gown, slippers, AirTag. Prices checked every morning.",
 f"a last-minute gift for him: AirPods 4 with ANC ({P('B0DGHYDYJL')}), Glenfiddich 12 ({P('B00871CV56')}) or a Victorinox Spartan Swiss Army knife ({P('B001U552GQ')}). Check the delivery date on Amazon before you order.",
 s, [("What can I get him at the last minute?", "Whisky, AirPods, a trimmer or a good knife: all things men use, all on Prime."),
     ("Is a gift card OK for a husband or boyfriend?", "Yes if it's for something he loves (games, coffee, Apple); pair it with a small physical gift.")],
 [("what to get my husband for Christmas", "what-to-get-my-husband-for-christmas"), ("Christmas gifts for men", "christmas-gifts-for-men-2026"), ("last-minute gifts for your wife", "last-minute-christmas-gifts-for-wife-uk")], G, extra=LM)

# 12 kids headphones
s = [("iClever BTH22 wireless kids' headphones", "B0CMXHX49W", "Best wireless", "great", "Volume limited, 60h battery."),
     ("EarFun kids' wired headphones, 85dB limit", "B0D2P5V6QT", "Under £10", "great", "Hearing-safe wired pair."),
     ("iClever BTH12 kids' headphones with LED lights", "B0895PBJCQ", "Light-up", "good", "Volume limited."),
     ("JBL Tune 520BT wireless on-ear headphones", "B0BYWMLVG1", "Older kids", "good", "For 10+ (no volume limit).")]
page("kids-headphones-deals-uk", "Best kids' headphones UK 2026 (volume limited)",
 "Best Kids' Headphones UK 2026: Volume-Limited Picks (Prices Checked {{checked}})",
 "Best kids' headphones on Amazon UK with volume limits: iClever BTH22 wireless, EarFun wired 85dB, iClever light-up, JBL Tune 520BT for older kids. Prices checked every morning.",
 f"the best kids' headphones for most children are the iClever BTH22 wireless ({P('B0CMXHX49W')}); the cheapest safe pair is the EarFun wired 85dB ({P('B0D2P5V6QT')}).",
 s, [("What volume limit should kids' headphones have?", "85dB is the usual safe limit for children; check the box says volume limited."),
     ("Do kids' headphones work with a tablet?", "Yes: Bluetooth pairs with any tablet; the wired pair needs a headphone socket or adapter.")],
 [("best tablet for kids", "best-tablet-for-kids-uk"), ("Yoto vs Toniebox", "yoto-vs-toniebox-uk"), ("christmas gifts for kids under £20", "christmas-gifts-for-kids-under-20")], ("kids", "tech"))

# 13 gaming gifts under £25
s = [("Logitech G502 HERO gaming mouse", "B07GS6ZB7T", "PC gamers", "great", "25K sensor."),
     ("Razer Kraken X Lite gaming headset", "B07XC936P8", "Headset", "great", "Ultralight, wired."),
     ("OIVO PS5 controller charging station", "B08S3FMVV7", "PS5", "great", "2 controllers."),
     ("PowerA twin charging station for PS5", "B09C6D1C7C", "PS5 (brand name)", "good", "Officially licensed."),
     ("PlayStation Store gift card £20", "B00GUXZUSS", "PS5 credit", "good", "UK accounts only."),
     ("Roblox gift card, 1,000 Robux", "B081KHS89M", "Roblox", "great", "Digital code."),
     ("Fortnite eGift card", "B0FFSNTC33", "Fortnite", "good", "Delivered by email.")]
page("gaming-gifts-under-25-uk", "Gaming gifts under £25 UK 2026",
 "Gaming Gifts Under £25 UK 2026: Mice, Headsets, PS5 Chargers (Prices Checked {{checked}})",
 "Gaming gifts under £25 on Amazon UK: Logitech G502 mouse, Razer Kraken X Lite, PS5 controller charging stations, PlayStation Store, Roblox and Fortnite gift cards. Prices checked every morning.",
 f"the best gaming gift under £25 is the Logitech G502 HERO mouse ({P('B07GS6ZB7T')}) for PC, or a PS5 controller charging station ({P('B08S3FMVV7')}); for Roblox fans, 1,000 Robux is {P('B081KHS89M')}.",
 s, [("What do gamers want for Christmas under £25?", "A better mouse or headset, a charging dock, or credit for the game they play most."),
     ("Do PlayStation gift cards work on any account?", "UK PlayStation Store cards only work on UK accounts.")],
 [("gifts for gamers", "gifts-for-gamers-uk"), ("PS5 games deals", "ps5-games-deals-uk"), ("stocking fillers for teenage boys", "stocking-fillers-for-teenage-boys-uk")], ("christmas", "gaming"))

# 14 gift cards
s = [("Amazon gift card in a gift box", "B0H1D75ML5", "Most flexible", "great", "Spend on almost anything."),
     ("Xbox gift card, £70", "B07VDGW9TW", "Discounted", "great", "£70 of credit for less: check today's price."),
     ("Apple gift card (by post)", "B0DHVD1PZ4", "Apple fans", "good", "App Store, iCloud, Apple products."),
     ("PlayStation Plus Essential 12 months", "B0B27N737Y", "PS5", "good", "Online play and monthly games."),
     ("Roblox gift card, 1,000 Robux", "B081KHS89M", "Kids", "great", "Digital code."),
     ("Netflix gift card (by post)", "B08J8WC3RG", "Streaming", "good", "Choose the value."),
     ("Costa Coffee gift card", "B099B2YKRS", "Coffee", "good", "By post.")]
page("gift-cards-christmas-uk", "Christmas gift cards UK 2026: Amazon, Xbox, Apple, PlayStation",
 "Christmas Gift Cards UK 2026: Amazon, Xbox, Apple, PlayStation (Checked {{checked}})",
 "The best Christmas gift cards on Amazon UK, including a discounted £70 Xbox card, Amazon gift box, Apple, PlayStation Plus, Roblox, Netflix and Costa. Digital codes arrive by email. Checked every morning.",
 f"the most flexible gift card is an Amazon gift card; the best deal today is the £70 Xbox gift card at {P('B07VDGW9TW')}. Digital codes (Roblox, Fortnite) arrive by email, so they work even on Christmas Eve.",
 s, [("Which gift cards arrive instantly?", "Digital codes (Roblox, Fortnite and Amazon's own e-gift cards) arrive by email; physical cards come by post, so check the delivery date."),
     ("Are discounted gift cards on Amazon real?", "When sold by Amazon, yes: check the seller on the product page.")],
 [("last-minute Christmas gifts", "last-minute-christmas-gifts-uk"), ("gaming gifts under £25", "gaming-gifts-under-25-uk"), ("last-minute gifts for him", "last-minute-christmas-gifts-for-him-uk")], ("christmas", "gifts"))

# ---- Shop-by-age row: add 7 boys, refresh everywhere
AGES = [("1", "best-gifts-for-1-year-olds-2026"), ("2", "best-gifts-for-2-year-olds-2026"), ("3", "best-toys-for-3-year-olds-2026"), ("3 boys", "gifts-for-3-year-old-boys-uk"), ("3 girls", "gifts-for-3-year-old-girls-uk"),
 ("4", "best-gifts-for-4-year-olds-2026"), ("4 boys", "gifts-for-4-year-old-boys-uk"), ("4 girls", "gifts-for-4-year-old-girls-uk"), ("5", "best-toys-for-5-year-olds-2026"), ("5 boys", "gifts-for-5-year-old-boys-uk"), ("5 girls", "gifts-for-5-year-old-girls-uk"),
 ("6 boys", "gifts-for-6-year-old-boys-uk"), ("6 girls", "best-gifts-for-6-year-old-girls-2026"), ("7", "best-gifts-for-7-year-olds-2026"), ("7 boys", "gifts-for-7-year-old-boys-uk"), ("7 girls", "gifts-for-7-year-old-girls-uk"),
 ("8", "best-toys-for-8-year-olds-2026"), ("8 boys", "gifts-for-8-year-old-boys-uk"), ("8 girls", "gifts-for-8-year-old-girls-uk"), ("9 boys", "gifts-for-9-year-old-boys-uk"), ("9 girls", "gifts-for-9-year-old-girls-uk"),
 ("10", "best-gifts-for-10-year-olds-2026"), ("10 boys", "gifts-for-10-year-old-boys-uk"), ("10 girls", "gifts-for-10-year-old-girls-uk"), ("11 boys", "gifts-for-11-year-old-boys-uk"), ("11 girls", "gifts-for-11-year-old-girls-uk"),
 ("12 boys", "gifts-for-12-year-old-boys-uk"), ("12 girls", "gifts-for-12-year-old-girls-uk"), ("teen boys", "gifts-for-teenage-boys-2026"), ("teen girls", "gifts-for-teenage-girls-2026")]
ROW = "Shop by age: " + " · ".join(f"[{t}](/guides/{s}/)" for t, s in AGES)
n = 0
for f in glob.glob("content/posts/*.json"):
    p = json.load(open(f)); b = p.get("body", "")
    nb = b.replace("SHOPBYAGE", ROW)
    nb = re.sub(r"Shop by age: .*", lambda m: ROW, nb)
    if nb != b: p["body"] = nb; json.dump(p, open(f, "w"), indent=2, ensure_ascii=False); n += 1
print("new pages:", len(NEW), NEW); print("shop-by-age rows refreshed:", n)
