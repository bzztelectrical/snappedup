# 22 Dec: first batch from the full autocomplete sweep (942 Google UK searches, 603 buying-intent gaps; owner 09:15 "there should be way more").
# Comparisons only use facts from Amazon's own listing titles, our daily prices and well-established product facts. Prices dated 21-22 Dec.
# Rejected: Meta Quest 3 vs 3S (Amazon listings £940 / £625 are marked-up resellers).
exec(open("tools/_hdr1218b.py").read())
NEW = []
def cmp(slug, title, seo, desc, short, rows, picks, faqs, see, tags):
    page(slug, title, seo, desc, short, picks, faqs, see, tags)
    p = json.load(open(f"content/posts/guide-{slug}.json"))
    tbl = "| | " + " | ".join(r[0] for r in rows[0:1]) + "\n"
    head = rows[0]; body_rows = rows[1:]
    tbl = "| " + " | ".join(head) + " |\n|" + "---|" * len(head) + "\n" + "\n".join("| " + " | ".join(r) + " |" for r in body_rows)
    p["body"] = "## Side by side\n\n" + tbl + "\n\n" + p["body"]
    p["date"] = p["updated"] = "2026-12-22"
    json.dump(p, open(f"content/posts/guide-{slug}.json", "w"), indent=2, ensure_ascii=False)
def lst(slug, title, seo, desc, short, picks, faqs, see, tags):
    page(slug, title, seo, desc, short, picks, faqs, see, tags)
    p = json.load(open(f"content/posts/guide-{slug}.json")); p["date"] = p["updated"] = "2026-12-22"
    json.dump(p, open(f"content/posts/guide-{slug}.json", "w"), indent=2, ensure_ascii=False)

cmp("kindle-scribe-colorsoft-vs-remarkable-paper-pro-uk", "Kindle Scribe Colorsoft vs reMarkable Paper Pro (UK): which colour paper tablet?",
    "Kindle Scribe Colorsoft vs reMarkable Paper Pro UK: Price {{p:B0FC1RMLVN}} vs {{p:B0DG9ZXWMK}} (Checked {{checked}})",
    "Kindle Scribe Colorsoft vs reMarkable Paper Pro in the UK: screen, books, notes and today's Amazon prices side by side.",
    f"the Kindle Scribe Colorsoft is the better buy for most people: it's cheaper ({P('B0FC1RMLVN')} for 32GB vs {P('B0DG9ZXWMK')} for the reMarkable Paper Pro with Marker Plus) and it's also a full Kindle for books. Choose the reMarkable if you only want a distraction-free notebook and prefer its bigger 11.8\" screen and writing feel",
    [["", "Kindle Scribe Colorsoft", "reMarkable Paper Pro"], ["Screen", "11\" colour paper-like", "11.8\" colour paper tablet"], ["Pen", "Included", "Marker Plus (in this bundle)"],
     ["Kindle books", "Yes, the whole Kindle store", "No built-in ebook store"], ["Storage", "32GB or 64GB", "64GB"], ["Amazon UK today", P('B0FC1RMLVN') + " (32GB)", P('B0DG9ZXWMK')]],
    [("Amazon Kindle Scribe Colorsoft 32GB", "B0FC1RMLVN", "Best for most people", "great", "Reading and notes in one."),
     ("Amazon Kindle Scribe Colorsoft 64GB", "B0FC1ZVDRM", "More storage", "good", "For big PDF libraries."),
     ("reMarkable Paper Pro with Marker Plus", "B0DG9ZXWMK", "Best pure notebook", "good", "Bigger screen, no ebook store."),
     ("Amazon Kindle Scribe (black and white)", "B0FC1XB22K", "Cheaper option", "good", "No colour.")],
    [("Is the Kindle Scribe Colorsoft better than the reMarkable Paper Pro?", "For reading plus notes, yes: it has the Kindle store and costs less. For handwriting only, the reMarkable is the more focused notebook with a slightly bigger screen."),
     ("Can you read Kindle books on a reMarkable?", "Not from the Kindle store. You can load your own PDFs and ePubs without DRM, but there's no built-in bookshop."),
     ("Will they be cheaper in the Boxing Day sale?", "The Kindle Scribe Colorsoft dropped from £629.99 to £439.99 (64GB) in our tracking between 7 and 19 December, so it's already well below its launch price. See [Boxing Day vs Black Friday prices](/guides/boxing-day-vs-black-friday-prices-uk/).")],
    [("Kindle Scribe Colorsoft deals", "kindle-scribe-colorsoft-deals-uk"), ("reMarkable deals", "remarkable-tablet-deals-uk"), ("Kindle Scribe vs Scribe Colorsoft", "kindle-scribe-vs-scribe-colorsoft-uk")], ("tech",))

cmp("amazon-kids-tablet-8-vs-11-uk", "Amazon Kids Tablet 8 vs 11 (UK): which should you buy?",
    "Amazon Kids Tablet 8 vs 11 UK: {{p:B0FLB5ZSS2}} vs {{p:B0F5FB22YS}} (Checked {{checked}})",
    "Amazon Kids Tablet 8 vs Kids Tablet 11 in the UK: screen, ages and today's Amazon prices side by side.",
    f"for under-6s, the Kids Tablet 8 ({P('B0FLB5ZSS2')}) is enough and more portable. For 6-12 year olds who'll watch and read a lot, the Kids Tablet 11 ({P('B0F5FB22YS')}) has a much sharper 11\" 2.5K screen and is worth the extra",
    [["", "Kids Tablet 8", "Kids Tablet 11"], ["Screen", "8.7\" HD", "11\" 2.5K"], ["Ages (per Amazon)", "3+ and 6+ editions", "6+"], ["Amazon UK today", P('B0FLB5ZSS2'), P('B0F5FB22YS')]],
    [("Amazon Kids Tablet 8, Ages 3+ (PAW Patrol)", "B0FLB5ZSS2", "Best for little ones", "good", "Kid-proof case included."),
     ("Amazon Kids Tablet 8, Ages 6+", "B0FL9S3163", "Older kids, smaller budget", "good", "Same screen, older-kid case."),
     ("Amazon Kids Tablet 11, Ages 6+", "B0F5FB22YS", "Best screen", "great", "11\" 2.5K display.")],
    [("Which Amazon Kids tablet is best?", "The Kids Tablet 11 for children 6 and up, the Kids Tablet 8 for younger children or if budget matters most."),
     ("Do Amazon Kids tablets include a case?", "Yes, the Kids editions come with a kid-proof case and Amazon's worry-free guarantee; check the listing for the current terms.")],
    [("Amazon Kids tablet deals", "amazon-kids-tablet-deals-uk"), ("Best tablet for kids", "best-tablet-for-kids-uk"), ("iPad for kids", "ipad-for-kids-uk")], ("tech", "kids"))

cmp("echo-show-5-vs-8-vs-11-uk", "Echo Show 5 vs 8 vs 11 (UK): which Echo Show should you buy?",
    "Echo Show 5 vs 8 vs 11 UK: From {{p:B09B2R18PG}} (Checked {{checked}})",
    "Echo Show 5 vs Echo Show 8 vs Echo Show 11 in the UK: screen size, best room and today's Amazon prices side by side.",
    f"the Echo Show 5 ({P('B09B2R18PG')}) is the bedside alarm clock, the Echo Show 8 ({P('B0BLS36M5R')}) is the best all-rounder for a kitchen, and the Echo Show 11 ({P('B0DTQM7MHB')}) is for watching video and video calls",
    [["", "Echo Show 5", "Echo Show 8", "Echo Show 11"], ["Screen", "5.5\" compact", "8\" HD", "11\" Full HD"], ["Best for", "Bedside", "Kitchen", "Video and calls"], ["Amazon UK today", P('B09B2R18PG'), P('B0BLS36M5R'), P('B0DTQM7MHB')]],
    [("Amazon Echo Show 5 (newest gen)", "B09B2R18PG", "Bedside", "good", "Alarm clock with a screen."),
     ("Echo Show 8 (3rd gen)", "B0BLS36M5R", "Best all-rounder", "great", "Kitchen favourite."),
     ("Amazon Echo Show 11 (newest gen)", "B0DTQM7MHB", "Best for video", "good", "Full HD 11\" screen."),
     ("Amazon Echo Show 5 Kids", "B09KJ4ZDD3", "For children", "good", "Kid-tuned Alexa.")],
    [("Which Echo Show is best?", "The Echo Show 8 for most homes; the 5 for a bedroom; the 11 if you'll watch a lot of video."),
     ("Is the Echo Show 11 worth it over the 8?", "Only if you'll use the bigger Full HD screen for video or calls; otherwise the 8 does everything else for less.")],
    [("Echo Show deals", "echo-show-deals-uk"), ("Which Echo Show to buy", "which-echo-show-to-buy-uk"), ("Boxing Day Echo deals", "boxing-day-echo-deals-uk")], ("tech",))

cmp("fire-tv-cube-vs-fire-tv-stick-4k-max-uk", "Fire TV Cube vs Fire TV Stick 4K Max (UK): is the Cube worth double?",
    "Fire TV Cube vs Fire TV Stick 4K Max UK: {{p:B09BZVGR73}} vs {{p:B0CW4BT33G}} (Checked {{checked}})",
    "Fire TV Cube vs Fire TV Stick 4K Max in the UK: speed, hands-free Alexa, connections and today's Amazon prices.",
    f"for most TVs the Fire TV Stick 4K Max ({P('B0CW4BT33G')}) is all you need. The Fire TV Cube ({P('B09BZVGR73')}) adds hands-free Alexa with a built-in speaker, an Ethernet port and HDMI input, and is a little faster; worth it if you want to control the TV by voice without the remote",
    [["", "Fire TV Cube", "Fire TV Stick 4K Max"], ["4K, Dolby Vision/Atmos", "Yes", "Yes"], ["Hands-free Alexa", "Yes (built-in speaker)", "No (voice remote)"], ["Ethernet port", "Built in", "Adapter needed"], ["Amazon UK today", P('B09BZVGR73'), P('B0CW4BT33G')]],
    [("Amazon Fire TV Stick 4K Max", "B0CW4BT33G", "Best for most", "great", "Fast, Wi-Fi 6E."),
     ("Amazon Fire TV Cube", "B09BZVGR73", "Hands-free", "good", "Ethernet and HDMI input."),
     ("Amazon Fire TV Stick 4K Plus", "B0F7ZFCZNL", "Cheaper 4K", "good", "Dolby Vision."),
     ("Amazon Fire TV Stick 4K Select", "B0CN41YQKQ", "Cheapest 4K", "good", "Basic 4K.")],
    [("Is the Fire TV Cube better than the Fire TV Stick 4K Max?", "It's faster and adds hands-free Alexa and Ethernet, but picture quality is the same, so the 4K Max is better value for most people."),
     ("Which Fire TV Stick should I buy?", "See our [Fire TV Stick HD vs 4K vs 4K Max](/guides/fire-tv-stick-hd-vs-4k-vs-4k-max-uk/) comparison.")],
    [("Fire TV Stick deals", "fire-tv-stick-deals-uk"), ("Fire TV Cube deals", "fire-tv-cube-deals-uk"), ("Boxing Day Fire TV Stick deals", "boxing-day-fire-tv-stick-deals-uk")], ("tech",))

cmp("jbl-go-4-vs-clip-5-uk", "JBL Go 4 vs JBL Clip 5 (UK): which small speaker?",
    "JBL Go 4 vs Clip 5 UK: {{p:B0CX5BN16V}} vs {{p:B0CX94G62T}} (Checked {{checked}})",
    "JBL Go 4 vs JBL Clip 5 in the UK: size, carabiner, sound and today's Amazon prices side by side.",
    f"the JBL Go 4 ({P('B0CX5BN16V')}) is the cheaper pocket speaker; the JBL Clip 5 ({P('B0CX94G62T')}) costs a little more but has a built-in carabiner to clip to a bag and sounds fuller. Both are waterproof and dustproof",
    [["", "JBL Go 4", "JBL Clip 5"], ["Design", "Flat pocket speaker with loop", "Integrated carabiner"], ["Amazon UK today", P('B0CX5BN16V'), P('B0CX94G62T')]],
    [("JBL GO 4", "B0CX5BN16V", "Cheapest", "great", "Pocket-size."), ("JBL Clip 5", "B0CX94G62T", "Clip-on", "good", "Built-in carabiner.")],
    [("Is the JBL Clip 5 louder than the Go 4?", "It's slightly bigger and generally sounds fuller; both are small speakers best for close listening."),
     ("Which is better for a child or a stocking filler?", "The Go 4: cheaper and nearly indestructible.")],
    [("JBL Go 4 deals", "jbl-go-4-deals-uk"), ("JBL speaker deals", "jbl-speaker-deals-uk"), ("Bluetooth speaker deals", "bluetooth-speaker-deals-uk")], ("tech",))

cmp("sennheiser-momentum-4-vs-sony-wh-1000xm5-uk", "Sennheiser Momentum 4 vs Sony WH-1000XM5 (UK)",
    "Sennheiser Momentum 4 vs Sony WH-1000XM5 UK: {{p:B0CCRZPKR1}} vs {{p:B09Y2MYL5C}} (Checked {{checked}})",
    "Sennheiser Momentum 4 vs Sony WH-1000XM5 in the UK: noise cancelling, battery and today's Amazon prices side by side.",
    f"they're close on price today (Momentum 4 {P('B0CCRZPKR1')}, Sony XM5 {P('B09Y2MYL5C')}). Pick the Sony for the stronger noise cancelling and lighter fit; pick the Sennheiser for much longer battery life (about 60 hours vs 30) and its richer sound",
    [["", "Sennheiser Momentum 4", "Sony WH-1000XM5"], ["Battery (maker's figure)", "About 60 hours", "About 30 hours"], ["Noise cancelling", "Very good", "Class-leading"], ["Amazon UK today", P('B0CCRZPKR1'), P('B09Y2MYL5C')]],
    [("Sennheiser MOMENTUM 4 Wireless", "B0CCRZPKR1", "Best battery", "good", "About 60 hours."), ("Sony WH-1000XM5", "B09Y2MYL5C", "Best noise cancelling", "great", "Light and quiet.")],
    [("Which has better noise cancelling?", "The Sony WH-1000XM5."), ("Which lasts longer?", "The Sennheiser Momentum 4, roughly twice the battery life."),
     ("Is the Sony XM6 worth it instead?", "See [Sony WH-1000XM5 vs XM6](/guides/sony-wh-1000xm5-vs-xm6-uk/).")],
    [("Sennheiser Momentum 4 deals", "sennheiser-momentum-4-deals-uk"), ("Sony WH-1000XM5 deals", "sony-wh-1000xm5-deals-uk"), ("Noise cancelling headphones", "noise-cancelling-headphones-deals-uk")], ("tech",))

lst("yankee-candle-gift-set-deals-uk", "Yankee Candle gift sets UK: today's cheapest prices",
    "Yankee Candle Gift Set Deals UK: From {{p:B0FH63DNM8}} (Checked {{checked}})",
    "Yankee Candle gift sets and large jars on Amazon UK today: votive sets, Christmas scents and large jars, cheapest first, checked every morning.",
    f"Yankee Candle gift sets on Amazon UK today start at {P('B0FH63DNM8')} for a 4-votive Christmas set; the 9-votive set is {P('B0D6N2ZFQ6')} and large Christmas jars from {P('B0155OGEUU')}",
    [("Yankee Candle Christmas gift set, 4 mini votives", "B0FH63DNM8", "Cheapest set", "good", "Stocking filler."),
     ("Yankee Candle gift set, 9 mini votives", "B0D6N2ZFQ6", "Best value set", "great", "Try lots of scents."),
     ("Yankee Candle Christmas Eve large jar", "B0155OGEUU", "Classic Christmas scent", "good", "Long burning."),
     ("Yankee Candle Christmas Magic large jar", "B06XFS8NFB", "Festive", "good", "Large jar."),
     ("Yankee Candle Sparkling Cinnamon large jar", "B00MW79OJC", "Best seller", "good", "Large jar.")],
    [("What's the best Yankee Candle gift set?", "The 9 mini votive set is the best value way to try several scents; for one big candle, a large jar in Christmas Eve or Sparkling Cinnamon."),
     ("Are Yankee Candles cheaper on Amazon?", "Often, yes: Amazon regularly sells large jars below Yankee's own price. Prices here are re-checked every morning.")],
    [("Yankee Candle deals", "yankee-candle-deals-uk"), ("Stocking fillers for women", "stocking-fillers-for-women"), ("Christmas gifts under £30", "christmas-gifts-under-30-uk")], ("gifts", "home"))

lst("molton-brown-gift-set-deals-uk", "Molton Brown gift sets UK: today's cheapest prices",
    "Molton Brown Gift Set Deals UK: From {{p:B0H4LN5FPB}} (Checked {{checked}})",
    "Molton Brown gift sets on Amazon UK today: Re-charge Black Pepper, Rhubarb & Rose and body care collections, checked every morning.",
    f"Molton Brown gift sets on Amazon UK today: the Rhubarb & Rose layering set is {P('B0H4LN5FPB')}, the Woody & Aromatic body care collection {P('B0C6TVSKX9')} and the Re-charge Black Pepper travel set {P('B0CB72TSGY')}",
    [("Molton Brown Delicious Rhubarb & Rose layering set (3 piece)", "B0H4LN5FPB", "For her", "good", "Three pieces."),
     ("Molton Brown Woody & Aromatic body care collection", "B0C6TVSKX9", "Unisex", "great", "Gift boxed."),
     ("Molton Brown Re-charge Black Pepper travel set", "B0CB72TSGY", "For him", "good", "Travel sizes."),
     ("Molton Brown Re-charge Black Pepper bath & shower gel bauble", "B0H4LN6N4F", "Stocking filler", "good", "75ml bauble.")],
    [("Which Molton Brown gift set is best for men?", "Re-charge Black Pepper is the classic men's scent."),
     ("Is Molton Brown cheaper on Amazon?", "Some sets are; prices here are re-checked every morning.")],
    [("Molton Brown deals", "molton-brown-deals-uk"), ("Beauty gift sets", "beauty-gift-sets-uk"), ("Stocking fillers for men", "stocking-fillers-for-men")], ("gifts", "beauty"))

lst("brio-train-set-deals-uk", "BRIO train sets UK: today's cheapest prices",
    "BRIO Train Set Deals UK: From {{p:B00RMLUWGW}} (Checked {{checked}})",
    "BRIO wooden train sets on Amazon UK today: My First Railway, Travel Switching, Deluxe Cargo and Deluxe sets, checked every morning.",
    f"BRIO train sets on Amazon UK today: My First Railway (18 months+) {P('B00RMLUWGW')}, Travel Switching Set {P('B003AVMUU4')}, Deluxe Cargo {P('B004RK7F2U')} and the big World Deluxe set {P('B007IGRV6U')}",
    [("BRIO My First Railway set", "B00RMLUWGW", "For toddlers", "great", "18 months and up."),
     ("BRIO Travel Switching set", "B003AVMUU4", "Battery train", "good", "Switching tracks."),
     ("BRIO Deluxe Cargo railway set", "B004RK7F2U", "Big set", "good", "Cargo theme."),
     ("BRIO World Deluxe railway set", "B007IGRV6U", "The big one", "good", "Large layout."),
     ("BRIO Smart Tech Sound record & play train", "B0861WYDMW", "Add-on", "good", "Battery powered.")],
    [("Which BRIO set should I start with?", "My First Railway for under-3s; a mid-size set like Travel Switching for 3+."),
     ("Is BRIO compatible with other wooden train sets?", "Yes, BRIO track works with most other wooden railway brands, including IKEA's.")],
    [("BRIO deals", "brio-deals-uk"), ("Wooden toys", "wooden-toys-christmas-2026-uk"), ("Best gifts for 2 year olds", "best-gifts-for-2-year-olds-2026")], ("toys", "kids"))
print(NEW)
